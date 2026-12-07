import Foundation
import Combine

enum Screen: String, CaseIterable { case now, find, detail, library, queue, ask, settings, display, connection, device, wifi, pairing }
enum Rest: String {
    case waking, still, touched, presence, asleep
    var isResting: Bool { self == .presence || self == .asleep }
}
struct BrowseContext {
    var screen: Screen = .now, query = "", kind = "albums", items: [MusicItem] = []
    var cursor: String?, pageCursor: String?, nextOffset: Int?, resultID: String?, scrollID: String?
    var pageOffset = 0
    var artistTab = "albums", artistScroll: [String:String] = [:]
    var typing = false, biographyExpanded = false
    var selected = MusicItem(), playable = false, membership = "unknown", queueSelection = 1
    var discoveryMode = false, discoveryPending = false
    var discovery: MusicDiscoveryResult?, discoveryError: String?
    var discoveryContext = "", originalDiscoveryRequest = ""
    var answeringQuestion = false
    var searchSessionID: UUID?
}

struct MusicSearchTiming {
    let elapsedMS: Int, server: [String:Int], route: String
    init(elapsed: Double, data: JSONValue) {
        elapsedMS = max(0,Int((elapsed * 1000).rounded()))
        var measured: [String:Int] = [:]
        for key in ["model_ms","catalogue_ms","fast_path_ms","provider_total_ms","job_total_ms","bridge_overhead_ms","ready_wait_ms"] {
            if let value = data["timings_ms"][key].number, (0...120000).contains(value) { measured[key] = value }
        }
        server = measured
        route = ["ai","catalogue","cache"].contains(data["route"].text ?? "") ? data["route"].text! : "unknown"
    }
    var diagnostic: String {
        func seconds(_ value: Int) -> String { String(format:"%.2fs",Double(value)/1000) }
        let name = route == "catalogue" ? "Direct catalogue" : route == "cache" ? "Cached result" : route == "ai" ? "AI" : "Search"
        guard let job = server["job_total_ms"], let pickup = server["ready_wait_ms"] else {
            return "Last completed search: " + seconds(elapsedMS) + "\nServer stage timings unavailable."
        }
        let model = server["model_ms"] ?? 0, catalogue = (server["catalogue_ms"] ?? 0) + (server["fast_path_ms"] ?? 0)
        let bridge = max(0,job-model-catalogue), client = max(0,elapsedMS-job-pickup)
        return "Last completed search: " + seconds(elapsedMS) + " · " + name
            + "\nModel " + seconds(model) + " · Catalogue " + seconds(catalogue) + " · Bridge " + seconds(bridge)
            + "\nPolling pickup " + seconds(pickup) + " · App/connection " + seconds(client)
    }
}

struct MusicDiscoveryChoice: Equatable {
    let query: String, kind: String, reason: String
}
struct MusicDiscoveryResult: Equatable {
    let summary: String, choices: [MusicDiscoveryChoice], constraints: [String], warnings: [String]
    init?(_ value: JSONValue) {
        guard let summary = value["summary"].text, !summary.isEmpty, summary.utf8.count <= 1000,
              case .array(let suggestions) = value["suggestions"], suggestions.count <= 3,
              case .array(let constraints) = value["constraints"], constraints.count <= 8,
              case .array(let warnings) = value["warnings"], warnings.count <= 4 else { return nil }
        var choices: [MusicDiscoveryChoice] = []
        for item in suggestions {
            guard let query = item["query"].text, !query.trimmingCharacters(in:.whitespacesAndNewlines).isEmpty, query.utf8.count <= 256,
                  let kind = item["kind"].text, ["artists","albums","tracks","playlists"].contains(kind),
                  let reason = item["reason"].text, !reason.isEmpty, reason.utf8.count <= 600,
                  !choices.contains(where: { $0.query.lowercased() == query.lowercased() && $0.kind == kind }) else { return nil }
            choices.append(MusicDiscoveryChoice(query:query,kind:kind,reason:reason))
        }
        guard constraints.allSatisfy({ $0.text != nil && !($0.text ?? "").isEmpty && ($0.text ?? "").utf8.count <= 128 }),
              warnings.allSatisfy({ $0.text != nil && !($0.text ?? "").isEmpty && ($0.text ?? "").utf8.count <= 256 }) else { return nil }
        self.summary = summary; self.choices = choices
        self.constraints = constraints.compactMap(\.text); self.warnings = warnings.compactMap(\.text)
    }
    var refinementContext: String { summary + "\nKeep these preferences: " + constraints.joined(separator:"; ") }
}
struct DisplayPreferences: Codable {
    var palette = "sage", brightness = 0.35, timeout = 120, presenceDelay = 45
    init() {}
    enum CodingKeys: String, CodingKey { case palette, brightness, timeout, presenceDelay }
    init(from decoder: Decoder) throws {
        let c = try decoder.container(keyedBy:CodingKeys.self)
        palette = try c.decode(String.self,forKey:.palette)
        brightness = try c.decode(Double.self,forKey:.brightness)
        timeout = try c.decode(Int.self,forKey:.timeout)
        presenceDelay = try c.decodeIfPresent(Int.self,forKey:.presenceDelay) ?? min(45,timeout/2)
    }
    static let presenceChoices = [15,30,45,60,90,180]
    mutating func setTimeout(_ seconds: Int) {
        timeout = seconds
        if presenceDelay >= seconds { presenceDelay = min(45,seconds/2) }
    }
    static func load() -> Self {
        guard let raw = UserDefaults.standard.data(forKey: "display-v1"),
              let p = try? JSONDecoder().decode(Self.self, from: raw),
              ["sage", "sand", "slate"].contains(p.palette), (0.1...1).contains(p.brightness),
              [30, 60, 120, 300].contains(p.timeout),
              Self.presenceChoices.contains(p.presenceDelay), p.presenceDelay < p.timeout else { return Self() }
        return p
    }
    func save() { if let d = try? JSONEncoder().encode(self) { UserDefaults.standard.set(d, forKey: "display-v1") } }
}
struct Preview {
    let reference: String, pixels: Data, side: Int, deadline: Double
    let renderID: UUID
    init(reference: String, pixels: Data, side: Int, deadline: Double, renderID: UUID = UUID()) {
        self.reference = reference; self.pixels = pixels; self.side = side; self.deadline = deadline; self.renderID = renderID
    }
}

