import XCTest
import UIKit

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
        app.buttons["voice-keyboard"].tap()
        let field = app.textFields["typed-query"]
        XCTAssertTrue(field.waitForExistence(timeout:5)); field.tap(); field.typeText("Evening listening")
        XCTAssertTrue(app.keyboards.firstMatch.waitForExistence(timeout:5))
        let image = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); image.name = "Find-system-keyboard"; image.lifetime = .keepAlways; add(image)
        let search = app.buttons.matching(NSPredicate(format:"identifier == %@","search")).element
        XCTAssertTrue(search.exists)
        search.coordinate(withNormalizedOffset:CGVector(dx:0.1,dy:0.5)).tap()
        assertKeyboardDismissed(app)
        let choice = app.buttons["discovery-choice-0"]
        XCTAssertTrue(choice.waitForExistence(timeout:5)); XCTAssertTrue(choice.isHittable)
        XCTAssertFalse(app.buttons["filter-albums"].exists)
        choice.tap()
        XCTAssertTrue(app.buttons["filter-artists"].waitForExistence(timeout:5))
        XCTAssertTrue(app.buttons.matching(NSPredicate(format:"identifier BEGINSWITH %@","row-inputs/tidal/artists/")).firstMatch.waitForExistence(timeout:5))
        app.buttons["back"].tap()
        XCTAssertTrue(choice.waitForExistence(timeout:5))
        app.buttons["back"].tap()
        XCTAssertTrue(app.buttons["ask"].waitForExistence(timeout:5))
        app.buttons["ask"].tap()
        app.buttons["voice-keyboard"].tap()
        XCTAssertTrue(field.waitForExistence(timeout:5)); field.tap(); field.typeText("Quiet piano\n")
        assertKeyboardDismissed(app)
        let result = XCTAttachment(screenshot:XCUIScreen.main.screenshot()); result.name = "Find-after-search"; result.lifetime = .keepAlways; add(result)
        XCTAssertEqual(app.statusBars.count,0)
    }
    func testNowMicStartsListeningAndSilenceFindsMusicWithoutMoreTaps() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        XCTAssertTrue(app.buttons["wake-contact"].waitForExistence(timeout:5)); app.buttons["wake-contact"].tap()
        XCTAssertFalse(app.buttons["find"].exists); app.buttons["ask"].tap()
        let record = app.buttons["voice-record"]
        XCTAssertTrue(record.waitForExistence(timeout:5)); expectLabel(record,"Search now")
        let choice = app.buttons["discovery-choice-0"]
        XCTAssertTrue(choice.waitForExistence(timeout:10)); XCTAssertTrue(choice.isHittable)
        choice.tap()
        XCTAssertTrue(app.buttons["filter-artists"].waitForExistence(timeout:5))
        XCTAssertTrue(app.buttons.matching(NSPredicate(format:"identifier BEGINSWITH %@","row-inputs/tidal/artists/")).firstMatch.waitForExistence(timeout:5))
        app.buttons["back"].tap(); XCTAssertTrue(choice.waitForExistence(timeout:5))
        app.buttons["back"].tap()
        XCTAssertTrue(app.buttons["ask"].waitForExistence(timeout:5))
        XCTAssertFalse(app.buttons["voice-search"].exists)
    }
    func testDiscoveryViewportKeepsFooterTouchableAndCanExploreLastChoice() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture","--review-state","discovery-ready"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        let refine = app.buttons["discovery-refine"]
        XCTAssertTrue(refine.waitForExistence(timeout:10)); XCTAssertTrue(refine.isHittable)
        // This footer occupies the old offscreen third-row layout frame.
        refine.tap()
        XCTAssertTrue(app.buttons["voice-record"].waitForExistence(timeout:5))
        app.buttons["back"].tap()
        let scroll = app.scrollViews["discovery-scroll"]
        XCTAssertTrue(scroll.waitForExistence(timeout:5)); scroll.swipeUp()
        let last = app.buttons["discovery-choice-2"]
        XCTAssertTrue(last.waitForExistence(timeout:5)); XCTAssertTrue(last.isHittable)
        last.tap()
        XCTAssertTrue(app.buttons["filter-artists"].waitForExistence(timeout:5))
        XCTAssertTrue(app.buttons.matching(NSPredicate(format:"identifier BEGINSWITH %@","row-inputs/tidal/artists/")).firstMatch.waitForExistence(timeout:5))
    }
    func testFirstContactRevealsWithoutTransportCommand() {
        // Existing NOW entry remains a new search.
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
        expectLabel(app.buttons["voice-record"],"Search now")
        XCTAssertFalse(app.buttons["ask"].exists)
    }
    func testClarificationOffersAnswerAndSeparateNewSearch() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture","--review-state","discovery-clarify"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        let answer = app.buttons["discovery-refine"]
        XCTAssertTrue(answer.waitForExistence(timeout:10)); XCTAssertEqual(answer.label,"Answer")
        XCTAssertTrue(answer.isHittable); XCTAssertEqual(app.buttons["results-mic"].label,"Answer")
        XCTAssertTrue(app.buttons["discovery-new"].isHittable)
        answer.tap(); XCTAssertTrue(app.buttons["voice-record"].waitForExistence(timeout:5))
        expectLabel(app.buttons["voice-record"],"Search now")
        app.buttons["back"].tap(); XCTAssertTrue(answer.waitForExistence(timeout:5))
        app.buttons["discovery-new"].tap()
        XCTAssertTrue(app.buttons["voice-record"].waitForExistence(timeout:5))
        expectLabel(app.buttons["voice-record"],"Search now")
    }
    func testFindingMusicPoolMovesAndBackExitsWithoutOpeningMicrophone() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture","--review-state","discovery-pending"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        XCTAssertTrue(app.buttons["discovery-refine"].waitForExistence(timeout:10))
        Thread.sleep(forTimeInterval:1)
        let first = XCUIScreen.main.screenshot()
        let before = XCTAttachment(screenshot:first); before.name = "Finding-pool-full-phone"; before.lifetime = .keepAlways; add(before)
        Thread.sleep(forTimeInterval:3)
        let second = XCUIScreen.main.screenshot()
        let after = XCTAttachment(screenshot:second); after.name = "Finding-pool-after-3s"; after.lifetime = .keepAlways; add(after)
        let delta = waterDifference(first.image,second.image)
        print("SEARCH_MOTION mean_channel_delta=\(delta.mean) changed_fraction=\(delta.fraction)")
        XCTAssertGreaterThan(delta.mean,0.25)
        XCTAssertGreaterThan(delta.fraction,0.015)
        app.buttons["back"].tap()
        XCTAssertTrue(app.buttons["ask"].waitForExistence(timeout:5))
        XCTAssertFalse(app.buttons["voice-record"].exists)
    }
    func testSearchShortcutReturnsDirectlyToNow() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        XCTAssertTrue(app.buttons["wake-contact"].waitForExistence(timeout:5)); app.buttons["wake-contact"].tap()
        app.buttons["ask"].tap()
        XCTAssertTrue(app.buttons["discovery-choice-0"].waitForExistence(timeout:10))
        app.buttons["discovery-choice-0"].tap()
        XCTAssertTrue(app.buttons["search-now"].waitForExistence(timeout:5))
        app.buttons["search-now"].tap()
        XCTAssertTrue(app.buttons["ask"].waitForExistence(timeout:5))
        XCTAssertFalse(app.buttons["voice-record"].exists)
    }
    func testPresenceAndDarkWakeOnPhoneWithoutTriggeringPlayback() {
        let app = XCUIApplication(); app.launchArguments = ["--fixture","--rest-test"]
        XCUIDevice.shared.orientation = .landscapeLeft; app.launch()
        let wake = app.buttons["wake-contact"]
        XCTAssertTrue(wake.waitForExistence(timeout:5)); wake.tap()
        XCTAssertTrue(app.buttons["play-pause"].waitForExistence(timeout:5))
        let quiet = XCTNSPredicateExpectation(predicate:NSPredicate(format:"exists == false"),object:app.staticTexts["A Still Morning"])
        XCTAssertEqual(XCTWaiter.wait(for:[quiet],timeout:20),.completed)
        // Let the bundled decoder replace the loading still before comparing two
        // moving frames. A still-to-video transition alone must not pass motion.
        Thread.sleep(forTimeInterval:2)
        let firstWater = XCUIScreen.main.screenshot()
        let water = XCTAttachment(screenshot:firstWater); water.name = "Presence-full-phone"; water.lifetime = .keepAlways; add(water)
        // Observe actual foreground video playback, not a frozen review frame.
        Thread.sleep(forTimeInterval:6)
        let laterWater = XCUIScreen.main.screenshot()
        let motion = XCTAttachment(screenshot:laterWater); motion.name = "Presence-full-phone-after-6s"; motion.lifetime = .keepAlways; add(motion)
        let delta = waterDifference(firstWater.image,laterWater.image)
        print("PRESENCE_MOTION mean_channel_delta=\(delta.mean) changed_fraction=\(delta.fraction)")
        XCTAssertGreaterThan(delta.mean,1.0,"Quiet water must visibly evolve while idle")
        XCTAssertLessThan(delta.mean,30.0,"A transition to black must not count as gentle water movement")
        XCTAssertGreaterThan(delta.fraction,0.12,"Movement must cover more than isolated pixels or system chrome")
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
    private func waterDifference(_ first: UIImage,_ second: UIImage) -> (mean:Double,fraction:Double) {
        // Sample only central water, excluding the notch, rounded edges and home indicator.
        func pixels(_ image: UIImage) -> [UInt8] {
            let size = 96
            var bytes = [UInt8](repeating:0,count:size*size*4)
            bytes.withUnsafeMutableBytes { buffer in
                let context = CGContext(data:buffer.baseAddress,width:size,height:size,bitsPerComponent:8,
                                        bytesPerRow:size*4,space:CGColorSpaceCreateDeviceRGB(),
                                        bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
                let source = image.cgImage!
                let crop = CGRect(x:CGFloat(source.width)*0.15,y:CGFloat(source.height)*0.15,
                                  width:CGFloat(source.width)*0.7,height:CGFloat(source.height)*0.65)
                context.draw(source.cropping(to:crop)!,in:CGRect(x:0,y:0,width:CGFloat(size),height:CGFloat(size)))
            }
            return bytes
        }
        let a = pixels(first), b = pixels(second)
        var total = 0, changed = 0
        for offset in stride(from:0,to:a.count,by:4) {
            let delta = (0..<3).reduce(0) { $0 + abs(Int(a[offset+$1])-Int(b[offset+$1])) }
            total += delta
            if delta >= 9 { changed += 1 }
        }
        return (Double(total)/Double(a.count/4*3),Double(changed)/Double(a.count/4))
    }
    private func assertKeyboardDismissed(_ app: XCUIApplication) {
        let hidden = XCTNSPredicateExpectation(predicate:NSPredicate(format:"exists == false"),object:app.keyboards.firstMatch)
        XCTAssertEqual(XCTWaiter.wait(for:[hidden],timeout:5),.completed)
    }
}
