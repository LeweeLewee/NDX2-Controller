import XCTest
@testable import StillWater

@MainActor final class ControllerTests: XCTestCase {
    final class FaultTransport: BridgeTransport {
        let fixture: FixtureTransport
        init(seedCollection: Bool = false) { fixture = FixtureTransport(seedCollection:seedCollection) }
        var requests: [String] = []
        var discoveryRequests: [BridgeRequest] = []
        var searchRequests: [BridgeRequest] = []
        var discoveryReplies: [JSONValue] = []
        var discoveryError: String?
        var collectionWritable: Bool?
        var artworkSides: [Int] = []
        var libraryKinds: [String] = []
        var failLibraryKind: String?
        var omitFirstPlaylistCover = false
        var loseMutation = false
        var failRead: String?
        var holdNextAction: String?
        var held: CheckedContinuation<Void, Never>?
        func release() { let continuation = held; held = nil; continuation?.resume() }
        var afterReply: ((BridgeRequest) -> Void)?
        func cancel() {}
        func send(_ request: BridgeRequest) async throws -> BridgeReply {
            requests.append(request.action)
            if ["discover","discovery_status"].contains(request.action) {
                discoveryRequests.append(request)
                if let error = discoveryError {
                    return BridgeReply(version:1,request_id:request.request_id,boot_id:String(repeating:"1",count:32),outcome:"rejected",fixture:true,data:.null,error:.object(["code":.string(error)]))
                }
            }
            if request.action == "search" { searchRequests.append(request) }
            if request.action == "library_page" {
                libraryKinds.append(request.args["kind"]?.text ?? "albums")
                if request.args["kind"]?.text == failLibraryKind { throw BridgeFailure.unavailable }
            }
            if failRead == request.action { throw BridgeFailure.unavailable }
            if request.action == "artwork" { artworkSides.append(request.args["side"]?.number ?? 80) }
            var reply = try await fixture.send(request)
            if let writable = collectionWritable, request.action == "snapshot", case .object(var data) = reply.data {
                data["collection_writable"] = .bool(writable)
                reply = BridgeReply(version:reply.version,request_id:reply.request_id,boot_id:reply.boot_id,outcome:reply.outcome,fixture:reply.fixture,data:.object(data),error:reply.error)
            }
            if ["discover","discovery_status"].contains(request.action), !discoveryReplies.isEmpty {
                reply = BridgeReply(version:reply.version,request_id:reply.request_id,boot_id:reply.boot_id,outcome:"observed",fixture:true,
                                    data:discoveryReplies.removeFirst(),error:.null)
            }
            if omitFirstPlaylistCover, request.action == "library_page", request.args["kind"]?.text == "playlists", case .object(var data) = reply.data {
                var items = data["items"]!.values
                if !items.isEmpty, case .object(var item) = items[0] { item["artwork"] = .null; items[0] = .object(item) }
                data["items"] = .array(items)
                reply = BridgeReply(version:reply.version,request_id:reply.request_id,boot_id:reply.boot_id,outcome:reply.outcome,fixture:reply.fixture,data:.object(data),error:reply.error)
            }
            if holdNextAction == request.action {
                holdNextAction = nil
                await withCheckedContinuation { held = $0 }
            }
            afterReply?(request)
            if loseMutation && request.isMutation { throw BridgeFailure.unavailable }
            return reply
        }
    }
    func testResumeRetainsExpiredNowArtworkUntilAuthenticatedReplacement() async throws {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:t,clock:{now},restore:false)
        m.active = true; m.snapshotMode = true
        await m.refresh(); await m.loadArtwork(); m.contactEnded()
        let original = try XCTUnwrap(m.artwork)
        m.deactivate(); now = original.deadline + 90
        XCTAssertEqual(m.artwork?.renderID,original.renderID)
        XCTAssertFalse(m.controlsAvailable)
        t.holdNextAction = "snapshot"; m.snapshotMode = false; m.activate(); await settle()
        XCTAssertNotNil(t.held); XCTAssertFalse(m.controlsAvailable)
        XCTAssertEqual(m.artwork?.deadline,original.deadline)
        m.snapshotMode = true; t.release(); await settle()
        XCTAssertTrue(m.online)
        t.failRead = "artwork"; await m.loadArtwork()
        XCTAssertEqual(m.artwork?.renderID,original.renderID,"Failed renewal must not blank the cover")
        XCTAssertEqual(m.artwork?.deadline,original.deadline)
        t.failRead = nil; await m.refresh(); await m.loadArtwork()
        XCTAssertGreaterThan(try XCTUnwrap(m.artwork).deadline,original.deadline)
        XCTAssertEqual(m.artwork?.renderID,original.renderID,"Identical pixels preserve render identity")
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testResumeKeepsLibraryPageAndCoversDuringSlowMetadataAndImageRefresh() async throws {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:t,clock:{now},restore:false)
        m.active = true; m.snapshotMode = true; await m.refresh()
        m.navigate(.library); await settle(); await m.loadQueueArtwork()
        let items = m.context.items, ref = items[0].reference
        let original = try XCTUnwrap(m.queueArtwork[ref])
        m.deactivate(); now = original.deadline + 90
        XCTAssertEqual(m.context.items.map(\.reference),items.map(\.reference))
        XCTAssertEqual(m.queueArtwork[ref]?.renderID,original.renderID)
        m.active = true; await m.refresh()
        t.holdNextAction = "library_page"; m.loadPage(); await settle()
        XCTAssertNotNil(t.held); XCTAssertFalse(m.context.items.isEmpty)
        XCTAssertEqual(m.queueArtwork[ref]?.deadline,original.deadline)
        t.release(); await settle()
        t.holdNextAction = "artwork"
        let renewal = Task { await m.loadQueueArtwork() }; await settle()
        XCTAssertNotNil(t.held); XCTAssertEqual(m.queueArtwork[ref]?.renderID,original.renderID)
        t.release(); await renewal.value
        XCTAssertGreaterThan(try XCTUnwrap(m.queueArtwork[ref]).deadline,original.deadline)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testRetainedArtworkClearsForTrustFailureAndTransportReplacement() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:t,clock:{100},restore:false)
        m.active = true; m.snapshotMode = true; await m.refresh(); await m.loadArtwork()
        m.deactivate(); XCTAssertNotNil(m.artwork)
        m.invalidate(); XCTAssertNil(m.artwork); XCTAssertTrue(m.queueArtwork.isEmpty)
        m.active = true; await m.refresh(); await m.loadArtwork()
        XCTAssertNotNil(m.artwork)
        m.replaceTransport(FixtureTransport())
        XCTAssertNil(m.artwork); XCTAssertTrue(m.queueArtwork.isEmpty)
        XCTAssertFalse(m.controlsAvailable); m.deactivate()
    }
    func testTimerWarmsEveryLibrarySectionBeforeFirstVisit() async {
        var now = 100.0
        let t = FaultTransport(seedCollection:true)
        let m = ControllerModel(transport:t,clock:{now},restore:false)
        m.active = true; m.contactEnded()
        // Exercise the production scheduler, including polling and current artwork.
        // No direct prefetch/loadQueueArtwork calls and no manually refreshed snapshot.
        for _ in 0..<450 { m.tick(); await settle(); now += 0.2 }
        XCTAssertEqual(Set(t.libraryKinds),Set(["albums","artists","playlists","tracks"]))
        for kind in ["albums","artists","playlists","tracks"] {
            XCTAssertTrue(m.queueArtwork.keys.contains { $0.contains("/"+kind+"/") },"Missing scheduled cover for " + kind)
        }
        XCTAssertTrue(t.fixture.mutations.isEmpty)
        m.deactivate()
    }
    func testControlFeedbackSpansPreflightWriteAndReadbackWithoutUnlocking() async {
        let t = FaultTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        t.holdNextAction = "snapshot"
        m.mutate("transport",["command":.string("pause")],target:"play-pause"); await settle()
        XCTAssertNotNil(t.held); XCTAssertEqual(m.pendingAction,"transport")
        t.holdNextAction = "transport"; t.release(); await settle()
        XCTAssertNotNil(t.held); XCTAssertEqual(m.pendingTarget,"play-pause")
        t.afterReply = { request in if request.action == "transport" { t.holdNextAction = "snapshot" } }
        t.release(); await settle()
        XCTAssertNotNil(t.held); XCTAssertEqual(m.pendingAction,"transport")
        XCTAssertEqual(m.pendingTarget,"play-pause"); XCTAssertFalse(m.controlsAvailable)
        for id in ["play-pause","previous","next","amp-up","amp-down"] { XCTAssertTrue(m.keepsControlVisibleWhileBusy(id)) }
        m.mutate("transport",["command":.string("next")],target:"next")
        XCTAssertEqual(t.fixture.mutations,["transport"])
        t.release(); await settle()
        XCTAssertNil(m.pendingAction); XCTAssertNil(m.pendingTarget); XCTAssertTrue(m.controlsAvailable)
        m.deactivate()
    }
    func testIdlePrefetchReachesEverySectionAndSkipsMissingPlaylistCover() async {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; m.contactEnded()
        t.omitFirstPlaylistCover = true
        for _ in 0..<4 { now += 16; await m.refresh(); await m.prefetchLibrary() }
        XCTAssertEqual(t.libraryKinds,["albums","artists","playlists","tracks"])
        for _ in 0..<4 { await m.loadQueueArtwork() }
        for kind in ["albums","artists","playlists","tracks"] {
            XCTAssertTrue(m.queueArtwork.keys.contains { $0.contains("/"+kind+"/") },"Missing idle cover for " + kind)
        }
        XCTAssertFalse(t.fixture.mutations.count > 0)
        XCTAssertEqual(m.context.screen,.now)
        m.navigate(.library); await settle(); m.filter("playlists"); await settle()
        let missing = m.context.items.first!
        XCTAssertNil(missing.artwork)
        t.requests = []; await m.loadQueueArtwork()
        XCTAssertFalse(t.requests.contains("browse")); XCTAssertTrue(m.online)
        m.deactivate()
    }
    func testPrefetchFailedFirstSectionDoesNotStarveLaterSections() async {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; m.contactEnded(); t.failLibraryKind = "albums"
        for _ in 0..<4 { now += 16; await m.refresh(); await m.prefetchLibrary() }
        XCTAssertEqual(t.libraryKinds,["albums","artists","playlists","tracks"])
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testControlsPreemptSlowReadsAndReserveOneMutationBeforeTaskStarts() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        t.holdNextAction = "library_state"
        let oldRead = Task { await m.currentMembership() }
        await settle()
        XCTAssertNotNil(t.held); XCTAssertNotNil(m.inFlight)
        XCTAssertTrue(m.controlsAvailable, "Optional reads must not flash or block fresh controls")
        t.holdNextAction = "transport"
        m.mutate("transport",["command":.string("pause")])
        XCTAssertFalse(m.controlsAvailable)
        m.mutate("transport",["command":.string("pause")])
        // Release the cancelled read late, while a new command owns the flight.
        t.release()
        await oldRead.value; await settle()
        XCTAssertEqual(t.fixture.mutations,["transport"])
        XCTAssertFalse(m.controlsAvailable)
        XCTAssertEqual(m.pendingAction,"transport")
        for id in ["previous","play-pause","next","amp-up","amp-down"] { XCTAssertTrue(m.keepsControlVisibleWhileBusy(id)) }
        XCTAssertFalse(m.keepsControlVisibleWhileBusy("unrelated"))
        m.mutate("transport",["command":.string("resume")])
        t.release(); await settle()
        XCTAssertEqual(t.fixture.mutations,["transport"])
        XCTAssertNil(m.unknownAction)
        XCTAssertTrue(m.controlsAvailable)
        m.deactivate()
    }
    func testSlowReadDoesNotPermitControlAfterSnapshotExpires() async {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        t.holdNextAction = "queue"
        let read = Task { await m.perform(BridgeRequest("queue")) }
        await settle(); XCTAssertTrue(m.controlsAvailable)
        now += 5
        XCTAssertFalse(m.controlsAvailable)
        m.mutate("transport",["command":.string("pause")])
        XCTAssertTrue(t.fixture.mutations.isEmpty)
        t.release(); _ = await read.value
        m.deactivate()
    }
    func testCompletedArtworkSurvivesNavigationWithoutRenewingExpiry() async throws {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{now},restore:false)
        m.active = true; m.snapshotMode = true
        await m.refresh(); await m.loadArtwork()
        let original = try XCTUnwrap(m.artwork)
        let field = try XCTUnwrap(m.colorPreview)
        m.navigate(.settings); m.back()
        XCTAssertEqual(m.artwork?.pixels, original.pixels)
        XCTAssertEqual(m.artwork?.deadline, original.deadline)
        XCTAssertEqual(m.colorPreview?.deadline, field.deadline)
        // A different detail must never borrow NOW's cover.
        m.navigate(.detail)
        m.context.selected = MusicItem(.object(["reference":.string("inputs/tidal/albums/2")]))
        XCTAssertNil(m.artwork)
        m.back(); XCTAssertEqual(m.artwork?.reference, original.reference)
        m.navigate(.settings)
        now = original.deadline
        await m.refresh() // Fresh player state does not extend an old image's deadline.
        m.back(); XCTAssertEqual(m.artwork?.deadline,original.deadline)
        XCTAssertEqual(m.colorPreview?.renderID,field.renderID)
        m.deactivate()
    }
    func testArtworkReuseIsClearedOnDisconnect() async throws {
        let m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.active = true; m.snapshotMode = true
        await m.refresh(); await m.loadArtwork()
        XCTAssertNotNil(m.artwork)
        m.navigate(.settings); m.invalidate()
        await m.refresh(); m.back()
        XCTAssertNil(m.artwork)
        XCTAssertNil(m.colorPreview)
        m.deactivate()
    }
    func testQueueArtworkUsesRegisteredCoverWithoutBrowsingQueueIdentity() async throws {
        let transport = FaultTransport()
        let model = ControllerModel(transport:transport,clock:{100},restore:false)
        model.active = true; model.snapshotMode = true
        await model.refresh()
        let ref = try XCTUnwrap(model.player.artwork)
        model.context.screen = .queue
        let item = MusicItem(.object(["reference":.string("inputs/playqueue/145"),
                                     "artwork":.string(ref),"kind":.string("tracks")]))
        model.context.items = [item]
        transport.requests = []
        await model.loadQueueArtwork()
        XCTAssertEqual(model.queueArtwork[item.reference]?.reference, ref)
        XCTAssertEqual(model.queueArtwork[item.reference]?.side, 320)
        XCTAssertFalse(transport.requests.contains("browse"))
        XCTAssertTrue(transport.artworkSides.allSatisfy { $0 == 320 })
        model.deactivate()
    }
    func testBackToGridKeepsValidCoversWithoutRefetching() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        m.context.items = [1,2].map { MusicItem(.object(["reference":.string("inputs/tidal/albums/\($0)"),"kind":.string("albums")])) }
        for _ in 0..<2 { await m.loadQueueArtwork() }
        let original = m.queueArtwork
        m.navigate(.detail)
        m.context.items = [MusicItem(.object(["reference":.string("inputs/tidal/albums/3"),"kind":.string("albums")]))]
        await m.loadQueueArtwork()
        m.back(); t.requests = []
        await m.loadQueueArtwork()
        for (ref,preview) in original {
            XCTAssertEqual(m.queueArtwork[ref]?.renderID,preview.renderID)
            XCTAssertEqual(m.queueArtwork[ref]?.deadline,preview.deadline)
        }
        XCTAssertTrue(t.requests.isEmpty, "Back reuses completed grid covers until their original deadline")
        m.deactivate()
    }
    func testVisitedCoverRenewsOffscreenBeforeExpiryWithoutPrefetch() async throws {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        let item = MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))
        m.context.items = [item]; await m.loadQueueArtwork()
        let first = try XCTUnwrap(m.queueArtwork[item.reference])
        m.navigate(.now); now = 141; await m.refresh(); t.requests = []
        await m.loadQueueArtwork()
        XCTAssertGreaterThan(try XCTUnwrap(m.queueArtwork[item.reference]).deadline,first.deadline)
        XCTAssertEqual(m.queueArtwork[item.reference]?.renderID,first.renderID)
        XCTAssertFalse(t.requests.contains("library_page"))
        XCTAssertTrue(t.fixture.mutations.isEmpty)
        m.deactivate()
    }
    func testThreeLibrarySectionsRetainAllThirtySixDistinctCovers() async throws {
        let m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.active = true; m.snapshotMode = true; await m.refresh()
        var originals: [String:StillWater.Preview] = [:]
        for section in ["albums","tracks","artists"] {
            let items = (0..<12).map { "inputs/tidal/" + section + "/" + String($0) }
            for item in items {
                let preview = Preview(reference:item,pixels:Data([0,1]),side:1,deadline:160)
                originals[item] = preview; m.queueArtwork[item] = preview
            }
            m.trimArtworkCache(protecting:Set(items))
        }
        XCTAssertEqual(m.queueArtwork.count,36)
        for (item,preview) in originals { XCTAssertEqual(m.queueArtwork[item]?.renderID,preview.renderID) }
        m.deactivate()
    }
    func testCacheBoundsUniqueImagesSeparatelyFromTrackAliases() {
        let m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        for i in 0..<(ControllerModel.artworkImageLimit+16) { m.queueArtwork["item-\(i)"] = Preview(reference:"image-\(i)",pixels:Data([0,1]),side:1,deadline:160) }
        m.trimArtworkCache(protecting:["item-79"])
        XCTAssertEqual(Set(m.queueArtwork.values.map(\.reference)).count,ControllerModel.artworkImageLimit)
        let shared = m.queueArtwork["item-79"]!
        for i in 0..<(ControllerModel.artworkBindingLimit+16) { m.queueArtwork["alias-\(i)"] = shared }
        m.trimArtworkCache(protecting:["item-79"])
        XCTAssertLessThanOrEqual(m.queueArtwork.count,ControllerModel.artworkBindingLimit)
        XCTAssertNotNil(m.queueArtwork["item-79"])
        XCTAssertLessThanOrEqual(Set(m.queueArtwork.values.map(\.reference)).count,ControllerModel.artworkImageLimit)
    }
    func testArtworkCacheStaysBoundedAcrossDifferentPages() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        for i in 1...30 {
            m.context.items = [MusicItem(.object(["reference":.string("inputs/tidal/albums/\(i)"),"kind":.string("albums")]))]
            await m.loadQueueArtwork()
            XCTAssertLessThanOrEqual(m.queueArtwork.count,ControllerModel.artworkBindingLimit)
            XCTAssertLessThanOrEqual(Set(m.queueArtwork.values.map(\.reference)).count,ControllerModel.artworkImageLimit)
            XCTAssertNotNil(m.queueArtwork[m.context.items[0].reference])
        }
        m.deactivate()
    }
    func testNavigationDuringReservedPreflightDoesNotInventUncertainWrite() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        m.mutate("transport",["command":.string("pause")])
        m.navigate(.settings) // Before the task has dispatched even its snapshot read.
        await settle()
        XCTAssertNil(m.unknownAction)
        XCTAssertTrue(t.fixture.mutations.isEmpty)
        m.back(); m.contactEnded()
        m.mutate("transport",["command":.string("pause")]); await settle()
        XCTAssertEqual(t.fixture.mutations,["transport"])
        m.deactivate()
    }
    func testAlbumTrackRowsDoNotFetchHiddenCoversOrEvictLibrary() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        m.context.items = [MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))]
        await m.loadQueueArtwork()
        let saved = m.queueArtwork
        m.navigate(.detail)
        m.context.selected = MusicItem(.object(["kind":.string("albums")]))
        m.context.items = (1...24).map { MusicItem(.object(["reference":.string("inputs/tidal/tracks/\($0)"),"kind":.string("tracks")])) }
        t.requests = []
        for _ in 0..<24 { await m.loadQueueArtwork() }
        XCTAssertTrue(t.requests.isEmpty)
        XCTAssertEqual(m.queueArtwork.count,saved.count)
        m.back(); await m.loadQueueArtwork(); XCTAssertTrue(t.requests.isEmpty)
        m.deactivate()
    }
    func testBriefPlayerStalenessKeepsValidGridArtButNeverEnablesControls() async throws {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{now},restore:false)
        m.active = true; await m.refresh(); m.contactEnded()
        m.context.screen = .library
        m.context.items = [MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))]
        await m.loadQueueArtwork()
        let item = m.context.items[0], original = try XCTUnwrap(m.queueArtwork[m.context.items[0].reference])
        now += 6; m.tick()
        XCTAssertFalse(m.controlsAvailable)
        XCTAssertEqual(m.queueArtwork[item.reference]?.renderID,original.renderID)
        XCTAssertEqual(m.queueArtwork[item.reference]?.deadline,original.deadline)
        now = original.deadline; m.tick()
        XCTAssertEqual(m.queueArtwork[item.reference]?.deadline,original.deadline)
        XCTAssertFalse(m.controlsAvailable)
        m.deactivate()
    }
    func testExpiredGridCoverRenewsMetadataBeforeFetching() async throws {
        var now = 100.0
        let t = FaultTransport()
        let m = ControllerModel(transport:t,clock:{now},restore:false)
        m.active = true; m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        var item = MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))
        m.context.items = [item]; await m.loadQueueArtwork()
        let original = try XCTUnwrap(m.queueArtwork[item.reference])
        item.artwork = original.reference; m.context.items = [item]
        now = original.deadline; m.queueArtwork = [:]
        await m.refresh(); t.requests = []
        await m.loadQueueArtwork()
        XCTAssertEqual(t.requests.first,"browse")
        XCTAssertNotNil(m.queueArtwork[item.reference])
        XCTAssertGreaterThan(try XCTUnwrap(m.queueArtwork[item.reference]).deadline,original.deadline)
        m.deactivate()
    }
    func testAuthorizedLiveControlsRequireFreshStateAndNoUncertainCommand() async throws {
        let m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.active = true; await m.refresh(); m.contactEnded(); m.fixture = false
        XCTAssertTrue(m.pauseResumeAvailable)
        XCTAssertTrue(m.extendedTransportAvailable)
        m.unknownAction = "transport"
        XCTAssertFalse(m.extendedTransportAvailable)
        XCTAssertFalse(m.pauseResumeAvailable)
        m.acknowledgeUnknown(); XCTAssertTrue(m.pauseResumeAvailable)
        m.deactivate()
    }
    func testTrustReplacementSeparatesRecoveryFromTLSWithoutLeakingErrors() {
        let local = TrustReplacementFailure(stage:"Read saved pairing",cause:BridgeFailure.notConfigured)
        XCTAssertTrue(local.message.contains("local recovery"))
        let auth = TrustReplacementFailure(stage:"Verify bridge snapshot",cause:BridgeFailure.unauthenticated)
        XCTAssertTrue(auth.message.contains("saved pairing")); XCTAssertFalse(auth.message.contains("code"))
        let network = TrustReplacementFailure(stage:"Verify bridge snapshot",cause:URLError(.timedOut,userInfo:[NSLocalizedDescriptionKey:"secret"]))
        XCTAssertFalse(network.message.contains("secret"))
    }
    func testFixtureRevisionAdvancesThroughPauseResumeAndSelection() async throws {
        let t = FixtureTransport()
        let first = try await t.send(BridgeRequest("snapshot"))
        _ = try await t.send(BridgeRequest("transport",["command":.string("pause")]))
        let paused = try await t.send(BridgeRequest("snapshot"))
        _ = try await t.send(BridgeRequest("transport",["command":.string("resume")]))
        let resumed = try await t.send(BridgeRequest("snapshot"))
        XCTAssertLessThan(try XCTUnwrap(first.data["revision"].number),try XCTUnwrap(paused.data["revision"].number))
        XCTAssertLessThan(try XCTUnwrap(paused.data["revision"].number),try XCTUnwrap(resumed.data["revision"].number))
        XCTAssertEqual(resumed.data["player"]["state"].text,"playing")
    }
    func testPauseRefusesChangedTrackDuringPreflight() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        t.fixture.track = 1
        m.mutate("transport",["command":.string("pause")]); await settle()
        XCTAssertTrue(t.fixture.mutations.isEmpty)
        XCTAssertTrue(m.status.contains("Player changed"))
        m.deactivate()
    }
    func testDetailPlayRefreshesThenStartsChosenTrack() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.context.screen = .detail
        t.requests = []
        m.mutate("play",["reference":.string("inputs/tidal/tracks/103")],target:"play-detail")
        m.mutate("play",["reference":.string("inputs/tidal/tracks/102")],target:"play-detail")
        await settle()
        XCTAssertEqual(t.fixture.mutations,["play"])
        XCTAssertEqual(t.requests.first,"snapshot")
        XCTAssertEqual(m.player.current.reference,"inputs/tidal/tracks/103")
        m.deactivate()
    }
    func testPlayLabelRequiresFreshMatchingPlayerObservation() async throws {
        var now = 100.0
        let m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.active = true; m.snapshotMode = true; await m.refresh()
        m.context.selected = m.player.current
        XCTAssertEqual(m.detailPlayLabel,"Playing")
        m.pendingAction = "play"; XCTAssertEqual(m.detailPlayLabel,"Starting…")
        m.pendingAction = nil; m.unknownAction = "play"; XCTAssertEqual(m.detailPlayLabel,"Check player")
        m.unknownAction = nil; now = 106; XCTAssertFalse(m.selectedIsPlaying)
        XCTAssertEqual(m.detailPlayLabel,"Play")
        m.deactivate()
    }
    func testLibraryRecoversAfterFreshSnapshotAndBoundsRepeatedFailure() async {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        t.failRead = "library_page"; m.navigate(.library); await settle()
        XCTAssertFalse(m.recoverLibraryIfNeeded())
        for _ in 0..<2 {
            now += 11; await m.refresh()
            XCTAssertTrue(m.recoverLibraryIfNeeded()); await settle()
        }
        now += 11; await m.refresh(); XCTAssertFalse(m.recoverLibraryIfNeeded())
        t.failRead = nil; m.loadPage(); await settle()
        XCTAssertFalse(m.context.items.isEmpty); XCTAssertNil(m.pageError)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testLibraryAutomaticRecoverySucceedsWithoutTapAndStopsAfterNavigation() async {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        t.failRead = "library_page"; m.navigate(.library); await settle()
        t.failRead = nil; now += 4; await m.refresh()
        XCTAssertTrue(m.recoverLibraryIfNeeded()); await settle()
        XCTAssertFalse(m.context.items.isEmpty); XCTAssertNil(m.pageError)
        m.navigate(.now); XCTAssertFalse(m.recoverLibraryIfNeeded()); m.deactivate()
    }
    func testIdlePrefetchWarmsLibraryWithoutNavigatingOrMutatingAndMemoryPressurePausesIt() async {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.contactEnded(); t.requests = []; await m.prefetchLibrary()
        XCTAssertFalse(t.requests.contains("library_page"))
        now += 5; await m.refresh(); m.account = "disconnected"; await m.prefetchLibrary()
        XCTAssertFalse(t.requests.contains("library_page"))
        await m.refresh(); await m.prefetchLibrary()
        XCTAssertEqual(m.context.screen,.now)
        XCTAssertTrue(t.requests.contains("library_page")); XCTAssertTrue(t.fixture.mutations.isEmpty)
        t.requests = []; m.navigate(.library); await settle()
        XCTAssertFalse(t.requests.contains("library_page")); XCTAssertFalse(m.context.items.isEmpty)
        m.navigate(.now); m.handleMemoryPressure(); now += 16; await m.refresh(); t.requests = []
        await m.prefetchLibrary(); XCTAssertFalse(t.requests.contains("library_page")); m.deactivate()
    }
    func testPlaylistCoversLoadAndRenewFromCollectionWithoutNativeBrowse() async throws {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.navigate(.library); await settle(); m.filter("playlists"); await settle()
        let item = try XCTUnwrap(m.context.items.first)
        XCTAssertNotNil(item.artwork)
        t.requests = []; await m.loadQueueArtwork()
        let first = try XCTUnwrap(m.queueArtwork[item.reference])
        XCTAssertFalse(t.requests.contains("browse")); XCTAssertTrue(t.requests.contains("artwork"))
        now += 45; await m.refresh(); t.requests = []; await m.loadQueueArtwork()
        XCTAssertTrue(t.requests.contains("library_page")); XCTAssertFalse(t.requests.contains("browse"))
        XCTAssertGreaterThan(try XCTUnwrap(m.queueArtwork[item.reference]).deadline,first.deadline)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testFailedLibraryReadEndsLoadingAndCanRetry() async {
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        t.failRead = "library_page"; m.navigate(.library); await settle()
        XCTAssertFalse(m.loading); XCTAssertNotNil(m.pageError)
        XCTAssertNotEqual(m.libraryEmptyMessage,"Looking…")
        t.failRead = nil; await m.refresh(); m.loadPage(); await settle()
        XCTAssertFalse(m.loading, "Recovered page must finish loading")
        XCTAssertNil(m.pageError, "Successful retry must clear the page error")
        XCTAssertFalse(m.context.items.isEmpty, "Seeded saved albums must return after recovery")
        m.deactivate()
    }
    func testWarmLibraryReturnReusesPageButExpiryAndSecurityRequireRead() async throws {
        var now = 100.0
        let t = FaultTransport(seedCollection:true), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.navigate(.library); await settle()
        let first = m.context.items.map(\.reference)
        XCTAssertFalse(first.isEmpty)
        m.navigate(.now); t.requests = []; m.navigate(.library); await settle()
        XCTAssertEqual(m.context.items.map(\.reference),first)
        XCTAssertFalse(t.requests.contains("library_page"))
        now = 161; await m.refresh(); t.requests = []; m.loadPage(); await settle()
        XCTAssertTrue(t.requests.contains("library_page"))
        m.invalidate(); await m.refresh(); t.requests = []; m.loadPage(); await settle()
        XCTAssertTrue(t.requests.contains("library_page"), "Security invalidation must discard page reuse")
        m.deactivate()
    }
    func testDetailImmediatelyReusesValidGridCoverAndDoesNotExtendExpiry() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        let item = MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))
        m.context.items = [item]; await m.loadQueueArtwork()
        let first = try XCTUnwrap(m.queueArtwork[item.reference])
        t.holdNextAction = "browse"; m.details(item)
        XCTAssertEqual(m.artwork?.renderID, first.renderID)
        XCTAssertEqual(m.artwork?.deadline, first.deadline)
        await settle(); t.release(); await settle()
        XCTAssertEqual(m.artwork?.deadline, first.deadline)
        m.deactivate()
    }
    func testBusyReadDoesNotBackOffMissingGridCover() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        m.context.items = [MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))]
        t.holdNextAction = "snapshot"
        let read = Task { await m.refresh() }; await settle()
        await m.loadQueueArtwork(); XCTAssertTrue(m.queueArtwork.isEmpty)
        t.release(); await read.value
        await m.loadQueueArtwork()
        XCTAssertNotNil(m.queueArtwork[m.context.items[0].reference])
        m.deactivate()
    }
    func testTransientGridReadFailureRetriesWithoutThirtySecondDelay() async throws {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        m.context.items = [MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))]
        t.failRead = "browse"; await m.loadQueueArtwork()
        t.failRead = nil; now += 2; await m.refresh(); await m.loadQueueArtwork()
        XCTAssertNotNil(m.queueArtwork[m.context.items[0].reference])
        m.deactivate()
    }
    func testDisconnectedLibraryIsNotReportedAsEmptyCollection() {
        let m = ControllerModel(transport:FixtureTransport(),restore:false)
        m.online = true; m.account = "disconnected"
        XCTAssertEqual(m.libraryEmptyMessage,"Connect TIDAL My Collection")
        m.account = "connected"; m.pageError = "Library unavailable"
        XCTAssertEqual(m.libraryEmptyMessage,"Library unavailable")
        m.pageError = nil
        XCTAssertEqual(m.libraryEmptyMessage,"Nothing saved here yet")
        m.online = false
        XCTAssertNotEqual(m.libraryEmptyMessage,"Nothing saved here yet")
    }
    func testSharedQueueCoverIsLoadedOnceAndKeepsOriginalExpiry() async throws {
        let t = FaultTransport()
        let m = ControllerModel(transport:t,clock:{100},restore:false)
        m.active = true; m.snapshotMode = true; await m.refresh()
        let ref = try XCTUnwrap(m.player.artwork)
        m.context.screen = .queue
        m.context.items = (0..<12).map { MusicItem(.object(["reference":.string("inputs/playqueue/\($0)"),"artwork":.string(ref)])) }
        t.requests = []
        await m.loadQueueArtwork()
        XCTAssertEqual(m.queueArtwork.count,12)
        let requests = t.requests.filter { $0 == "artwork" }.count
        XCTAssertEqual(requests,1)
        await m.loadQueueArtwork()
        XCTAssertEqual(t.requests.filter { $0 == "artwork" }.count,requests)
        XCTAssertEqual(Set(m.queueArtwork.values.map(\.renderID)).count,1)
        XCTAssertEqual(Set(m.queueArtwork.values.map(\.deadline)).count,1)
        m.deactivate()
    }
    func testCollectionCoverRenewalReadsMetadataAndPreservesDeadlineUntilReply() async throws {
        var now = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{now},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.context.screen = .library
        let item = MusicItem(.object(["reference":.string("inputs/tidal/albums/1"),"kind":.string("albums")]))
        m.context.items = [item]
        await m.loadQueueArtwork()
        let first = try XCTUnwrap(m.queueArtwork[item.reference])
        now = 141; await m.refresh(); t.requests = []; t.holdNextAction = "artwork"
        let renewal = Task { await m.loadQueueArtwork() }; await settle()
        XCTAssertEqual(m.queueArtwork[item.reference]?.renderID,first.renderID,"Keep valid cover visible during renewal")
        XCTAssertEqual(m.queueArtwork[item.reference]?.deadline,first.deadline,"No local expiry extension")
        t.release(); await renewal.value
        XCTAssertTrue(t.requests.contains("browse"))
        XCTAssertGreaterThan(try XCTUnwrap(m.queueArtwork[item.reference]).deadline,first.deadline)
        XCTAssertEqual(m.queueArtwork[item.reference]?.renderID,first.renderID,"Unchanged pixels must reuse their palette rendering")
        m.deactivate()
    }
    func testCollectionArtworkUses320AndPaletteFollowsSettledItem() async throws {
        var now = 100.0
        let transport = FaultTransport()
        let model = ControllerModel(transport:transport,clock:{now},restore:false)
        model.active = true; model.snapshotMode = true
        await model.refresh()
        model.context.screen = .library
        model.context.items = [1,2].map { MusicItem(.object(["reference":.string("inputs/tidal/albums/\($0)"),"kind":.string("albums")])) }
        for _ in 0..<2 { await model.loadQueueArtwork() }
        XCTAssertEqual(model.queueArtwork.count,2)
        XCTAssertFalse(transport.artworkSides.isEmpty)
        XCTAssertTrue(transport.artworkSides.allSatisfy { $0 == 320 })
        let first = try XCTUnwrap(model.queueArtwork[model.context.items[0].reference])
        let second = try XCTUnwrap(model.queueArtwork[model.context.items[1].reference])
        XCTAssertEqual(model.fieldPreview?.reference,first.reference)
        model.settleLibrary(firstIndex:1)
        XCTAssertEqual(model.fieldPreview?.reference,second.reference)
        model.queueArtwork[model.context.items[1].reference] = nil
        XCTAssertEqual(model.fieldPreview?.reference,first.reference,"Use loaded cover before fallback")
        now = first.deadline
        XCTAssertEqual(model.fieldPreview?.renderID,first.renderID,"Retain display colour during authenticated renewal")
        XCTAssertFalse(transport.requests.contains("play"))
        XCTAssertFalse(transport.requests.contains("library_save"))
    }
    func testSilentPreviewCollectionSupportsEveryLibraryLayout() async throws {
        let fixture = FixtureTransport(seedCollection:true)
        for kind in ["albums","tracks","artists","playlists"] {
            let page = try await fixture.send(BridgeRequest("library_page",["kind":.string(kind)]))
            let items = page.data["items"].values.map(MusicItem.init)
            XCTAssertEqual(items.count,12)
            XCTAssertTrue(items.allSatisfy { $0.kind == kind && $0.saved == "saved" })
        }
        let missing = try await fixture.send(BridgeRequest("artist_bio",["reference":.string("inputs/tidal/artists/203")]))
        XCTAssertNil(missing.data["artwork"].text)
        XCTAssertTrue(fixture.mutations.isEmpty)
    }
    func settle() async { for _ in 0..<30 { await Task.yield() } }
    func testNowRelationshipsLikeAndIndependentAlbumArtistMembership() async throws {
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        let track = m.player.current.reference
        let album = try XCTUnwrap(m.player.current.albumReference)
        let artist = try XCTUnwrap(m.player.current.artistReference)
        XCTAssertFalse(track.isEmpty)
        XCTAssertEqual(m.player.current.saved,"unsaved")
        m.toggleCurrentLike(); await settle()
        XCTAssertEqual(m.player.current.saved,"saved")
        let liked = try await t.send(BridgeRequest("library_page",["kind":.string("tracks")]))
        XCTAssertTrue(liked.data["items"].values.map(MusicItem.init).contains { $0.reference == track })
        m.details(MusicItem(.object(["reference":.string(album)]))); await settle()
        XCTAssertEqual(m.context.selected.kind,"albums"); XCTAssertEqual(m.membershipAction,"Add to library")
        m.mutate("library_save",["reference":.string(album),"saved":.bool(true)]); await settle()
        XCTAssertEqual(m.membershipAction,"Remove from library")
        m.details(MusicItem(.object(["reference":.string(artist)]))); await settle()
        XCTAssertEqual(m.context.selected.kind,"artists"); XCTAssertEqual(m.membershipAction,"Follow")
        m.mutate("library_save",["reference":.string(artist),"saved":.bool(true)]); await settle()
        XCTAssertEqual(m.membershipAction,"Unfollow")
        m.mutate("library_save",["reference":.string(artist),"saved":.bool(false)]); await settle()
        XCTAssertEqual(m.membershipAction,"Follow")
        m.back(); XCTAssertEqual(m.context.selected.reference,album)
        m.back(toNow:true); await m.refresh()
        XCTAssertEqual(m.player.current.saved,"saved")
        m.toggleCurrentLike(); await settle(); XCTAssertEqual(m.player.current.saved,"unsaved")
        m.deactivate()
    }
    func testResultMembershipTargetsRowAndPreservesBrowsingContext() async throws {
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.navigate(.find); m.context.query = "quiet"; m.context.kind = "albums"
        m.context.items = t.sample("search-albums")["data"]["items"].values.map(MusicItem.init)
        let row = m.context.items[1], other = m.context.items[0]
        m.context.scrollID = row.id
        m.mutate("library_save",["reference":.string(row.reference),"saved":.bool(true)]); await settle()
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(m.context.query,"quiet"); XCTAssertEqual(m.context.scrollID,row.id)
        XCTAssertEqual(m.context.items[1].saved,"saved"); XCTAssertEqual(m.context.items[0],other)
        await m.currentMembership()
        XCTAssertEqual(m.player.current.saved,"unsaved")
        let page = try await t.send(BridgeRequest("library_page",["kind":.string("albums")]))
        XCTAssertEqual(page.data["items"].values.map(MusicItem.init).first { $0.reference == row.reference }?.saved,"saved")
        m.mutate("library_save",["reference":.string(row.reference),"saved":.bool(false)]); await settle()
        let removed = try await t.send(BridgeRequest("library_page",["kind":.string("albums")]))
        XCTAssertFalse(removed.data["items"].values.map(MusicItem.init).contains { $0.reference == row.reference })
        m.deactivate()
    }
    func testUnknownMembershipCannotWriteAndUnrelatedReadCannotResolveUncertainty() async {
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{100},restore:false)
        t.saved = "unknown"
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.toggleCurrentLike(); await settle(); XCTAssertTrue(t.mutations.isEmpty)
        m.unknownAction = "library_save"
        m.details(MusicItem(.object(["reference":.string("inputs/tidal/artists/1")]))); await settle()
        XCTAssertEqual(m.unknownAction,"library_save")
        m.deactivate(); m.acknowledgeUnknown()
    }
    func testWakeConsumesTouchAndSnapshotExpires() async {
        var time = 100.0
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{time},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh()
        m.mutate("amplifier",["direction":.string("up")]); await settle()
        XCTAssertEqual(t.mutations,[])
        m.contactEnded(); XCTAssertTrue(m.controlsAvailable)
        time += 5; m.tick(); XCTAssertFalse(m.controlsAvailable)
        m.deactivate()
    }
    func testLostReplyRemainsUnknownAndIsNeverReplayed() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        t.loseMutation = true
        m.mutate("amplifier",["direction":.string("up")]); await settle()
        XCTAssertEqual(t.fixture.mutations,["amplifier"]); XCTAssertEqual(m.unknownAction,"amplifier")
        await m.refresh(); m.contactEnded(); m.mutate("amplifier",["direction":.string("up")]); await settle()
        XCTAssertEqual(t.fixture.mutations,["amplifier"])
        m.deactivate(); m.acknowledgeUnknown()
    }
    func testHistoryRetainsQueryFilterAndScrollWithBoundFour() {
        let m = ControllerModel(transport:FixtureTransport(),restore:false)
        m.context = BrowseContext(screen:.find,query:"quiet",kind:"tracks",scrollID:"track-5")
        m.navigate(.settings); m.back()
        XCTAssertEqual(m.context.query,"quiet"); XCTAssertEqual(m.context.scrollID,"track-5")
        for _ in 0..<7 { m.navigate(.display) }
        XCTAssertEqual(m.history.count,4)
    }
    func testFindEntryModesAndExplicitSearch() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.fixture = false // Exercise the callback with a harmless test closure.
        var starts = 0
        m.voiceStart = { starts += 1 }
        t.requests.removeAll()
        m.navigate(.ask)
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertFalse(m.context.typing)
        XCTAssertEqual(starts,0); XCTAssertFalse(t.requests.contains("search"))
        m.stopVoice(); m.submitVoice(); XCTAssertEqual(m.context.screen,.ask)
        m.startVoice(); XCTAssertEqual(starts,1)
        m.transcript = "discard me"; m.setTyping(true)
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(m.transcript,"")
        m.startVoice(); XCTAssertEqual(starts,1)
        m.context.query = "   "; m.submitTypedSearch(); XCTAssertEqual(m.context.screen,.ask)
        m.context.query = String(repeating:"x",count:1001); m.submitTypedSearch(); XCTAssertEqual(m.context.screen,.ask)
        XCTAssertFalse(t.requests.contains("search"))
        m.context.query = "  Evening listening  "; m.submitTypedSearch(); await settle()
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(m.context.query,"Evening listening")
        XCTAssertTrue(t.requests.contains("discover")); XCTAssertFalse(t.requests.contains("search")); XCTAssertEqual(t.fixture.mutations,[])
        m.back(); XCTAssertEqual(m.context.screen,.now); XCTAssertFalse(m.context.typing)
        XCTAssertEqual(m.context.query,""); XCTAssertEqual(starts,1)
        m.navigate(.ask)
        m.setTyping(false); XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(starts,1)
        m.fixture = false
        m.startVoice(); m.transcript = "quiet piano"; m.stopVoice(); m.submitVoice(); await settle()
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(m.context.query,"quiet piano")
        m.editSearch(); XCTAssertEqual(m.context.screen,.ask); XCTAssertFalse(m.context.typing)
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(starts,2)
        m.startVoice(); m.back(); XCTAssertEqual(m.context.screen,.find)
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(m.transcript,"")
        XCTAssertEqual(t.fixture.mutations,[]); m.deactivate()
    }
    func testDiscoveryChoiceSearchesCatalogueWithoutPlayingAndBackRetainsBrief() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        m.navigate(.ask); m.setTyping(true); m.context.query = "Quiet instrumental music"
        m.submitTypedSearch(); await settle()
        let result = try XCTUnwrap(m.context.discovery)
        XCTAssertEqual(t.discoveryRequests.count,1); XCTAssertTrue(t.searchRequests.isEmpty)
        XCTAssertEqual(t.discoveryRequests.first?.args["prompt"]?.text,"Quiet instrumental music")
        let choice = try XCTUnwrap(result.choices.first)
        m.exploreDiscovery(choice); await settle()
        XCTAssertFalse(m.context.discoveryMode)
        XCTAssertEqual(t.searchRequests.last?.args["query"]?.text,choice.query)
        XCTAssertEqual(t.searchRequests.last?.args["kind"]?.text,choice.kind)
        XCTAssertFalse(m.context.items.isEmpty)
        m.back()
        XCTAssertTrue(m.context.discoveryMode); XCTAssertEqual(m.context.discovery,result)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testDiscoveryRefinementCarriesPriorBriefAndConstraintsThroughVoice() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        m.navigate(.ask); m.context.query = "Quiet instrumental music"; m.submitTypedSearch(); await settle()
        let first = try XCTUnwrap(m.context.discovery)
        m.refineDiscovery()
        XCTAssertEqual(m.context.screen,.ask); XCTAssertTrue(m.context.discoveryContext.contains(first.summary))
        let brief = m.context.discoveryContext
        XCTAssertTrue(m.context.query.isEmpty); XCTAssertEqual(m.voiceState,"recording")
        m.transcript = "More rhythmic"; m.finishVoiceSearch(); await settle()
        XCTAssertEqual(t.discoveryRequests.count,2)
        XCTAssertEqual(t.discoveryRequests.last?.args["prompt"]?.text,"More rhythmic")
        XCTAssertEqual(t.discoveryRequests.last?.args["context"]?.text,brief)
        XCTAssertTrue(t.searchRequests.isEmpty); XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testDiscoveryRejectionKeepsConnectionAndOffersLiteralSearch() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        t.discoveryError = "NOT_CONFIGURED"
        m.navigate(.ask); m.context.query = "Jeff Buckley"; m.submitTypedSearch(); await settle()
        XCTAssertTrue(m.online); XCTAssertFalse(m.context.discoveryPending)
        XCTAssertNotNil(m.context.discoveryError); XCTAssertNil(m.context.discovery)
        XCTAssertFalse(m.status.hasPrefix("Request not sent:"),"Discovery errors must not become persistent NOW status")
        m.search(); await settle()
        XCTAssertFalse(m.context.discoveryMode); XCTAssertFalse(m.context.items.isEmpty)
        XCTAssertEqual(t.searchRequests.last?.args["query"]?.text,"Jeff Buckley")
        XCTAssertTrue(m.online); XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testClarificationAnswerKeepsOriginalQuestionAndNewSearchClearsIt() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        let result: JSONValue = .object(["summary":.string("Which artist's Blue did you mean?"),"suggestions":.array([]),"constraints":.array([]),"warnings":.array([])])
        t.discoveryReplies = [.object(["job_id":.string(String(repeating:"d",count:32)),"status":.string("completed"),"result":result])]
        m.navigate(.ask); m.context.query = "Blue"; m.submitTypedSearch(); await settle()
        XCTAssertEqual(m.discoveryReplyLabel,"Answer")
        m.refineDiscovery(); XCTAssertTrue(m.context.answeringQuestion); XCTAssertEqual(m.voiceState,"recording")
        XCTAssertTrue(m.context.discoveryContext.contains("Original request: Blue"))
        XCTAssertTrue(m.context.discoveryContext.contains("Which artist's Blue"))
        m.transcript = "Joni Mitchell"; m.finishVoiceSearch(); await settle()
        XCTAssertEqual(t.discoveryRequests.last?.args["prompt"]?.text,"Joni Mitchell")
        XCTAssertTrue(t.discoveryRequests.last?.args["context"]?.text?.contains("Original request: Blue") == true)
        m.refineDiscovery(); XCTAssertTrue(m.context.discoveryContext.contains("Original request: Blue"))
        m.openVoiceSearch(); XCTAssertTrue(m.context.discoveryContext.isEmpty); XCTAssertTrue(m.context.originalDiscoveryRequest.isEmpty)
        m.transcript = "Bonobo"; m.finishVoiceSearch(); await settle()
        XCTAssertEqual(t.discoveryRequests.last?.args["context"]?.text,"")
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testContextBoundDoesNotSplitUnicode() {
        let text = String(repeating:"水",count:1500)
        let bounded = ControllerModel.boundedContext(text)
        XCTAssertEqual(bounded.utf8.count,3000); XCTAssertFalse(bounded.contains("�"))
    }
    func testRepeatedVoiceRefinementsReturnToOriginalLibraryWithoutMicrophoneTrail() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        m.navigate(.library); await settle()
        let libraryItems = m.context.items
        m.openVoiceSearch(); m.transcript = "Quiet music"; m.finishVoiceSearch(); await settle()
        for _ in 0..<6 {
            m.refineDiscovery(); m.transcript = "More acoustic"; m.finishVoiceSearch(); await settle()
        }
        XCTAssertEqual(m.searchBackLabel,"‹ Library"); XCTAssertTrue(m.showsSearchNowShortcut)
        XCTAssertEqual(m.history.map(\.screen),[.now,.library])
        m.back()
        XCTAssertEqual(m.context.screen,.library); XCTAssertEqual(m.context.items.map(\.id),libraryItems.map(\.id))
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testCancelRefinementRestoresResultsAndDetailOffersDirectNow() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        m.openVoiceSearch(); m.transcript = "Quiet music"; m.finishVoiceSearch(); await settle()
        let result = try XCTUnwrap(m.context.discovery)
        XCTAssertEqual(m.searchBackLabel,"‹ Now"); XCTAssertFalse(m.showsSearchNowShortcut)
        m.refineDiscovery(); XCTAssertEqual(m.searchBackLabel,"‹ Results")
        m.back(); XCTAssertEqual(m.context.discovery,result); XCTAssertEqual(t.discoveryRequests.count,1)
        m.exploreDiscovery(try XCTUnwrap(result.choices.first)); await settle()
        let items = m.context.items
        m.details(try XCTUnwrap(items.first)); await settle()
        XCTAssertTrue(m.showsSearchNowShortcut); XCTAssertEqual(m.searchBackLabel,"‹ Results")
        m.back(); XCTAssertEqual(m.context.items.map(\.id),items.map(\.id))
        m.back(toNow:true); XCTAssertEqual(m.context.screen,.now); XCTAssertTrue(m.history.isEmpty)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testLeavingPendingVoiceSearchReturnsToNowAndRejectsLateReply() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        t.holdNextAction = "discover"
        m.openVoiceSearch(); m.transcript = "Quiet music"; m.finishVoiceSearch(); await settle()
        XCTAssertTrue(m.context.discoveryPending); XCTAssertEqual(m.searchBackLabel,"‹ Now")
        m.back(); t.release(); await settle()
        XCTAssertEqual(m.context.screen,.now); XCTAssertNil(m.context.discovery)
        XCTAssertEqual(t.discoveryRequests.count,1); XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testUnscopedTypedEntryReturnsToNowWithVisibleControls() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh()
        m.rest = .still; m.context = BrowseContext(screen:.ask)
        m.context.query = "Evening listening"; m.submitTypedSearch(); await settle()
        XCTAssertTrue(m.history.isEmpty)
        m.back(); XCTAssertEqual(m.context.screen,.now); XCTAssertEqual(m.rest,.touched)
        XCTAssertFalse(m.consumeContact); XCTAssertTrue(t.fixture.mutations.isEmpty)
        m.rest = .asleep; m.back(toNow:true); XCTAssertEqual(m.rest,.asleep)
        m.deactivate()
    }
    func testReadOnlyCollectionCannotDispatchSaveAndResetsOnInvalidation() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        t.collectionWritable = false
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        XCTAssertFalse(m.collectionWritable)
        m.mutate("library_save",["reference":.string("inputs/tidal/albums/1"),"saved":.bool(true)]); await settle()
        XCTAssertTrue(t.fixture.mutations.isEmpty); XCTAssertNil(m.pendingAction)
        t.collectionWritable = true; await m.refresh(); XCTAssertTrue(m.collectionWritable)
        m.invalidate(); XCTAssertFalse(m.collectionWritable); m.deactivate()
    }
    func testDiscoveryPollsJobWithoutReplayingStartOrBlockingSnapshots() async throws {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        let id = String(repeating:"d",count:32)
        t.discoveryReplies = [.object(["job_id":.string(id),"status":.string("pending"),"retry_after_ms":.int(250)])]
        m.navigate(.ask); m.context.query = "Gentle jazz"; m.submitTypedSearch(); await settle()
        XCTAssertTrue(m.context.discoveryPending)
        await m.refresh()
        XCTAssertTrue(m.online); XCTAssertTrue(m.context.discoveryPending)
        for _ in 0..<4 where m.context.discoveryPending { try await Task.sleep(nanoseconds:150_000_000) }
        XCTAssertEqual(t.discoveryRequests.map(\.action),["discover","discovery_status"])
        XCTAssertEqual(t.discoveryRequests.last?.args["job_id"]?.text,id)
        XCTAssertNotNil(m.context.discovery); XCTAssertFalse(m.context.discoveryPending)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testDiscoveryPollHintsAreBoundedAndTimingDoesNotDoubleCountWaiting() {
        XCTAssertEqual(ControllerModel.discoveryPollNanoseconds(.object([:])),1_000_000_000)
        XCTAssertEqual(ControllerModel.discoveryPollNanoseconds(.object(["retry_after_ms":.int(250)])),250_000_000)
        XCTAssertEqual(ControllerModel.discoveryPollNanoseconds(.object(["retry_after_ms":.int(-1)])),250_000_000)
        XCTAssertEqual(ControllerModel.discoveryPollNanoseconds(.object(["retry_after_ms":.int(Int.max)])),2_000_000_000)
        let timing = MusicSearchTiming(elapsed:1.4,data:.object(["route":.string("catalogue"),"timings_ms":.object([
            "model_ms":.int(0),"catalogue_ms":.int(600),"fast_path_ms":.int(100),"job_total_ms":.int(800),"ready_wait_ms":.int(250)])]))
        XCTAssertTrue(timing.diagnostic.contains("Polling pickup 0.25s"))
        XCTAssertTrue(timing.diagnostic.contains("App/connection 0.35s"))
        XCTAssertTrue(timing.diagnostic.contains("Catalogue 0.70s"))
        XCTAssertTrue(timing.diagnostic.contains("Bridge 0.10s"))
        XCTAssertEqual(timing.route,"catalogue")
    }
    func testLateDiscoveryCompletionCannotReplaceNavigatedScreen() async {
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{100},restore:false)
        m.replaceTransport(t); await settle(); m.snapshotMode = true; await m.refresh(); m.contactEnded()
        t.holdNextAction = "discover"
        m.navigate(.ask); m.context.query = "Acoustic music"; m.submitTypedSearch(); await settle()
        XCTAssertNotNil(t.held); XCTAssertTrue(m.context.discoveryPending)
        m.navigate(.now); t.release(); await settle()
        XCTAssertEqual(m.context.screen,.now); XCTAssertNil(m.context.discovery)
        XCTAssertFalse(m.context.discoveryPending); XCTAssertEqual(t.discoveryRequests.count,1)
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testDiscoveryParserAndWireRespectUTF8BoundsAndClarification() throws {
        func result(query: String = "Björk", reason: String = "Try these recordings", kind: String = "artists", count: Int = 1) -> JSONValue {
            .object(["summary":.string("Quiet music"),"suggestions":.array((0..<count).map { _ in
                .object(["query":.string(query),"kind":.string(kind),"reason":.string(reason)]) }),
                "constraints":.array([.string("Instrumental")]),"warnings":.array([])])
        }
        XCTAssertNotNil(MusicDiscoveryResult(result()))
        XCTAssertNotNil(MusicDiscoveryResult(result(count:0)))
        XCTAssertNil(MusicDiscoveryResult(result(kind:"audio")))
        XCTAssertNil(MusicDiscoveryResult(result(count:2)),"Duplicate plans must not be accepted")
        XCTAssertNil(MusicDiscoveryResult(result(query:String(repeating:"é",count:129))))
        XCTAssertNil(MusicDiscoveryResult(result(reason:String(repeating:"é",count:301))))
        XCTAssertNoThrow(try result(reason:String(repeating:"a",count:600)).bounded())
        XCTAssertNoThrow(try BridgeRequest("discover",["prompt":.string(String(repeating:"é",count:500)),"context":.string(String(repeating:"x",count:3000))]).encoded())
        XCTAssertThrowsError(try BridgeRequest("discover",["prompt":.string(String(repeating:"é",count:501))]).encoded())
        XCTAssertThrowsError(try BridgeRequest("discover",["prompt":.string("Music"),"context":.string(String(repeating:"x",count:3001))]).encoded())
    }
    func testFixtureTranscriptProgressRestartAndArtistHistory() async throws {
        var time = 100.0
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{time},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.navigate(.ask); m.startVoice(); XCTAssertEqual(m.transcript,"")
        time += 0.7; m.tick(); XCTAssertEqual(m.transcript,"Find")
        time += 0.7; m.tick(); XCTAssertEqual(m.transcript,"Find quiet")
        m.startVoice(); XCTAssertEqual(m.transcript,""); XCTAssertEqual(m.voiceSession,2)
        time += 2.7; await m.refresh(); m.tick(); XCTAssertEqual(m.transcript,"Find quiet instrumental albums")
        XCTAssertEqual(m.context.screen,.ask); XCTAssertTrue(t.mutations.isEmpty)
        m.stopVoice(); m.submitVoice(); await settle(); XCTAssertEqual(m.context.screen,.find)
        m.details(MusicItem(.object(["reference":.string("inputs/tidal/artists/1")]))); await settle()
        XCTAssertEqual(m.context.items.filter { $0.kind == "albums" }.count,4)
        XCTAssertNotNil(m.context.selected.biography)
        m.selectArtistTab("tracks")
        let track = try XCTUnwrap(m.context.items.first { $0.kind == "tracks" })
        XCTAssertNotNil(track.duration)
        m.context.scrollID = track.id; m.selectArtistTab("albums"); m.selectArtistTab("tracks")
        XCTAssertEqual(m.context.scrollID,track.id)
        m.details(track); await settle(); m.back()
        XCTAssertEqual(m.context.artistTab,"tracks"); XCTAssertEqual(m.context.scrollID,track.id)
        XCTAssertTrue(t.mutations.isEmpty); m.deactivate()
    }
    func testVoiceTimeoutSubmitsWordsButEmptyTimeoutAndCancelDoNot() async {
        var time = 100.0
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),clock:{time},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.navigate(.ask); XCTAssertEqual(m.voiceState,"idle"); m.startVoice(); XCTAssertEqual(m.voiceState,"recording")
        time += 30; await m.refresh(); m.tick()
        await settle()
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(m.context.screen,.find)
        XCTAssertEqual(m.context.query,"Find quiet instrumental albums"); XCTAssertNotNil(m.context.discovery)
        XCTAssertEqual(t.mutations,[])
        m.navigate(.ask); m.fixture = false; m.startVoice()
        time += 30; await m.refresh(); m.fixture = false; m.tick(); await settle()
        XCTAssertEqual(m.context.screen,.ask); XCTAssertEqual(m.voiceState,"idle")
        XCTAssertTrue(m.voiceMessage.contains("Nothing heard")); XCTAssertNil(m.context.discovery)
        m.startVoice(); m.back(); XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(m.transcript,"")
        m.deactivate()
    }
    func testOnDeviceSearchNeverPlays() async {
        let t = FixtureTransport(), m = ControllerModel(transport:FixtureTransport(),restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.navigate(.ask); m.startVoice(); m.transcript = "quiet instrumental"; m.stopVoice(); m.submitVoice(); await settle()
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(m.context.query,"quiet instrumental")
        XCTAssertEqual(t.mutations,[]); m.deactivate()
    }
    func testLateMutationReplyIsUnknownWithoutReplay() async {
        var time = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{time},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        t.afterReply = { if $0.isMutation { time += 8 } }
        m.mutate("transport",["command":.string("next")]); await settle()
        XCTAssertEqual(m.unknownAction,"transport"); XCTAssertEqual(t.fixture.mutations,["transport"])
        m.deactivate(); m.acknowledgeUnknown()
    }
    func testDeactivationDiscardsVoiceAndReleasesIdleTimer() async {
        let m = ControllerModel(transport:FixtureTransport(),restore:false)
        var idleHeld = true
        m.applyIdlePolicy = { idleHeld = $0 }
        m.activate(); await settle(); await m.refresh(); m.contactEnded(); m.navigate(.ask)
        m.transcript = "discard this"; m.deactivate()
        XCTAssertFalse(m.active); XCTAssertFalse(m.online); XCTAssertFalse(idleHeld)
        XCTAssertNil(m.artwork); XCTAssertEqual(m.transcript,""); XCTAssertEqual(m.voiceState,"idle")
    }
    func testFixtureBatteryLastReportAndOneHourBoundary() async throws {
        var time = 100.0
        let t = FixtureTransport(); t.clock = { time }
        var reply = try await t.send(BridgeRequest("charge?"))
        XCTAssertEqual(reply.data["reason"].text,"none")
        _ = try await t.send(BridgeRequest("battery_report",["level":.int(34),"charging":.bool(false),"client_id":.string("test")]))
        reply = try await t.send(BridgeRequest("charge?")); XCTAssertEqual(reply.data["charge"].text,"yes")
        time += 3600
        reply = try await t.send(BridgeRequest("charge?")); XCTAssertEqual(reply.data["reason"].text,"stale"); XCTAssertEqual(reply.data["charge"].text,"no")
        _ = try await t.send(BridgeRequest("battery_report",["level":.int(75),"charging":.bool(true),"client_id":.string("test")]))
        reply = try await t.send(BridgeRequest("charge?")); XCTAssertEqual(reply.data["reason"].text,"window"); XCTAssertEqual(reply.data["charge"].text,"no")
    }
    func testBackgroundAudioCannotHoldCompletedSpeechUntilThirtySecondLimit() async {
        var time = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{time},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded(); m.fixture = false
        m.openVoiceSearch(); m.transcript = "quiet"; m.noteRecognizedSpeech()
        time += 3; await m.refresh(); m.fixture = false; m.noteSpeechActivity(); m.tick()
        XCTAssertEqual(m.voiceState,"recording")
        m.transcript = "quiet piano"; m.noteRecognizedSpeech()
        time += 3; await m.refresh(); m.fixture = false; m.noteSpeechActivity(); m.tick()
        XCTAssertEqual(m.voiceState,"recording","New words reset the settling window")
        time += 1; await m.refresh(); m.fixture = false; m.noteSpeechActivity(); m.tick(); await settle()
        XCTAssertEqual(t.discoveryRequests.count,1)
        XCTAssertEqual(t.discoveryRequests.first?.args["prompt"]?.text,"quiet piano")
        XCTAssertTrue(t.fixture.mutations.isEmpty); m.deactivate()
    }
    func testSilenceSearchesOnceAfterActivityAndHonoursCancellation() async {
        var time = 100.0
        let t = FaultTransport(), m = ControllerModel(transport:FaultTransport(),clock:{time},restore:false)
        m.replaceTransport(t); await settle(); await m.refresh(); m.contactEnded()
        m.fixture = false; m.navigate(.ask); m.startVoice()
        time += 3; await m.refresh(); m.fixture = false; m.tick()
        XCTAssertEqual(m.voiceState,"recording")
        m.transcript = "quiet piano"; m.noteSpeechActivity()
        time += 1.5; await m.refresh(); m.fixture = false; m.tick(); XCTAssertEqual(m.voiceState,"recording")
        time += 0.5; m.tick(); await settle()
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(t.discoveryRequests.count,1)
        XCTAssertEqual(t.discoveryRequests.first?.args["prompt"]?.text,"quiet piano")
        m.tick(); await settle(); XCTAssertEqual(t.discoveryRequests.count,1)
        XCTAssertFalse(t.requests.contains("search")); XCTAssertTrue(t.fixture.mutations.isEmpty)
        m.navigate(.ask); m.startVoice(); XCTAssertEqual(m.transcript,"")
        m.transcript = "cancel this"; m.noteRecognizedSpeech(); m.setTyping(true); time += 3
        await m.refresh(); m.fixture = false; m.tick()
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(t.discoveryRequests.count,1)
        m.deactivate()
    }

}
