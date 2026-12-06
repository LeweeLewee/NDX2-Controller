import AVFoundation
import Speech

enum SpeechCaptureFailure: Error {
    case speechPermission, microphonePermission, onDeviceUnavailable, interrupted, captureUnavailable
    var message: String {
        switch self {
        case .speechPermission: return "Allow Speech Recognition for Still Water in iPhone Settings, or type below."
        case .microphonePermission: return "Allow Microphone for Still Water in iPhone Settings, or type below."
        case .onDeviceUnavailable: return "On-device speech is unavailable for this phone’s language. You can type below."
        case .interrupted: return "Recording was interrupted. Tap the microphone to try again, or type below."
        case .captureUnavailable: return "Couldn’t capture speech. Tap the microphone to try again, or type below."
        }
    }
}

enum SpeechCaptureEvent {
    case words(String, final: Bool), activity, failed(SpeechCaptureFailure)
}

// Synthetic drivers test lifecycle without CI microphone access or speech services.
@MainActor protocol SpeechCaptureDriver: AnyObject {
    var needsAuthorization: Bool { get }
    func authorize() async -> SpeechCaptureFailure?
    func start(receive: @escaping @MainActor (SpeechCaptureEvent) -> Void) throws
    func cancel()
}

@MainActor final class SpeechCapture {
    private let driver: SpeechCaptureDriver
    private let enabled: () -> Bool
    private var token = UUID()
    private(set) var requestingPermission = false
    weak var model: ControllerModel?
    init(driver: SpeechCaptureDriver? = nil, enabled: @escaping () -> Bool = { RuntimeMode.speechEnabled }) {
        self.driver = driver ?? OnDeviceSpeechDriver(); self.enabled = enabled
    }
    func start() {
        cancel()
        guard let model, model.active, model.context.screen == .ask,
              !model.context.typing, model.voiceState == "recording" else { return }
        guard enabled() else { fail(.onDeviceUnavailable); return }
        let current = token, permissionSetup = driver.needsAuthorization
        requestingPermission = permissionSetup
        if permissionSetup {
            model.voiceState = "authorizing"
            model.voiceMessage = "Allow microphone and speech access when prompted."
        }
        Task { [weak self] in
            guard let self else { return }
            let failure = await driver.authorize()
            guard token == current, let model = self.model, model.context.screen == .ask, !model.context.typing else { return }
            requestingPermission = false
            if let failure { fail(failure); return }
            // Permission sheets can deactivate the scene. Never capture from their
            // callbacks: a new explicit microphone tap starts the first recording.
            if permissionSetup {
                model.voiceState = "idle"
                model.voiceMessage = "Microphone ready. Tap it to speak."
                model.noteContact(); return
            }
            guard model.active, model.voiceState == "recording" else { return }
            do {
                try driver.start { [weak self] event in self?.receive(event, token:current) }
                model.voiceCaptureBegan()
            } catch { fail(error as? SpeechCaptureFailure ?? .captureUnavailable) }
        }
    }
    private func receive(_ event: SpeechCaptureEvent, token current: UUID) {
        guard token == current, let model, model.active, model.context.screen == .ask,
              !model.context.typing, model.voiceState == "recording" else { return }
        switch event {
        case let .words(text, final):
            var bounded = text
            while bounded.utf8.count > 256 { bounded.removeLast() }
            model.transcript = bounded
            if final { model.stopVoice() }
        case .activity: model.noteSpeechActivity()
        case let .failed(failure): fail(failure)
        }
    }
    private func fail(_ failure: SpeechCaptureFailure) {
        cancel(); model?.voiceState = "unavailable"; model?.transcript = ""
        model?.voiceMessage = failure.message
    }
    func cancel() {
        token = UUID(); requestingPermission = false; driver.cancel()
    }
}

