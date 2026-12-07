import AVFoundation
import CoreImage
import SwiftUI
import UIKit

// One bundled, silent clip. No network media and no AVAudioSession changes.
enum PresenceVideoMedia {
    static var url: URL? { Bundle.main.url(forResource:"PresenceShoreline",withExtension:"mp4") }

    static func composition(asset: AVAsset, light: RGB) async throws -> AVVideoComposition {
        let context = CIContext(options:[.cacheIntermediates:false])
        return try await AVVideoComposition.videoComposition(with:asset,applyingCIFiltersWithHandler: { request in
            let source = request.sourceImage
            let gray = source.applyingFilter("CIColorControls",parameters:[kCIInputSaturationKey:0,kCIInputBrightnessKey:0.06])
            let colored = gray.applyingFilter("CIColorMatrix",parameters:[
                "inputRVector":CIVector(x:light.r,y:0,z:0,w:0),
                "inputGVector":CIVector(x:0,y:light.g,z:0,w:0),
                "inputBVector":CIVector(x:0,y:0,z:light.b,w:0)])
            request.finish(with:colored.cropped(to:source.extent),context:context)
        })
    }

    // Used by deterministic native screenshots, not by the foreground decoder.
    static func reviewFrame(at seconds: TimeInterval, palette: FieldPalette) async throws -> UIImage {
        guard let url else { throw CocoaError(.fileNoSuchFile) }
        let asset = AVURLAsset(url:url)
        let generator = AVAssetImageGenerator(asset:asset)
        generator.appliesPreferredTrackTransform = true
        generator.videoComposition = try await composition(asset:asset,light:palette.light)
        generator.requestedTimeToleranceBefore = .zero
        generator.requestedTimeToleranceAfter = .zero
        let duration = try await asset.load(.duration).seconds
        let time = max(0,min(seconds,max(0,duration-1.0/24)))
        let result = try await generator.image(at:CMTime(seconds:time,preferredTimescale:600))
        return UIImage(cgImage:result.image)
    }
}

enum PresenceVideoPolicy {
    static func shouldPlay(animated: Bool, reduceMotion: Bool, active: Bool, reviewTime: TimeInterval?) -> Bool {
        animated && !reduceMotion && active && reviewTime == nil
    }
}

@MainActor final class PresenceVideoController: ObservableObject {
    @Published private(set) var player: AVQueuePlayer?
    @Published private(set) var failed = false
    private var looper: AVPlayerLooper?
    private var prepareTask: Task<Void,Never>?
    private var generation = UUID()
    private var requestedLight: RGB?
    private var backgroundObserver: NSObjectProtocol?
    private var failureObserver: NSObjectProtocol?
    private let mediaURL: URL?
    var isLooping: Bool { looper != nil }

    init(url: URL? = PresenceVideoMedia.url) {
        mediaURL = url
        backgroundObserver = NotificationCenter.default.addObserver(forName:UIApplication.didEnterBackgroundNotification,object:nil,queue:.main) { [weak self] _ in
            Task { @MainActor [weak self] in self?.stop() }
        }
    }

    func configure(enabled: Bool, palette: FieldPalette) {
        guard enabled else { stop(); return }
        if requestedLight == palette.light && (prepareTask != nil || player != nil) { return }
        stop(); failed = false
        guard let mediaURL, mediaURL.isFileURL, FileManager.default.fileExists(atPath:mediaURL.path) else { failed = true; return }
        let token = generation
        let light = palette.light
        requestedLight = light
        prepareTask = Task { [weak self] in
            do {
                let asset = AVURLAsset(url:mediaURL)
                let videos = try await asset.loadTracks(withMediaType:.video)
                let audio = try await asset.loadTracks(withMediaType:.audio)
                guard !videos.isEmpty, audio.isEmpty else { throw CocoaError(.fileReadCorruptFile) }
                let composition = try await PresenceVideoMedia.composition(asset:asset,light:light)
                guard !Task.isCancelled, let self, self.generation == token else { return }
                let item = AVPlayerItem(asset:asset)
                item.videoComposition = composition
                let queue = AVQueuePlayer()
                queue.isMuted = true; queue.volume = 0
                queue.allowsExternalPlayback = false
                queue.preventsDisplaySleepDuringVideoPlayback = false
                queue.audiovisualBackgroundPlaybackPolicy = .pauses
                self.looper = AVPlayerLooper(player:queue,templateItem:item)
                self.player = queue
                self.prepareTask = nil
                self.failureObserver = NotificationCenter.default.addObserver(forName:.AVPlayerItemFailedToPlayToEndTime,object:nil,queue:.main) { [weak self] notification in
                    guard let item = notification.object as? AVPlayerItem else { return }
                    Task { @MainActor [weak self] in
                        guard let self, self.player?.items().contains(where:{ $0 === item }) == true else { return }
                        self.stop(); self.failed = true
                    }
                }
                queue.play()
            } catch {
                guard !Task.isCancelled, let self, self.generation == token else { return }
                self.prepareTask = nil; self.failed = true
            }
        }
    }

    // Release the queue, items, composition and loop decoder, rather than merely
    // pausing an invisible player. Called on dark, wake, background and removal.
    func stop() {
        generation = UUID()
        prepareTask?.cancel(); prepareTask = nil
        if let failureObserver { NotificationCenter.default.removeObserver(failureObserver) }
        failureObserver = nil
        player?.pause()
        looper?.disableLooping(); looper = nil
        player?.removeAllItems(); player = nil
        requestedLight = nil
    }

    deinit {
        prepareTask?.cancel()
        if let backgroundObserver { NotificationCenter.default.removeObserver(backgroundObserver) }
        if let failureObserver { NotificationCenter.default.removeObserver(failureObserver) }
    }
}

@MainActor final class PresenceVideoSurface: UIView {
    override class var layerClass: AnyClass { AVPlayerLayer.self }
    var videoLayer: AVPlayerLayer { layer as! AVPlayerLayer }
    private var readyObservation: NSKeyValueObservation?
    override init(frame: CGRect) {
        super.init(frame:frame)
        backgroundColor = .clear; isUserInteractionEnabled = false
        videoLayer.videoGravity = .resizeAspectFill
        videoLayer.isHidden = true
        readyObservation = videoLayer.observe(\.isReadyForDisplay,options:[.initial,.new]) { [weak self] _,_ in
            Task { @MainActor [weak self] in
                guard let self else { return }
                self.videoLayer.isHidden = !self.videoLayer.isReadyForDisplay
            }
        }
    }
    required init?(coder: NSCoder) { fatalError("init(coder:) has not been implemented") }
    func attach(_ player: AVQueuePlayer?) {
        if videoLayer.player !== player {
            videoLayer.isHidden = true
            videoLayer.player = player
        }
    }
}

struct PresenceVideoSurfaceView: UIViewRepresentable {
    let player: AVQueuePlayer
    func makeUIView(context: Context) -> PresenceVideoSurface {
        let view = PresenceVideoSurface(); view.attach(player); return view
    }
    func updateUIView(_ view: PresenceVideoSurface, context: Context) { view.attach(player) }
    static func dismantleUIView(_ view: PresenceVideoSurface, coordinator: ()) { view.attach(nil) }
}
