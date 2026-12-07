import AVFoundation
import CryptoKit
import XCTest
import UIKit
@testable import StillWater

@MainActor final class PresenceVideoTests: XCTestCase {
    func testApprovedMediaIsBundledSilentAndDecodable() async throws {
        let url = try XCTUnwrap(PresenceVideoMedia.url)
        let data = try Data(contentsOf:url)
        XCTAssertEqual(SHA256.hash(data:data).map { String(format:"%02x",$0) }.joined(),
                       "e1a336509946e88aa473a02a1eaf0d8c350f8c05905f383799b1f77fe00c8e11")
        let asset = AVURLAsset(url:url)
        let audio = try await asset.loadTracks(withMediaType:.audio)
        let tracks = try await asset.loadTracks(withMediaType:.video)
        XCTAssertTrue(audio.isEmpty,"Decorative water must never carry sound or need an audio-session change")
        let video = try XCTUnwrap(tracks.first)
        let size = try await video.load(.naturalSize)
        let fps = try await video.load(.nominalFrameRate)
        let duration = try await asset.load(.duration)
        XCTAssertEqual(size,CGSize(width:1420,height:652)); XCTAssertEqual(fps,24,accuracy:0.01)
        XCTAssertEqual(duration.seconds,12.041667,accuracy:0.05)
        let frame = try await PresenceVideoMedia.reviewFrame(at:4,palette:.fallback("sage"))
        XCTAssertNotNil(frame.cgImage)
    }

    func testPlaybackPolicyRequiresVisibleActiveMotion() {
        XCTAssertTrue(PresenceVideoPolicy.shouldPlay(animated:true,reduceMotion:false,active:true,reviewTime:nil))
        XCTAssertFalse(PresenceVideoPolicy.shouldPlay(animated:false,reduceMotion:false,active:true,reviewTime:nil))
        XCTAssertFalse(PresenceVideoPolicy.shouldPlay(animated:true,reduceMotion:true,active:true,reviewTime:nil))
        XCTAssertFalse(PresenceVideoPolicy.shouldPlay(animated:true,reduceMotion:false,active:false,reviewTime:nil))
        XCTAssertFalse(PresenceVideoPolicy.shouldPlay(animated:true,reduceMotion:false,active:true,reviewTime:0))
    }

    func testStoppingDuringPreparationCannotInstallLateDecoder() async throws {
        let controller = PresenceVideoController()
        controller.configure(enabled:true,palette:.fallback("sage"))
        controller.stop()
        try await Task.sleep(nanoseconds:300_000_000)
        XCTAssertNil(controller.player); XCTAssertFalse(controller.isLooping)
    }

    func testForegroundPlaybackIsSilentAndStopReleasesQueue() async throws {
        let controller = PresenceVideoController()
        defer { controller.stop() }
        controller.configure(enabled:true,palette:.fallback("sage"))
        let queue = try await prepared(controller)
        XCTAssertTrue(queue.isMuted); XCTAssertEqual(queue.volume,0)
        XCTAssertFalse(queue.allowsExternalPlayback)
        XCTAssertFalse(queue.preventsDisplaySleepDuringVideoPlayback)
        XCTAssertEqual(queue.audiovisualBackgroundPlaybackPolicy,.pauses)
        XCTAssertTrue(controller.isLooping)
        // Re-renders must keep the same decoder instead of restarting the clip.
        controller.configure(enabled:true,palette:.fallback("sage"))
        XCTAssertTrue(controller.player === queue)
        controller.configure(enabled:false,palette:.fallback("sage"))
        XCTAssertNil(controller.player); XCTAssertFalse(controller.isLooping)
        XCTAssertTrue(queue.items().isEmpty); XCTAssertEqual(queue.rate,0)
    }

    func testBackgroundNotificationReleasesPreparedDecoder() async throws {
        let controller = PresenceVideoController()
        defer { controller.stop() }
        controller.configure(enabled:true,palette:.fallback("sage"))
        let queue = try await prepared(controller)
        NotificationCenter.default.post(name:UIApplication.didEnterBackgroundNotification,object:nil)
        try await Task.sleep(nanoseconds:100_000_000)
        XCTAssertNil(controller.player); XCTAssertFalse(controller.isLooping)
        XCTAssertTrue(queue.items().isEmpty); XCTAssertEqual(queue.rate,0)
    }

    func testUnavailableMediaKeepsStillFallbackWithoutPlayer() {
        let controller = PresenceVideoController(url:nil)
        controller.configure(enabled:true,palette:.fallback("sage"))
        XCTAssertTrue(controller.failed); XCTAssertNil(controller.player)
        let network = PresenceVideoController(url:URL(string:"https://example.invalid/water.mp4"))
        network.configure(enabled:true,palette:.fallback("sage"))
        XCTAssertTrue(network.failed); XCTAssertNil(network.player)
    }

    private func prepared(_ controller: PresenceVideoController) async throws -> AVQueuePlayer {
        for _ in 0..<100 {
            if let player = controller.player { return player }
            if controller.failed { break }
            try await Task.sleep(nanoseconds:50_000_000)
        }
        return try XCTUnwrap(controller.player,"Bundled decorative clip failed to prepare")
    }
}