@MainActor final class OnDeviceSpeechDriver: SpeechCaptureDriver {
    private var engine = AVAudioEngine()
    private var request: SFSpeechAudioBufferRecognitionRequest?, task: SFSpeechRecognitionTask?
    private var recognizer: SFSpeechRecognizer?
    private var token = UUID(), tapped = false, sessionActive = false
    private var observers: [NSObjectProtocol] = []
    var needsAuthorization: Bool {
        SFSpeechRecognizer.authorizationStatus() == .notDetermined ||
        AVAudioApplication.shared.recordPermission == .undetermined
    }
    func authorize() async -> SpeechCaptureFailure? {
        let current = token
        let speech = await withCheckedContinuation { continuation in
            SFSpeechRecognizer.requestAuthorization { continuation.resume(returning:$0) }
        }
        guard token == current else { return .interrupted }
        guard speech == .authorized else { return .speechPermission }
        let mic = await AVAudioApplication.requestRecordPermission()
        guard token == current else { return .interrupted }
        return mic ? nil : .microphonePermission
    }
    func start(receive: @escaping @MainActor (SpeechCaptureEvent) -> Void) throws {
        guard let recognizer = SFSpeechRecognizer(locale:Locale.current), recognizer.isAvailable,
              recognizer.supportsOnDeviceRecognition else { throw SpeechCaptureFailure.onDeviceUnavailable }
        self.recognizer = recognizer
        let current = token
        let session = AVAudioSession.sharedInstance()
        try session.setCategory(.record,mode:.measurement,options:[])
        try session.setActive(true); sessionActive = true
        engine = AVAudioEngine()
        let input = engine.inputNode, format = input.outputFormat(forBus:0)
        guard format.sampleRate > 0, format.channelCount > 0 else { throw SpeechCaptureFailure.captureUnavailable }
        let req = SFSpeechAudioBufferRecognitionRequest()
        req.requiresOnDeviceRecognition = true; req.shouldReportPartialResults = true; req.taskHint = .search
        request = req
        input.installTap(onBus:0,bufferSize:1024,format:format) { buffer,_ in
            req.append(buffer)
            // Silence follows audio activity, not gaps between transcript callbacks.
            if let samples = buffer.floatChannelData?[0], buffer.frameLength > 0 {
                var energy: Float = 0
                for index in 0..<Int(buffer.frameLength) { energy += samples[index] * samples[index] }
                if sqrt(energy / Float(buffer.frameLength)) > 0.015 {
                    Task { @MainActor in receive(.activity) }
                }
            }
        }; tapped = true
        task = recognizer.recognitionTask(with:req) { result,error in
            Task { @MainActor in
                if let result { receive(.words(result.bestTranscription.formattedString,final:result.isFinal)) }
                else if error != nil { receive(.failed(.captureUnavailable)) }
            }
        }
        for name in [AVAudioSession.interruptionNotification, AVAudioSession.routeChangeNotification,
                     AVAudioSession.mediaServicesWereResetNotification] {
            observers.append(NotificationCenter.default.addObserver(forName:name,object:nil,queue:.main) { [weak self] notification in
                if name == AVAudioSession.interruptionNotification,
                   (notification.userInfo?[AVAudioSessionInterruptionTypeKey] as? UInt) != AVAudioSession.InterruptionType.began.rawValue { return }
                if name == AVAudioSession.routeChangeNotification {
                    guard let raw = notification.userInfo?[AVAudioSessionRouteChangeReasonKey] as? UInt,
                          let reason = AVAudioSession.RouteChangeReason(rawValue:raw),
                          [.newDeviceAvailable,.oldDeviceUnavailable,.noSuitableRouteForCategory,.routeConfigurationChange].contains(reason) else { return }
                }
                Task { @MainActor in
                    guard let self, self.token == current else { return }
                    receive(.failed(.interrupted))
                }
            })
        }
        engine.prepare(); try engine.start()
    }
    func cancel() {
        token = UUID()
        observers.forEach { NotificationCenter.default.removeObserver($0) }; observers = []
        engine.stop()
        if tapped { engine.inputNode.removeTap(onBus:0); tapped = false }
        request?.endAudio(); task?.cancel(); task = nil; request = nil; recognizer = nil
        if sessionActive {
            try? AVAudioSession.sharedInstance().setActive(false,options:.notifyOthersOnDeactivation)
            sessionActive = false
        }
    }
}

