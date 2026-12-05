import XCTest
@testable import StillWater

@MainActor final class DisplayTests: XCTestCase {
    func testTwoMinuteDeadlineIncludesStillAndPresenceWithoutNetworkReset() async {
        var time = 100.0, held = false
        var brightness: Double?
        let transport = FixtureTransport(), model = ControllerModel(transport:transport,clock:{time},restore:false)
        model.preferences = DisplayPreferences(); model.active = true
        model.applyIdlePolicy = { held = $0 }; model.applyBrightness = { brightness = $0 }
        model.contactEnded(); XCTAssertEqual(model.rest,.touched); XCTAssertTrue(held)
        time = 108; model.updateDisplayState(); XCTAssertEqual(model.rest,.still); XCTAssertTrue(held)
        time = 144.9; await model.refresh(); model.updateDisplayState(); XCTAssertEqual(model.rest,.still)
        time = 145; model.updateDisplayState(); XCTAssertEqual(model.rest,.presence)
        XCTAssertTrue(held); XCTAssertEqual(brightness,0.35); XCTAssertFalse(model.controlsAvailable)
        model.preferences.brightness = 0.6; model.updateDisplayState()
        XCTAssertEqual(brightness,0.6,"Presence respects selected brightness without a hidden cap")
        model.preferences.brightness = 0.1; model.updateDisplayState()
        XCTAssertEqual(brightness,0.1,"Presence respects a deliberately low brightness")
        time = 219.9; await model.refresh(); model.updateDisplayState(); XCTAssertEqual(model.rest,.presence)
        time = 220; model.updateDisplayState(); XCTAssertEqual(model.rest,.asleep)
        XCTAssertFalse(held); XCTAssertEqual(brightness,0); XCTAssertTrue(transport.mutations.isEmpty)
        model.deactivate(); XCTAssertNil(brightness)
    }
    func testRestWakeConsumesContactRequiresFreshStateAndPreservesArtwork() async throws {
        for resting in [Rest.presence,.asleep] {
            var time = 100.0
            let transport = FixtureTransport(), model = ControllerModel(transport:transport,clock:{time},restore:false)
            model.preferences = DisplayPreferences(); model.active = true
            await model.refresh(); await model.loadArtwork(); model.contactEnded()
            let original = try XCTUnwrap(model.artwork).renderID
            model.rest = resting
            model.contactEnded(); XCTAssertEqual(model.rest,.waking); XCTAssertTrue(model.consumeContact)
            XCTAssertFalse(model.controlsAvailable); XCTAssertEqual(model.artwork?.renderID,original)
            model.mutate("transport",["command":.string("pause")]); XCTAssertTrue(transport.mutations.isEmpty)
            time += 0.2; model.contactEnded(); model.noteContact() // Held/repeated wake contacts cannot act.
            time += 0.21; model.updateDisplayState()
            XCTAssertEqual(model.rest,.touched); XCTAssertFalse(model.consumeContact)
            XCTAssertFalse(model.controlsAvailable)
            await model.refresh(); XCTAssertTrue(model.controlsAvailable)
            XCTAssertTrue(transport.mutations.isEmpty); model.deactivate()
        }
    }
    func testSecondarySleepKeepsNavigationAndContactRestartsDeadline() {
        var time = 100.0
        let model = ControllerModel(transport:FixtureTransport(),clock:{time},restore:false)
        model.preferences = DisplayPreferences(); model.active = true; model.contactEnded()
        model.context.screen = .detail; model.context.selected.title = "Retained album"
        time = 150; model.updateDisplayState(); XCTAssertNotEqual(model.rest,.presence)
        model.noteContact(); time = 269.9; model.updateDisplayState(); XCTAssertNotEqual(model.rest,.asleep)
        time = 270; model.updateDisplayState(); XCTAssertEqual(model.rest,.asleep)
        model.contactEnded(); time += 0.41; model.updateDisplayState()
        XCTAssertEqual(model.context.screen,.detail); XCTAssertEqual(model.context.selected.title,"Retained album")
        XCTAssertFalse(model.consumeContact); model.deactivate()
    }
    func testDisplayPreferencesMigrateAndKeepPresenceBeforeDark() throws {
        let old = Data(#"{"palette":"sand","brightness":0.3,"timeout":120}"#.utf8)
        let migrated = try JSONDecoder().decode(DisplayPreferences.self,from:old)
        XCTAssertEqual(migrated.presenceDelay,45); XCTAssertEqual(migrated.palette,"sand")
        var preferences = migrated; preferences.presenceDelay = 90
        let roundTrip = try JSONDecoder().decode(DisplayPreferences.self,from:JSONEncoder().encode(preferences))
        XCTAssertEqual(roundTrip.presenceDelay,90)
        preferences.setTimeout(30); XCTAssertEqual(preferences.presenceDelay,15)
        XCTAssertEqual(preferences.timeout,30)
    }
    func testQuietPresenceWhenPausedStoppedOrStateIsStale() async {
        var time = 100.0
        let model = ControllerModel(transport:FixtureTransport(),clock:{time},restore:false)
        model.active = true; await model.refresh(); XCTAssertTrue(model.presencePlaying)
        model.player.state = "paused"; XCTAssertFalse(model.presencePlaying)
        model.player.state = "stopped"; XCTAssertFalse(model.presencePlaying)
        model.player.state = "playing"; time += 10; XCTAssertFalse(model.presencePlaying)
        model.deactivate()
    }
    func testDarkStopsSchedulerAndDeactivationRestoresBrightness() async {
        var time = 100.0, held = false
        var brightness: Double?
        let model = ControllerModel(transport:FixtureTransport(),clock:{time},restore:false)
        model.preferences = DisplayPreferences(); model.active = true; model.contactEnded()
        model.applyIdlePolicy = { held = $0 }; model.applyBrightness = { brightness = $0 }
        time = 220; model.tick()
        XCTAssertEqual(model.rest,.asleep); XCTAssertNil(model.inFlight)
        await Task.yield(); XCTAssertNil(model.inFlight); XCTAssertFalse(held); XCTAssertEqual(brightness,0)
        model.deactivate(); XCTAssertNil(brightness)
    }
}