@MainActor final class ControllerModel: ObservableObject {
    @Published var context = BrowseContext()
    @Published var player = Player()
    @Published var queue: [MusicItem] = []
    @Published var online = false
    @Published var fixture = false
    @Published var active = false
    @Published var consumeContact = true
    @Published var rest: Rest = .still
    @Published var status = ""
    @Published var account = "disconnected"
    @Published var collectionWritable = false
    @Published var pageError: String?
    var libraryEmptyMessage: String {
        if loading { return "Looking…" }
        if !online { return "Library unavailable while disconnected" }
        if account == "disconnected" { return "Connect TIDAL My Collection" }
        return pageError ?? "Nothing saved here yet"
    }
    @Published var pendingAction: String?
    @Published var unknownAction: String?
    @Published var pendingTarget: String?
    @Published var artwork: Preview?
    @Published private(set) var lastMusicSearchTiming: MusicSearchTiming?
    @Published var preferences = DisplayPreferences.load()
    @Published var colorPreview: Preview?
    @Published var queueArtwork: [String:Preview] = [:]
    @Published private(set) var libraryFirstIndex = 0
    @Published private(set) var preparingCommand = false
    private var recentArtwork: [Preview] = [] // Display-only retention; original deadlines still govern refresh.
    private var artworkDeadlines: [String:Double] = [:] // Bounded registration hints, never image bytes.
    static let artworkImageLimit = 256 // 50 MiB RGB565 ceiling; shared across aliases.
    static let artworkBindingLimit = 1024
    private let artworkRenewalLead = 20.0
    private var libraryPages: [String:(context:BrowseContext, deadline:Double)] = [:] // One bounded page per section.
    private var artworkItems: [String:MusicItem] = [:] // Metadata only for retained cache bindings.
    private var missingArtUntil: [String:Double] = [:]
    var fieldPreview: Preview? {
        guard context.screen == .library else { return colorPreview }
        let ordered = Array(context.items.dropFirst(libraryFirstIndex)) + Array(context.items.prefix(libraryFirstIndex))
        return ordered.compactMap { queueArtwork[$0.reference] }.first
    }
    func settleLibrary(firstIndex: Int) { libraryFirstIndex = min(max(0,firstIndex),max(0,context.items.count-1)) }
    @Published var voiceState = "idle"
    @Published var transcript = ""
    @Published var voiceMessage = ""
    @Published var voiceSeconds = 0
    @Published var loading = false
    @Published var keyboardVisible = false
    var voiceStart: (() -> Void)?, voiceCancel: (() -> Void)?
    private var lastSpeechAt: Double?, lastTranscriptAt: Double?
    var reportBattery: (() async -> Void)?
    var applyIdlePolicy: ((Bool) -> Void)?
    var applyBrightness: ((Double?) -> Void)?
    private var revealAfterWake = false
    var snapshotMode = false
    private(set) var history: [BrowseContext] = [], freshUntil = 0.0, boot: String?
    private(set) var generation = 0
    private var transport: BridgeTransport
    private var timer: Task<Void, Never>?, readTask: Task<Void, Never>?, artTask: Task<Void, Never>?
    private var discoveryTask: Task<Void, Never>?
    @Published private(set) var inFlight: UUID?
    private var flightDeadline = 0.0, flightMutation = false
    @Published var voiceSession = 0
    private var nextPoll = 0.0, lastTouch = 0.0, voiceDeadline = 0.0, nextBattery = 0.0, retry = 1.0
    private var revision = -1
    private var nextArtAttempt = 0.0
    private var nextQueueArtAttempt = 0.0
    private var libraryRecoveryAttempts = 0, nextLibraryRecovery = 0.0
    private var nextPrefetch = 0.0, prefetchPausedUntil = 0.0
    private var prefetchPageTurn = 0, prefetchArtworkTurn = 0
    private var refreshVisiblePageOnResume = false
    private let prefetchKinds = ["albums","artists","playlists","tracks"]
    let clock: () -> Double
    init(transport: BridgeTransport, clock: @escaping () -> Double = { ProcessInfo.processInfo.systemUptime }, restore: Bool = true) {
        self.transport = transport; self.clock = clock; fixture = transport is FixtureTransport
        if restore { unknownAction = UserDefaults.standard.string(forKey: "uncertain-command") }
    }
    var controlsAvailable: Bool { active && !rest.isResting && online && clock() < freshUntil && !consumeContact && pendingAction == nil && !flightMutation && !preparingCommand }
    func keepsControlVisibleWhileBusy(_ id: String) -> Bool {
        guard pendingAction != nil || preparingCommand, active, online, clock() < freshUntil, unknownAction == nil else { return false }
        if id == "play-pause" { return ["playing","paused"].contains(player.state) }
        return ["previous","next","amp-up","amp-down"].contains(id)
    }
    private var libraryArtworkOrigins: [String:[String:JSONValue]] = [:]
    private func rememberLibraryArtwork(_ items: [MusicItem], args: [String:JSONValue]) {
        for item in items where item.kind == "playlists" { libraryArtworkOrigins[item.reference] = args }
        if libraryArtworkOrigins.count > Self.artworkBindingLimit {
            libraryArtworkOrigins = libraryArtworkOrigins.filter { entry in queueArtwork[entry.key] != nil || items.contains(where: { $0.reference == entry.key }) }
            if libraryArtworkOrigins.count > Self.artworkBindingLimit { libraryArtworkOrigins = Dictionary(uniqueKeysWithValues:items.filter { $0.kind == "playlists" }.map { ($0.reference,args) }) }
        }
    }
    var extendedTransportAvailable: Bool { controlsAvailable && unknownAction == nil }
    var pauseResumeAvailable: Bool { controlsAvailable && unknownAction != "transport" && ["playing","paused"].contains(player.state) }
    var touched: Bool { rest == .touched }
    var artworkReference: String? { context.screen == .detail ? context.selected.artwork : player.artwork }
    func replaceTransport(_ value: BridgeTransport) {
        // A distributed design preview cannot switch to saved or newly entered live trust.
        if RuntimeMode.demoOnly && value is BridgeClient { return }
        deactivate(); invalidate(); transport = value; fixture = value is FixtureTransport; player = Player(); queue = []; boot = nil; revision = -1
        activate()
    }
    func activate() {
        guard !active, !snapshotMode else { return }
        active = true; consumeContact = true; rest = .waking; lastTouch = clock(); revealAfterWake = false
        updateDisplayState()
        nextPoll = 0; nextBattery = clock(); retry = 1
        timer = Task { [weak self] in
            while !Task.isCancelled {
                self?.tick()
                try? await Task.sleep(nanoseconds: 200_000_000)
            }
        }
    }
    func deactivate(preserveVoiceAuthorization: Bool = false) {
        active = false; timer?.cancel(); timer = nil
        refreshVisiblePageOnResume = context.screen == .library
        invalidate(clearArtwork:false, preserveVoiceAuthorization:preserveVoiceAuthorization); online = false; freshUntil = 0; applyIdlePolicy?(false); applyBrightness?(nil)
    }
    func invalidate(clearArtwork: Bool = true, preserveVoiceAuthorization: Bool = false) {
        cancelDiscovery()
        collectionWritable = false
        generation += 1; consumeContact = true
        if loading { loading = false; pageError = "Library unavailable. Select the Library tab to retry."; nextLibraryRecovery = clock() + 3 }
        if flightMutation { markUnknown() }
        inFlight = nil; flightMutation = false; pendingAction = nil; pendingTarget = nil
        transport.cancel(); readTask?.cancel(); artTask?.cancel(); artTask = nil
        if clearArtwork { artworkItems = [:]; libraryPages = [:]; libraryArtworkOrigins = [:]; artworkDeadlines = [:]; recentArtwork = []; artwork = nil; colorPreview = nil; queueArtwork = [:] }; context.membership = "unknown"; context.items = context.items.map { var i = $0; i.saved = "unknown"; return i }
        for i in history.indices { history[i].membership = "unknown"; history[i].items = history[i].items.map { var v = $0; v.saved = "unknown"; return v } }
        if !(preserveVoiceAuthorization && voiceState == "authorizing") { cancelVoice() }
    }
    private func markUnknown() {
        unknownAction = pendingAction ?? unknownAction
        if let action = unknownAction { UserDefaults.standard.set(action, forKey: "uncertain-command") }
    }
    func acknowledgeUnknown() {
        // Explicit local acknowledgement, never a retry or claim that the command completed.
        unknownAction = nil; status = ""; UserDefaults.standard.removeObject(forKey: "uncertain-command")
    }
    func contactEnded() {
        guard rest != .waking || !revealAfterWake else { return }
        let wasResting = rest.isResting
        lastTouch = clock()
        if wasResting {
            // Consume this contact. Obtain fresh state before any subsequent command.
            rest = .waking; consumeContact = true; revealAfterWake = true
            freshUntil = 0; online = false; nextPoll = 0
        } else {
            consumeContact = false
            if context.screen == .now { rest = .touched }
        }
        updateDisplayState()
    }
    func noteContact() {
        // The wake surface owns resting contacts; parent gestures must not reset its animation.
        guard !rest.isResting, rest != .waking else { return }
        lastTouch = clock(); updateDisplayState()
    }
    var presencePlaying: Bool { online && clock() < freshUntil && player.state == "playing" }
    func updateDisplayState() {
        guard active else { applyIdlePolicy?(false); applyBrightness?(nil); return }
        let elapsed = max(0,clock() - lastTouch)
        if rest == .waking && elapsed >= 0.4 {
            rest = revealAfterWake && context.screen == .now ? .touched : .still
            if revealAfterWake { consumeContact = false; revealAfterWake = false }
        }
        if elapsed >= Double(preferences.timeout) {
            if rest != .asleep { rest = .asleep; consumeContact = true; cancelVoice() }
        } else if context.screen == .now && elapsed >= Double(preferences.presenceDelay) {
            rest = .presence; consumeContact = true
        } else if context.screen == .now && rest == .touched && elapsed >= 8 { rest = .still }
        // The app goes dark on its own deadline even with iOS Auto-Lock set to Never.
        // Actual panel locking remains under iOS control; no private lock APIs.
        applyIdlePolicy?(rest != .asleep)
        applyBrightness?(rest == .asleep ? 0 : preferences.brightness)
    }
    func tick() {
        guard active, !snapshotMode else { return }
        let now = clock()
        if inFlight != nil && now >= flightDeadline { invalidate(clearArtwork:flightMutation); online = false; status = "Connection unavailable"; nextPoll = now + retry }
        if now >= freshUntil { online = false; if voiceState == "recording" { cancelVoice() } }
        // Expired images remain display-only while authenticated renewal runs.
        // Their deadlines are never extended and cannot enable player controls.
        updateDisplayState()
        if voiceState == "recording" {
            if fixture { updateFixtureTranscript(now:now) }
            voiceSeconds = min(30, max(0, Int(30 - (voiceDeadline - now))))
            let silence = lastSpeechAt.map { now - $0 >= 2 } == true
            // Background music can keep audio energy high after the user stops.
            // Give recognition four seconds to revise unchanged words in that case.
            let settledWords = lastTranscriptAt.map { now - $0 >= 4 } == true
            if now >= voiceDeadline || (!transcript.isEmpty && (silence || settledWords)) { finishVoiceSearch() }
        }
        // Retain display caches and navigation while dark; stop starting network work.
        guard rest != .asleep else { return }
        guard inFlight == nil, pendingAction == nil, !preparingCommand else { return }
        if now >= nextPoll {
            nextPoll = now + 2
            readTask = Task { await self.refresh() }
        } else if now >= nextBattery, let reportBattery {
            nextBattery = now + 900
            readTask = Task { await reportBattery() }
        } else if refreshVisiblePageOnResume && online && now < freshUntil {
            refreshVisiblePageOnResume = false
            if context.screen == .library { loadPage(automaticRecovery:true) }
        } else if recoverLibraryIfNeeded() {
            // A fresh connection permits a bounded page retry, never a command replay.
        } else if [.now,.detail].contains(context.screen) && (artwork == nil || (artwork?.deadline ?? 0) - now <= artworkRenewalLead) && artTask == nil && artworkReference != nil && online && now >= nextArtAttempt {
            nextArtAttempt = now + 5
            artTask = Task { await self.loadArtwork(); self.artTask = nil }
        } else if ([Screen.now,.queue,.library,.find,.detail].contains(context.screen)) && artTask == nil && online && now >= nextQueueArtAttempt {
            nextQueueArtAttempt = now + 0.2
            artTask = Task { await self.loadQueueArtwork(); await self.prefetchLibrary(); self.artTask = nil }
        }
    }
    func perform(_ request: BridgeRequest) async -> BridgeReply? {
        guard active, !Task.isCancelled, inFlight == nil else { return nil }
        let token = UUID(), gen = generation
        inFlight = token; flightDeadline = clock() + 8; flightMutation = request.isMutation
        if request.isMutation {
            pendingAction = request.action
            UserDefaults.standard.set(request.action, forKey: "uncertain-command")
        }
        defer {
            if inFlight == token {
                inFlight = nil; flightMutation = false
                // The enclosing command owns feedback through preflight, write and readback.
                if !preparingCommand { pendingAction = nil; pendingTarget = nil }
            }
        }
        do {
            let r = try await transport.send(request)
            guard active, generation == gen, inFlight == token else { return nil }
            guard clock() < flightDeadline, !Task.isCancelled else {
                let mutation = flightMutation
                invalidate(clearArtwork:mutation); online = false; freshUntil = 0; status = mutation ? "Command outcome unknown" : "Connection unavailable"
                return nil
            }
            fixture = r.fixture
            if let boot, boot != r.boot_id {
                if request.isMutation { markUnknown() }
                self.boot = r.boot_id; revision = -1; freshUntil = 0
                invalidate(); online = false; nextPoll = 0
                return nil
            }
            boot = r.boot_id
            if request.isMutation {
                if r.outcome == "unknown" { markUnknown() }
                else if unknownAction == nil { UserDefaults.standard.removeObject(forKey: "uncertain-command") }
            }
            if r.outcome == "rejected", !["discover","discovery_status"].contains(request.action) { status = "Request not sent: " + (r.error["code"].text ?? "unavailable") }
            if r.outcome == "unknown" { status = "Command outcome unknown. Check the player before acknowledging in Connection." }
            return r
        } catch {
            guard generation == gen, inFlight == token else { return nil }
            if request.isMutation { markUnknown() }
            invalidate(clearArtwork:request.isMutation || (error as? BridgeFailure) == .unauthenticated || error is TLSFailure || error is KeychainFailure); online = false; freshUntil = 0
            status = error as? BridgeFailure == .unauthenticated ? "Pairing requires attention" : "Reconnecting to the bridge"
            nextPoll = clock() + retry + Double.random(in: 0...0.2); retry = min(30, retry * 2)
            return nil
        }
    }
    func refresh(includeMembership: Bool = true) async {
        let started = clock()
        guard let r = await perform(BridgeRequest("snapshot")), r.outcome == "observed",
              let valid = r.data["valid_for_ms"].number, (1...5000).contains(valid),
              let age = r.data["age_ms"].number, (0...5000).contains(age), age + valid <= 5000,
              let rev = r.data["revision"].number, rev >= revision,
              clock() < started + Double(valid) / 1000 else { return }
        revision = rev; freshUntil = started + Double(valid) / 1000; online = true; retry = 1
        if !status.hasPrefix("Request not sent:") && !status.hasPrefix("Player changed.") { status = "" }
        var p = Player(r.data["player"]); p.current = MusicItem(r.data["current_item"])
        if p.artwork != player.artwork { artwork = nil; colorPreview = nil; nextArtAttempt = 0 }
        player = p; queue = r.data["queue"].values.map(MusicItem.init)
        account = r.data["account"].text ?? "disconnected"
        collectionWritable = r.data["collection_writable"].flag ?? r.fixture
        if includeMembership && context.screen == .now { await currentMembership() }
    }
    private func rememberArtwork() {
        for preview in [artwork, colorPreview].compactMap({ $0 }) {
            recentArtwork.removeAll { $0.reference == preview.reference && $0.side == preview.side }
            recentArtwork.append(preview)
        }
        recentArtwork = Array(recentArtwork.suffix(4))
    }
    private func restoreArtwork() {
        artwork = nil; colorPreview = nil
        guard let ref = artworkReference else { return }
        artwork = (recentArtwork + Array(queueArtwork.values)).filter { $0.reference == ref && $0.side == 320 }.max { $0.deadline < $1.deadline }
        colorPreview = artwork
    }
    func navigate(_ screen: Screen) {
        cancelDiscovery()
        rememberArtwork()
        noteContact(); cancelVoice(); generation += 1; transport.cancel(); inFlight = nil
        readTask?.cancel(); artTask?.cancel(); artTask = nil; artwork = nil; colorPreview = nil; nextArtAttempt = 0; loading = false
        if pendingAction != nil { if flightMutation { markUnknown() }; pendingAction = nil; flightMutation = false; preparingCommand = false }
        history.append(context); if history.count > 4 { history.removeFirst() }
        context = BrowseContext(screen: screen)
        if screen == .ask { context.searchSessionID = UUID() }
        restoreArtwork()
        if [.library, .queue].contains(screen) { loadPage() }
    }
    func back(toNow: Bool = false) {
        cancelDiscovery()
        rememberArtwork()
        cancelVoice(); generation += 1; transport.cancel(); inFlight = nil
        if pendingAction != nil { if flightMutation { markUnknown() }; pendingAction = nil; flightMutation = false; preparingCommand = false }
        readTask?.cancel(); artTask?.cancel(); artTask = nil; artwork = nil; colorPreview = nil; nextArtAttempt = 0; loading = false
        context = toNow ? BrowseContext() : history.popLast() ?? BrowseContext()
        restoreArtwork()
        if toNow { history.removeAll() }
        if context.screen == .ask { context.query = ""; context.typing = false }
        // An explicit Back/Now tap has already expressed intent to interact.
        // Do not demand another reveal tap, but never bypass the resting wake gate.
        if context.screen == .now, active, !rest.isResting, rest != .waking {
            rest = .touched; consumeContact = false
        }
        noteContact()
    }
    func search() { cancelDiscovery(); context.discoveryMode = false; noteContact(); keyboardVisible = false; context.cursor = nil; context.pageCursor = nil; context.nextOffset = nil; context.resultID = nil; loadPage() }
    func filter(_ kind: String) {
        context.kind = kind
        if context.screen == .library { context.items = []; context.scrollID = nil }
        search()
    }
    private func cancelReadForInteraction() -> Bool {
        guard !flightMutation, pendingAction == nil else { status = "Command in progress"; return false }
        generation += 1; transport.cancel(); inFlight = nil
        readTask?.cancel(); artTask?.cancel(); artTask = nil
        return true
    }
    func loadPage(more: Bool = false, automaticRecovery: Bool = false) {
        if !automaticRecovery { libraryRecoveryAttempts = 0 }
        guard cancelReadForInteraction() else { return }
        if context.screen == .find && context.query.utf8.count > 256 { status = "Search text too long; use fewer words."; return }
        if context.screen == .library, !more, let cached = libraryPages[context.kind] {
            context = cached.context; loading = false; pageError = nil; libraryFirstIndex = 0
            if clock() < cached.deadline { return }
            // Keep the saved page visible while its metadata is revalidated.
        }
        let gen = generation, old = context
        loading = true; pageError = nil
        readTask = Task {
            defer { if self.generation == gen { self.loading = false } }
            var args: [String: JSONValue] = [:]
            let action = old.screen == .library ? "library_page" : old.screen == .queue ? "queue" : "search"
            if action != "queue" { args["kind"] = .string(old.kind) }
            if action == "search" {
                args["query"] = .string(String(old.query.prefix(256)))
                if let id = old.resultID { args["result_id"] = .string(id) }
            }
            if more {
                if let offset = old.nextOffset {
                    args["offset"] = .int(offset)
                    if let cursor = old.pageCursor { args["cursor"] = .string(cursor) }
                }
                else if let cursor = old.cursor { args["cursor"] = .string(cursor) }
                else { return }
            }
            let response = await self.perform(BridgeRequest(action, args))
            guard self.generation == gen else { return }
            guard let r = response, r.outcome == "observed" else {
                self.pageError = "Library unavailable. Check Connection in Settings."
                self.nextLibraryRecovery = self.clock() + 3
                return
            }
            self.context.items = r.data["items"].values.map(MusicItem.init)
            self.context.scrollID = nil; self.libraryFirstIndex = 0; self.missingArtUntil = [:]
            self.context.pageOffset = args["offset"]?.number ?? 0
            self.context.pageCursor = args["cursor"]?.text
            self.context.nextOffset = r.data["next_offset"].number; self.context.cursor = r.data["cursor"].text
            self.context.resultID = r.data["result_id"].text
            if old.screen == .library, ["albums","artists","tracks","playlists"].contains(old.kind) {
                self.libraryPages[old.kind] = (self.context, self.clock() + 60)
                self.rememberLibraryArtwork(self.context.items,args:args)
            }
        }
    }
    @discardableResult func recoverLibraryIfNeeded() -> Bool {
        guard context.screen == .library, pageError != nil, !loading, online,
              clock() < freshUntil, clock() >= nextLibraryRecovery, libraryRecoveryAttempts < 2,
              inFlight == nil, pendingAction == nil, !preparingCommand else { return false }
        libraryRecoveryAttempts += 1; nextLibraryRecovery = clock() + 10
        loadPage(automaticRecovery:true)
        return true
    }
    // Warm only first pages, not the full collection; foreground work always wins.
    func prefetchLibrary() async {
        guard active, online, clock() < freshUntil, ["connected","fixture"].contains(account), context.screen == .now,
              clock() - lastTouch >= 4, clock() >= nextPrefetch, clock() >= prefetchPausedUntil,
              inFlight == nil, pendingAction == nil, !preparingCommand else { return }
        let turns = (0..<prefetchKinds.count).map { (prefetchPageTurn + $0) % prefetchKinds.count }
        guard let turn = turns.first(where:{ libraryPages[prefetchKinds[$0]] == nil })
            ?? turns.first(where:{ libraryPages[prefetchKinds[$0]]!.deadline <= clock() }) else { return }
        let kind = prefetchKinds[turn]
        prefetchPageTurn = (turn + 1) % prefetchKinds.count
        nextPrefetch = clock() + 15
        let gen = generation
        guard let reply = await perform(BridgeRequest("library_page",["kind":.string(kind)])),
              reply.outcome == "observed", gen == generation, context.screen == .now else { return }
        var page = BrowseContext(screen:.library); page.kind = kind
        page.items = reply.data["items"].values.map(MusicItem.init)
        page.nextOffset = reply.data["next_offset"].number; page.cursor = reply.data["cursor"].text
        libraryPages[kind] = (page,clock() + 60)
        rememberLibraryArtwork(page.items,args:["kind":.string(kind)])
    }
    func handleMemoryPressure() {
        // Retain visible images; discard speculative/offscreen storage and cool prefetch.
        let visible = Set(context.items.map(\.reference))
        queueArtwork = queueArtwork.filter { visible.contains($0.key) }
        artworkItems = artworkItems.filter { queueArtwork[$0.key] != nil }
        recentArtwork = []; libraryPages = libraryPages.filter { $0.key == context.kind && context.screen == .library }
        prefetchPausedUntil = clock() + 60
    }
    func details(_ item: MusicItem) {
        guard !item.reference.isEmpty else { return }
        let old = context
        navigate(.detail); context.selected = item
        if context.selected.artwork == nil, let cached = queueArtwork[item.reference] {
            context.selected.artwork = cached.reference
        }
        restoreArtwork()
        let gen = generation
        readTask = Task {
            guard let r = await self.perform(BridgeRequest("browse", ["reference": .string(item.reference)])), r.outcome == "observed", self.generation == gen else {
                if self.generation == gen { self.context = old; _ = self.history.popLast() }
                return
            }
            self.context.selected = MusicItem(r.data["item"]); self.restoreArtwork(); self.context.playable = r.data["playable"].flag == true
            self.context.items = r.data["items"].values.map(MusicItem.init); self.context.nextOffset = r.data["next_offset"].number
            if item.kind == "artists" || item.reference.contains("/artists/") {
                if let bio = await self.perform(BridgeRequest("artist_bio",["reference":.string(item.reference)])),
                   bio.outcome == "observed", bio.data["reference"].text == item.reference, self.generation == gen {
                    self.context.selected.biography = bio.data["biography"].text
                    self.context.selected.artwork = bio.data["artwork"].text
                    self.restoreArtwork()
                }
            }
            guard self.generation == gen else { return }
            await self.membership()
        }
    }
    func selectArtistTab(_ tab: String) {
        guard context.selected.kind == "artists", ["albums","tracks","about"].contains(tab) else { return }
        if let scroll = context.scrollID { context.artistScroll[context.artistTab] = scroll }
        context.artistTab = tab; context.scrollID = context.artistScroll[tab]; noteContact()
    }
    func moreChildren() {
        guard let offset = context.nextOffset else { return }
        guard cancelReadForInteraction() else { return }
        let ref = context.selected.reference, gen = generation
        readTask = Task {
            guard let r = await self.perform(BridgeRequest("browse", ["reference": .string(ref), "offset": .int(offset)])), r.outcome == "observed", gen == self.generation else { return }
            self.context.items = r.data["items"].values.map(MusicItem.init); self.context.nextOffset = r.data["next_offset"].number
        }
    }
    func membership() async {
        let ref = context.selected.reference, gen = generation
        guard let r = await perform(BridgeRequest("library_state", ["reference": .string(ref)])), r.outcome == "observed", gen == generation else { return }
        context.membership = r.data["saved_state"].text ?? "unknown"
        if let writable = r.data["collection_writable"].flag { collectionWritable = writable }
        // An unrelated membership read cannot resolve an uncertain write.
    }
    func currentMembership() async {
        let ref = player.current.reference, gen = generation
        guard !ref.isEmpty else { return }
        guard let r = await perform(BridgeRequest("library_state", ["reference":.string(ref)])),
              r.outcome == "observed", gen == generation, ref == player.current.reference else { return }
        player.current.saved = r.data["saved_state"].text ?? "unknown"
    }
    func toggleCurrentLike() {
        guard !player.current.reference.isEmpty, ["saved","unsaved"].contains(player.current.saved) else { return }
        mutate("library_save", ["reference":.string(player.current.reference),"saved":.bool(player.current.saved != "saved")], target:"now-like")
    }
    var membershipAction: String {
        if pendingAction == "library_save" { return "Saving…" }
        let saved = context.membership == "saved"
        switch context.selected.kind {
        case "artists": return saved ? "Unfollow" : "Follow"
        case "tracks": return saved ? "Unlike" : "Like"
        default: return saved ? "Remove from library" : "Add to library"
        }
    }
    var selectedIsPlaying: Bool {
        guard online, clock() < freshUntil, player.state == "playing" else { return false }
        let ref = context.selected.reference
        return !ref.isEmpty && (ref == player.current.reference || ref == player.current.albumReference)
    }
    var detailPlayLabel: String {
        if pendingAction == "play" { return "Starting…" }
        if unknownAction == "play" { return "Check player" }
        return selectedIsPlaying ? "Playing" : "Play"
    }
    func mutate(_ action: String, _ args: [String: JSONValue], target: String? = nil) {
        guard action != "library_save" || collectionWritable else { return }
        guard unknownAction != action else { status = "Check the player, then acknowledge the uncertain command in Connection."; return }
        guard controlsAvailable, cancelReadForInteraction() else { status = "Waiting for a fresh player connection"; return }
        // Reserve synchronously so two taps cannot dispatch before the task starts.
        noteContact(); status = ""; preparingCommand = true; pendingTarget = target; pendingAction = action
        let expectedReference = player.current.reference, expectedState = player.state
        let gen = generation
        readTask = Task {
            defer { self.preparingCommand = false; if self.generation == gen && self.inFlight == nil { self.pendingAction = nil; self.pendingTarget = nil } }
            guard self.generation == gen, !Task.isCancelled else { return }
            // Refresh before a write: background metadata failures must not leave the
            // bridge freshness gate stale while the screen still looks connected.
            await self.refresh(includeMembership:false)
            guard self.generation == gen, self.online, self.clock() < self.freshUntil, !Task.isCancelled else { return }
            guard action != "library_save" || self.collectionWritable else { return }
            var checkedArgs = args
            if action == "transport", ["pause","resume"].contains(args["command"]?.text ?? "") {
                guard self.player.current.reference == expectedReference, self.player.state == expectedState else {
                    self.status = "Player changed. Check Now Playing before trying again."; return
                }
                checkedArgs["expected_reference"] = .string(expectedReference)
                checkedArgs["expected_state"] = .string(expectedState)
            }
            self.pendingTarget = target
            guard let r = await self.perform(BridgeRequest(action, checkedArgs)) else { return }
            let commandStatus = r.outcome == "submitted" ? "Request sent; checking player" : self.status
            await self.refresh()
            if r.outcome != "submitted" { self.status = commandStatus }
            if action == "library_save" { self.libraryPages = [:] }
            if action == "library_save", let ref = args["reference"]?.text {
                let gen = self.generation
                if let observed = await self.perform(BridgeRequest("library_state",["reference":.string(ref)])), observed.outcome == "observed", gen == self.generation {
                    let state = observed.data["saved_state"].text ?? "unknown"
                    if self.player.current.reference == ref { self.player.current.saved = state }
                    if self.context.selected.reference == ref { self.context.membership = state }
                    self.context.items = self.context.items.map { var item = $0; if item.reference == ref { item.saved = state }; return item }
                    for i in self.history.indices {
                        if self.history[i].selected.reference == ref { self.history[i].membership = state }
                        self.history[i].items = self.history[i].items.map { var item = $0; if item.reference == ref { item.saved = state }; return item }
                    }
                }
            }
        }
    }
    func loadArtwork() async {
        // Re-register detail art through metadata after expiry, never extend a preview locally.
        if context.screen == .detail {
            let selected = context.selected.reference, gen = generation
            let action = context.selected.kind == "artists" ? "artist_bio" : "browse"
            guard let metadata = await perform(BridgeRequest(action,["reference":.string(selected)])),
                  metadata.outcome == "observed", generation == gen, context.selected.reference == selected else { return }
            let value = action == "artist_bio" ? metadata.data : metadata.data["item"]
            guard value["reference"].text == selected else { return }
            context.selected.artwork = value["artwork"].text
            if action == "artist_bio" { context.selected.biography = value["biography"].text }
        }
        guard let ref = artworkReference, ref.range(of: "^/artwork/[0-9a-f]{64}\\.jpg$", options: .regularExpression) != nil else { return }
        let gen = generation
        guard let preview = await fetchPreview(ref), active, generation == gen,
              artworkReference == ref, clock() < freshUntil else { return }
        artwork = preview; colorPreview = preview
        rememberArtwork()
    }
    private func fetchPreview(_ ref: String) async -> Preview? {
        let gen = generation
        if let cached = (recentArtwork + Array(queueArtwork.values)).last(where: {
            $0.reference == ref && $0.side == 320 && $0.deadline - clock() > artworkRenewalLead
        }) { return cached }
        var image = ArtworkAssembly(reference:ref,side:320)
        while !image.complete && active && generation == gen && !Task.isCancelled {
            if clock() >= nextPoll { nextPoll = clock() + 2; await refresh() }
            guard online else { return nil }
            let start = clock()
            var args: [String:JSONValue] = ["reference":.string(ref),"side":.int(320),"pixel_offset":.int(image.offset)]
            if image.offset == 0 { args["encoding"] = .string("jpeg-base64") }
            guard let reply = await perform(BridgeRequest("artwork",args)), generation == gen else { return nil }
            do { try image.append(reply,started:start,now:clock()) } catch { return nil }
        }
        guard image.complete, generation == gen, !Task.isCancelled, clock() < freshUntil,
              clock() < image.deadline else { return nil }
        // Identical authenticated pixels keep their render identity across renewal.
        let previous = (recentArtwork + Array(queueArtwork.values)).first { $0.reference == ref && $0.side == 320 && $0.pixels == image.bytes }
        let preview = Preview(reference:ref,pixels:image.bytes,side:320,deadline:image.deadline,renderID:previous?.renderID ?? UUID())
        recentArtwork.removeAll { $0.reference == ref }
        recentArtwork.append(preview); recentArtwork = Array(recentArtwork.suffix(4))
        return preview
    }

