import XCTest

final class InteractionTests: XCTestCase {
    func testPhoneLayoutAndRestoredMusicActions() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        XCTAssertTrue(app.buttons["wake-contact"].waitForExistence(timeout:5)); app.buttons["wake-contact"].tap()
        let play = app.buttons["play-pause"]
        XCTAssertTrue(play.waitForExistence(timeout:10))
        XCTAssertGreaterThanOrEqual(play.frame.width,76)
        XCTAssertGreaterThanOrEqual(app.buttons["previous"].frame.width,72)
        XCTAssertGreaterThanOrEqual(app.buttons["next"].frame.width,72)
        XCTAssertEqual(app.buttons["amp-down"].label,"Volume down")
        XCTAssertFalse(app.staticTexts["AMP"].exists)
        let screen = app.windows.firstMatch.frame
        XCTAssertLessThan(app.buttons["library"].frame.maxX,screen.maxX - 8)
        XCTAssertGreaterThan(app.buttons["library"].frame.maxX,screen.maxX - 110)
        // iPhone 11 landscape safe area: 44 pt at each side, 21 pt below.
        for id in ["previous","play-pause","next","now-artist","now-album","up-next","ask","library"] {
            let frame = app.buttons[id].frame
            XCTAssertGreaterThanOrEqual(frame.minX,screen.minX + 52,id)
            XCTAssertLessThanOrEqual(frame.maxX,screen.maxX - 52,id)
            XCTAssertLessThanOrEqual(frame.maxY,screen.maxY - 29,id)
        }
        XCTAssertFalse(app.buttons["now-like"].exists)
        app.buttons["now-artist"].tap()
        let membership = app.buttons["membership-write"]
        XCTAssertTrue(membership.waitForExistence(timeout:5)); expectLabel(membership,"Follow")
        membership.tap(); expectLabel(membership,"Unfollow")
        membership.tap(); expectLabel(membership,"Follow")
        app.buttons["artist-tab-tracks"].tap()
        let artist = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); artist.name = "Artist-tracks-full-phone"; artist.lifetime = .keepAlways; add(artist)
        app.buttons["artist-read-more"].tap()
        XCTAssertTrue(app.staticTexts.containing(NSPredicate(format:"label CONTAINS %@","fictional ensemble")).firstMatch.waitForExistence(timeout:5))
        app.buttons["back"].tap()
        app.coordinate(withNormalizedOffset:CGVector(dx:0.7,dy:0.85)).press(forDuration:0.8)
        XCTAssertTrue(app.buttons["back"].waitForExistence(timeout:5))
        XCTAssertFalse(app.buttons["back-now"].exists)
        app.buttons["back"].tap()
        app.buttons["now-album"].tap()
        XCTAssertTrue(membership.waitForExistence(timeout:5)); expectLabel(membership,"Add to library")
        membership.tap(); expectLabel(membership,"Remove from library")
        membership.tap(); expectLabel(membership,"Add to library")
        let detail = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); detail.name = "Remediation-album-actions"; detail.lifetime = .keepAlways; add(detail)
        app.buttons["back"].tap()
        let image = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); image.name = "Remediation-full-phone"; image.lifetime = .keepAlways; add(image)
    }
    func testPlaybackButtonsDispatchFromRealScreens() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        XCTAssertTrue(app.buttons["wake-contact"].waitForExistence(timeout:5)); app.buttons["wake-contact"].tap()
        let transport = app.buttons["play-pause"]
        XCTAssertTrue(transport.waitForExistence(timeout:5))
        transport.tap(); expectLabel(transport,"Resume")
        transport.tap(); expectLabel(transport,"Pause")
        app.buttons["up-next"].tap()
        let queued = app.buttons["queue-1"]
        XCTAssertTrue(queued.waitForExistence(timeout:5)); queued.tap()
        XCTAssertTrue(app.staticTexts["PLAYING NOW"].waitForExistence(timeout:5))
        app.buttons["back"].tap()
        XCTAssertTrue(app.staticTexts["Soft Light"].waitForExistence(timeout:5))
        app.buttons["now-album"].tap()
        let track = app.buttons["row-inputs/tidal/tracks/103"]
        XCTAssertTrue(track.waitForExistence(timeout:5)); track.tap()
        let play = app.buttons["play-detail"]
        XCTAssertTrue(play.waitForExistence(timeout:5)); play.tap(); expectLabel(play,"Playing")
        let capture = XCTAttachment(screenshot:XCUIScreen.main.screenshot())
        capture.name = "Verified-track-play"; capture.lifetime = .keepAlways; add(capture)
    }
    private func expectLabel(_ element: XCUIElement,_ label: String) {
        let changed = XCTNSPredicateExpectation(predicate:NSPredicate(format:"label == %@",label),object:element)
        XCTAssertEqual(XCTWaiter.wait(for:[changed],timeout:5),.completed)
    }
    func testSystemKeyboardAndLandscapeMask() {
        let app = XCUIApplication()
        app.launchArguments = ["--fixture","--review-state","ask-idle"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        let record = app.buttons["voice-record"]
        XCTAssertTrue(record.waitForExistence(timeout:10)); expectLabel(record,"Start recording")
        XCTAssertFalse(app.keyboards.firstMatch.exists)
        let idle = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); idle.name = "Find-idle"; idle.lifetime = .keepAlways; add(idle)
        let field = app.textFields["typed-query"]
        XCTAssertTrue(field.waitForExistence(timeout:5)); field.tap(); field.typeText("Evening listening")
        XCTAssertTrue(app.keyboards.firstMatch.waitForExistence(timeout:5))
        let image = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); image.name = "Find-system-keyboard"; image.lifetime = .keepAlways; add(image)
        let search = app.buttons.matching(NSPredicate(format:"identifier == %@","search")).element
        XCTAssertTrue(search.exists)
        search.coordinate(withNormalizedOffset:CGVector(dx:0.1,dy:0.5)).tap()
        assertKeyboardDismissed(app)
        XCTAssertTrue(app.buttons["filter-albums"].waitForExistence(timeout:5))
        app.buttons["back"].tap()
        expectLabel(record,"Start recording")
        XCTAssertTrue(field.waitForExistence(timeout:5)); field.tap(); field.typeText("Quiet piano\n")
        assertKeyboardDismissed(app)
        let result = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); result.name = "Find-after-search"; result.lifetime = .keepAlways; add(result)
        XCTAssertEqual(app.statusBars.count,0)
    }
    func testVoiceStartsOnlyOnTapAndUsesSharedResults() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        XCTAssertTrue(app.buttons["wake-contact"].waitForExistence(timeout:5)); app.buttons["wake-contact"].tap()
        XCTAssertFalse(app.buttons["find"].exists); app.buttons["ask"].tap()
        let record = app.buttons["voice-record"]
        XCTAssertTrue(record.waitForExistence(timeout:5)); expectLabel(record,"Start recording")
        record.tap(); expectLabel(record,"Stop recording")
        let ready = XCTNSPredicateExpectation(predicate:NSPredicate(format:"enabled == true"),object:app.buttons["voice-search"])
        XCTAssertEqual(XCTWaiter.wait(for:[ready],timeout:8),.completed)
        app.buttons["voice-search"].tap()
        XCTAssertTrue(app.buttons["filter-albums"].waitForExistence(timeout:5))
        app.buttons["back"].tap(); expectLabel(record,"Start recording")
        XCTAssertFalse(app.buttons["voice-search"].exists)
    }
    func testFirstContactRevealsWithoutTransportCommand() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture"]
        XCUIDevice.shared.orientation = .landscapeLeft
        app.launch()
        let wake = app.buttons["wake-contact"]
        XCTAssertTrue(wake.waitForExistence(timeout:5)); wake.tap()
        XCTAssertTrue(app.buttons["play-pause"].waitForExistence(timeout:5))
        XCTAssertTrue(app.staticTexts["A Still Morning"].exists)
        XCTAssertEqual(app.buttons["play-pause"].label,"Pause")
        XCTAssertGreaterThan(app.windows.firstMatch.frame.width,app.windows.firstMatch.frame.height)
        let image = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); image.name = "First-contact-touched"; image.lifetime = .keepAlways; add(image)
        app.buttons["ask"].tap()
        XCTAssertTrue(app.buttons["voice-record"].waitForExistence(timeout:5))
        expectLabel(app.buttons["voice-record"],"Start recording")
        XCTAssertFalse(app.buttons["ask"].exists)
    }
    func testPresenceAndDarkWakeOnPhoneWithoutTriggeringPlayback() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture","--rest-test"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        let wake = app.buttons["wake-contact"]
        XCTAssertTrue(wake.waitForExistence(timeout:5)); wake.tap()
        XCTAssertTrue(app.buttons["play-pause"].waitForExistence(timeout:5))
        let quiet = XCTNSPredicateExpectation(predicate:NSPredicate(format:"exists == false"),object:app.staticTexts["A Still Morning"])
        XCTAssertEqual(XCTWaiter.wait(for:[quiet],timeout:20),.completed)
        let water = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); water.name = "Presence-full-phone"; water.lifetime = .keepAlways; add(water)
        wake.tap(); XCTAssertTrue(app.buttons["play-pause"].waitForExistence(timeout:5))
        expectLabel(app.buttons["play-pause"],"Pause")
        app.buttons["now-album"].tap(); XCTAssertTrue(app.buttons["back"].waitForExistence(timeout:5))
        let dark = XCTNSPredicateExpectation(predicate:NSPredicate(format:"exists == false"),object:app.buttons["back"])
        XCTAssertEqual(XCTWaiter.wait(for:[dark],timeout:35),.completed)
        let sleep = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); sleep.name = "Dark-full-phone"; sleep.lifetime = .keepAlways; add(sleep)
        wake.tap(); XCTAssertTrue(app.buttons["back"].waitForExistence(timeout:5))
        app.buttons["back"].tap()
        if wake.exists { wake.tap() }
        XCTAssertTrue(app.buttons["play-pause"].waitForExistence(timeout:5)); expectLabel(app.buttons["play-pause"],"Pause")
    }
    private func assertKeyboardDismissed(_ app: XCUIApplication) {
        let hidden = XCTNSPredicateExpectation(predicate:NSPredicate(format:"exists == false"),object:app.keyboards.firstMatch)
        XCTAssertEqual(XCTWaiter.wait(for:[hidden],timeout:5),.completed)
    }
}