    func loadQueueArtwork() async {
        // A busy read lane is not evidence that a cover is missing.
        guard inFlight == nil, !loading else { return }
        let items = context.items.isEmpty ? queue : context.items
        // Album track rows do not display covers; do not evict visible Library art for them.
        let visibleItems = context.screen == .detail
            ? (context.selected.kind == "artists" && context.artistTab == "albums" ? items.filter { $0.kind == "albums" } : [])
            : items
        let candidates = context.screen == .now ? [] : Array(visibleItems.prefix(24))
        missingArtUntil = missingArtUntil.filter { clock() < $0.value }
        let screen = context.screen
        let start = screen == .library ? min(libraryFirstIndex, candidates.count) : 0
        let ordered = Array(candidates.dropFirst(start)) + Array(candidates.prefix(start))
        let eligible = ordered.filter { clock() >= (missingArtUntil[$0.reference] ?? 0) }
        let missing = eligible.first { queueArtwork[$0.reference] == nil }
        let expiring = eligible.filter { queueArtwork[$0.reference] != nil && (queueArtwork[$0.reference]!.deadline - clock()) <= artworkRenewalLead }
            .min { queueArtwork[$0.reference]!.deadline < queueArtwork[$1.reference]!.deadline }
        // Once visible work is satisfied, maintain already-viewed covers as well.
        // This is not prefetch: no new unseen page or image is requested.
        let background = artworkItems.values.filter {
            guard let preview = queueArtwork[$0.reference] else { return false }
            return !$0.reference.hasPrefix("inputs/playqueue/") && preview.deadline - clock() <= artworkRenewalLead && clock() >= (missingArtUntil[$0.reference] ?? 0)
        }.min { queueArtwork[$0.reference]!.deadline < queueArtwork[$1.reference]!.deadline }
        var prefetched: MusicItem?
        if screen == .now && clock() - lastTouch >= 4 && clock() >= prefetchPausedUntil {
            for step in 0..<prefetchKinds.count {
                let turn = (prefetchArtworkTurn + step) % prefetchKinds.count
                guard let page = libraryPages[prefetchKinds[turn]], clock() < page.deadline else { continue }
                if let candidate = page.context.items.prefix(12).first(where: {
                    queueArtwork[$0.reference] == nil && clock() >= (missingArtUntil[$0.reference] ?? 0)
                        && !($0.kind == "playlists" && $0.artwork == nil)
                }) {
                    prefetched = candidate; prefetchArtworkTurn = (turn + 1) % prefetchKinds.count; break
                }
            }
        }
        guard [.now,.queue,.detail,.library,.find].contains(screen), let item = expiring ?? missing ?? prefetched ?? background else { return }
        let gen = generation
        let renewing = queueArtwork[item.reference] != nil || (artworkDeadlines[item.reference].map { $0 <= clock() } ?? false)
        var completed = false
        var retryDelay = 2.0
        defer {
            // Navigation cancellation is not evidence that artwork is missing.
            if generation == gen && !Task.isCancelled && !completed {
                missingArtUntil[item.reference] = clock() + retryDelay
                if missingArtUntil.count > 48 { missingArtUntil = [item.reference:clock() + retryDelay] }
            }
        }
        // Queue identities are not catalogue browse references. Use artwork registered
        // by the authenticated queue read, retaining browse fallback for catalogue cards.
        var reference = item.artwork
        // Collection metadata is authoritative about an absent supported playlist cover.
        // Native playlist browse cannot supply it and repeated retries starve background work.
        if item.kind == "playlists", reference == nil, libraryArtworkOrigins[item.reference] != nil {
            retryDelay = 60; return
        }
        if renewing && item.reference.hasPrefix("inputs/playqueue/") {
            guard let page = await perform(BridgeRequest("queue",["offset":.int(context.pageOffset)])),
                  page.outcome == "observed", generation == gen else { return }
            reference = page.data["items"].values.map(MusicItem.init).first { $0.reference == item.reference }?.artwork
            guard reference != nil else { return }
        }
        if renewing, item.kind == "playlists", let args = libraryArtworkOrigins[item.reference] {
            guard let page = await perform(BridgeRequest("library_page",args)), page.outcome == "observed", generation == gen else { return }
            let items = page.data["items"].values.map(MusicItem.init)
            rememberLibraryArtwork(items,args:args)
            reference = items.first { $0.reference == item.reference }?.artwork
            guard reference != nil else { return }
        }
        if reference == nil || (renewing && !item.reference.hasPrefix("inputs/playqueue/") && libraryArtworkOrigins[item.reference] == nil) {
            let action = item.kind == "artists" ? "artist_bio" : "browse"
            guard let detail = await perform(BridgeRequest(action,["reference":.string(item.reference)])),
                  detail.outcome == "observed", generation == gen else { return }
            let metadata = action == "artist_bio" ? detail.data : detail.data["item"]
            guard metadata["reference"].text == item.reference else { return }
            reference = metadata["artwork"].text
            if reference == nil { retryDelay = 30 }
        }
        guard let ref = reference,
              ref.range(of:"^/artwork/[0-9a-f]{64}\\.jpg$",options:.regularExpression) != nil,
              generation == gen else { return }
        guard let preview = await fetchPreview(ref), online, clock() < freshUntil,
              generation == gen, context.screen == screen else { return }
        artworkDeadlines[item.reference] = preview.deadline
        while artworkDeadlines.count > Self.artworkBindingLimit {
            if let oldest = artworkDeadlines.min(by: { $0.value < $1.value })?.key { artworkDeadlines.removeValue(forKey:oldest) }
        }
        // Renew every alias for this exact image, including items on other pages.
        for key in Array(queueArtwork.keys) where queueArtwork[key]?.reference == ref { queueArtwork[key] = preview }
        queueArtwork[item.reference] = preview
        for sibling in candidates where sibling.artwork == ref { queueArtwork[sibling.reference] = preview }
        var retainedItem = item; retainedItem.artwork = ref; artworkItems[item.reference] = retainedItem
        retainArtworkReference(ref, for:item.reference)
        trimArtworkCache(protecting:Set(candidates.map(\.reference)))
        completed = true; missingArtUntil.removeValue(forKey:item.reference)
        nextQueueArtAttempt = clock() + 0.2
    }
    private func retainArtworkReference(_ reference: String, for item: String) {
        func update(_ items: [MusicItem]) -> [MusicItem] {
            items.map { value in var value = value; if value.reference == item { value.artwork = reference }; return value }
        }
        context.items = update(context.items)
        for index in history.indices { history[index].items = update(history[index].items) }
        for key in Array(libraryPages.keys) {
            guard var page = libraryPages[key] else { continue }
            page.context.items = update(page.context.items); libraryPages[key] = page
        }
    }
    func trimArtworkCache(protecting items: Set<String>) {
        let protectedImages = Set(items.compactMap { queueArtwork[$0]?.reference })
        // Bound pixel storage by unique image, not by how many tracks share it.
        while Set(queueArtwork.values.map(\.reference)).count > Self.artworkImageLimit {
            let victim = queueArtwork.values.sorted {
                let a = protectedImages.contains($0.reference), b = protectedImages.contains($1.reference)
                if a != b { return !a }
                return $0.deadline == $1.deadline ? $0.reference < $1.reference : $0.deadline < $1.deadline
            }.first!.reference
            queueArtwork = queueArtwork.filter { $0.value.reference != victim }
        }
        while queueArtwork.count > Self.artworkBindingLimit {
            let victim = queueArtwork.keys.sorted {
                let a = items.contains($0), b = items.contains($1)
                if a != b { return !a }
                let left = queueArtwork[$0]!.deadline, right = queueArtwork[$1]!.deadline
                return left == right ? $0 < $1 : left < right
            }.first!
            queueArtwork.removeValue(forKey:victim)
        }
        artworkItems = artworkItems.filter { queueArtwork[$0.key] != nil }
    }
    func openVoiceSearch() {
        let session = [.ask,.find].contains(context.screen) ? context.searchSessionID : nil
        navigate(.ask)
        if let session { context.searchSessionID = session }
        startVoice()
    }
    func startVoice() {
        guard active, context.screen == .ask, !context.typing, voiceState != "authorizing" else { return }
        context.query = ""; cancelVoice(); lastSpeechAt = nil; lastTranscriptAt = nil; voiceSession += 1; voiceState = "recording"; voiceDeadline = clock() + 30; voiceSeconds = 0; noteContact()
        if !fixture { voiceStart?() }
    }
    func voiceCaptureBegan() {
        guard active, voiceState == "recording" else { return }
        voiceDeadline = clock() + 30; voiceSeconds = 0; lastSpeechAt = nil; lastTranscriptAt = nil; noteContact()
    }
    private func updateFixtureTranscript(now: Double) {
        let words = ["Find", "quiet", "instrumental", "albums"]
        let elapsed = max(0,now - (voiceDeadline - 30))
        let count = min(words.count,Int(elapsed / 0.65))
        let text = words.prefix(count).joined(separator:" ")
        if text != transcript { transcript = text }
        if count > 0 {
            lastSpeechAt = voiceDeadline - 30 + Double(count)*0.65
            lastTranscriptAt = lastSpeechAt
        }
    }
    func noteRecognizedSpeech() {
        guard voiceState == "recording" else { return }
        lastTranscriptAt = clock(); noteSpeechActivity()
    }
    func noteSpeechActivity() {
        guard voiceState == "recording" else { return }
        lastSpeechAt = clock()
    }
    func stopVoice() { guard voiceState == "recording" else { return }; voiceCancel?(); voiceState = "stopped" }
    // One completion path for final recognition, silence and an explicit Search now tap.
    // Transition out of recording before submitting so late callbacks cannot search twice.
    func finishVoiceSearch() {
        guard active, context.screen == .ask, !context.typing, voiceState == "recording" else { return }
        stopVoice()
        guard !transcript.trimmingCharacters(in:.whitespacesAndNewlines).isEmpty else {
            voiceState = "idle"; voiceMessage = "Nothing heard. Tap the microphone to try again."
            return
        }
        submitVoice()
    }
    func cancelVoice() { voiceCancel?(); voiceState = "idle"; transcript = ""; voiceMessage = ""; voiceSeconds = 0; lastSpeechAt = nil; lastTranscriptAt = nil }
    func setTyping(_ typing: Bool) {
        if typing && !transcript.isEmpty { context.query = transcript }
        cancelVoice(); context.typing = typing; noteContact()
    }
    func editSearch() {
        let query = context.query, kind = context.kind, session = context.searchSessionID
        navigate(.ask); context.query = query; context.kind = kind
        if let session { context.searchSessionID = session }
    }
    func refineDiscovery() {
        let session = context.searchSessionID
        let original = context.originalDiscoveryRequest.isEmpty ? context.query : context.originalDiscoveryRequest
        let answering = context.discovery?.choices.isEmpty == true
        let brief: String
        if let result = context.discovery {
            // Keep the user's actual intent, not only the model's interpretation.
            // Reserve space for the question and constraints within the wire bound.
            brief = Self.boundedContext("Original request: " + original + "\nAssistant reply: " + result.summary
                + "\nKeep these preferences: " + Self.boundedContext(result.constraints.joined(separator:"; "),limit:512)
                + (context.query == original ? "" : "\nMost recent answer: " + context.query))
        } else { brief = context.discoveryContext }
        let editQuery = context.discovery == nil ? context.query : ""
        navigate(.ask); context.discoveryContext = brief; context.query = editQuery
        if let session { context.searchSessionID = session }
        context.originalDiscoveryRequest = original; context.answeringQuestion = answering
        context.typing = !editQuery.isEmpty
        if !context.typing { startVoice() }
    }
    static func boundedContext(_ value: String, limit: Int = 3000) -> String {
        var text = value
        while text.utf8.count > limit { text.removeLast() }
        return text
    }
    var discoveryReplyLabel: String { context.discovery?.choices.isEmpty == true ? "Answer" : "Refine" }
    private var inSearchJourney: Bool {
        context.searchSessionID != nil || history.contains { $0.searchSessionID != nil }
    }
    var searchBackLabel: String {
        guard inSearchJourney else { return "‹ Back" }
        switch history.last?.screen ?? .now {
        case .now: return "‹ Now"
        case .find: return "‹ Results"
        case .library: return "‹ Library"
        default: return "‹ Back"
        }
    }
    var showsSearchNowShortcut: Bool {
        inSearchJourney && context.screen != .now && (history.last?.screen ?? .now) != .now
    }
    func exploreDiscovery(_ choice: MusicDiscoveryChoice) {
        guard context.discovery?.choices.contains(choice) == true else { return }
        let session = context.searchSessionID
        navigate(.find); context.searchSessionID = session
        context.query = choice.query; context.kind = choice.kind; search()
    }
    func submitFindQuery() {
        let query = context.query
        if context.discoveryMode {
            if context.discoveryContext.isEmpty { context.originalDiscoveryRequest = query }
            beginDiscovery(query)
        } else { search() }
    }
    private func cancelDiscovery() {
        discoveryTask?.cancel(); discoveryTask = nil
        if context.discoveryPending {
            context.discoveryPending = false
            context.discoveryError = "Search interrupted. Try again or search TIDAL directly."
        }
    }
    private func discoveryFailure(_ code: String) -> String {
        switch code {
        case "NOT_CONFIGURED", "INVALID_ACTION": return "AI search is not available on this bridge yet. You can search TIDAL directly."
        case "DISCOVERY_BUSY", "BUSY": return "Another music request is still finishing. Please try again shortly."
        case "DISCOVERY_TIMEOUT": return "Finding suggestions took too long. Try again or search TIDAL directly."
        case "DISCOVERY_NOT_FOUND": return "This search has expired. Please start it again."
        default: return "Couldn't find music suggestions. Try again or search TIDAL directly."
        }
    }
    func recordDiscoveryTiming(elapsed: Double, data: JSONValue) {
        lastMusicSearchTiming = MusicSearchTiming(elapsed:elapsed,data:data)
    }
    static func discoveryPollNanoseconds(_ data: JSONValue) -> UInt64 {
        let milliseconds = min(2000,max(250,data["retry_after_ms"].number ?? 1000))
        return UInt64(milliseconds) * 1_000_000
    }
    private func beginDiscovery(_ text: String) {
        let query = text.trimmingCharacters(in:.whitespacesAndNewlines)
        guard !query.isEmpty, query.utf8.count <= 1000, context.discoveryContext.utf8.count <= 3000 else {
            context.discoveryError = "Please use a shorter music request."; return
        }
        guard cancelReadForInteraction() else { return }
        cancelDiscovery(); context.query = query; context.discoveryMode = true; context.discoveryPending = true
        context.discovery = nil; context.discoveryError = nil; loading = false; keyboardVisible = false
        let gen = generation, brief = context.discoveryContext, start = clock()
        discoveryTask = Task {
            defer { if self.generation == gen { self.context.discoveryPending = false; self.discoveryTask = nil } }
            var request = BridgeRequest("discover",["prompt":.string(query),"context":.string(brief)])
            var jobID: String?
            for _ in 0..<165 {
                guard !Task.isCancelled, self.generation == gen, self.context.discoveryMode else { return }
                if self.clock() - start >= 40 { break }
                // Share the short transport fairly with snapshots. Never replay a start request.
                while self.inFlight != nil && !Task.isCancelled && self.generation == gen && self.clock() - start < 40 {
                    try? await Task.sleep(nanoseconds:100_000_000)
                }
                guard !Task.isCancelled, self.generation == gen, self.clock() - start < 40 else { break }
                let reply = await self.perform(request)
                guard !Task.isCancelled, self.generation == gen else { return }
                guard let reply else { self.context.discoveryError = self.discoveryFailure("DISCOVERY_UNAVAILABLE"); return }
                guard reply.outcome == "observed" else { self.context.discoveryError = self.discoveryFailure(reply.error["code"].text ?? ""); return }
                guard let id = reply.data["job_id"].text, id.range(of:"^[0-9a-f]{32}$",options:.regularExpression) != nil,
                      jobID == nil || jobID == id else { self.context.discoveryError = self.discoveryFailure("DISCOVERY_INVALID_RESPONSE"); return }
                jobID = id
                switch reply.data["status"].text {
                case "completed":
                    guard let result = MusicDiscoveryResult(reply.data["result"]) else { self.context.discoveryError = self.discoveryFailure("DISCOVERY_INVALID_RESPONSE"); return }
                    self.recordDiscoveryTiming(elapsed:self.clock()-start,data:reply.data)
                    self.context.discovery = result; self.status = ""; return
                case "failed": self.context.discoveryError = self.discoveryFailure(reply.data["error_code"].text ?? ""); return
                case "pending": request = BridgeRequest("discovery_status",["job_id":.string(id)])
                default: self.context.discoveryError = self.discoveryFailure("DISCOVERY_INVALID_RESPONSE"); return
                }
                try? await Task.sleep(nanoseconds:Self.discoveryPollNanoseconds(reply.data))
            }
            if self.generation == gen && !Task.isCancelled { self.context.discoveryError = self.discoveryFailure("DISCOVERY_TIMEOUT") }
        }
    }
    func submitTypedSearch() {
        guard context.screen == .ask, voiceState != "recording", voiceState != "authorizing" else { return }
        submitSearch(context.query)
    }
    func submitVoice() {
        guard context.screen == .ask, !context.typing, voiceState == "stopped" else { return }
        stopVoice(); submitSearch(transcript)
    }
    private func submitSearch(_ text: String) {
        let query = text.trimmingCharacters(in:.whitespacesAndNewlines)
        guard !query.isEmpty, query.utf8.count <= 1000 else { status = "Enter a shorter search, with at least one word."; return }
        let kind = context.kind, brief = context.discoveryContext
        let session = context.searchSessionID ?? UUID()
        let original = context.originalDiscoveryRequest.isEmpty ? query : context.originalDiscoveryRequest
        context.query = query; context.searchSessionID = session; keyboardVisible = false
        navigate(.find); context.query = query; context.kind = kind; context.discoveryContext = brief
        context.searchSessionID = session
        // Recording is a transient step. Keep the entry page, not a trail of
        // completed microphones and superseded refinements. Cancel before
        // submission still returns to the preceding results unchanged.
        while let previous = history.last,
              previous.searchSessionID == session,
              [.ask,.find].contains(previous.screen) { history.removeLast() }
        context.originalDiscoveryRequest = original
        beginDiscovery(query) // Text only; selecting a suggestion still cannot play.
    }
}
