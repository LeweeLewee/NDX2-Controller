import XCTest
@testable import StillWater

@MainActor private final class SyntheticSpeechDriver: SpeechCaptureDriver {
    var needsAuthorization = false
    var heldAuthorization = false
    var authorizationFailure: SpeechCaptureFailure?
    var startFailure: SpeechCaptureFailure?
    var authorizationCalls = 0, starts = 0, cancels = 0
    var permission: CheckedContinuation<SpeechCaptureFailure?, Never>?
    var receivers: [@MainActor (SpeechCaptureEvent) -> Void] = []
    func authorize() async -> SpeechCaptureFailure? {
        authorizationCalls += 1
        if heldAuthorization { return await withCheckedContinuation { permission = $0 } }
        return authorizationFailure
    }
    func finishPermission(_ failure: SpeechCaptureFailure? = nil) {
        needsAuthorization = false
        let saved = permission; permission = nil; saved?.resume(returning:failure)
    }
    func start(receive: @escaping @MainActor (SpeechCaptureEvent) -> Void) throws {
        if let startFailure { throw startFailure }
        starts += 1; receivers.append(receive)
    }
    func cancel() { cancels += 1 }
}

@MainActor final class SpeechCaptureTests: XCTestCase {
    private func settle() async { for _ in 0..<20 { await Task.yield() } }
    private func rig(enabled: Bool = true) -> (ControllerModel, SpeechCapture, SyntheticSpeechDriver, FixtureTransport) {
        let transport = FixtureTransport(), driver = SyntheticSpeechDriver()
        let model = ControllerModel(transport:transport,restore:false)
        model.snapshotMode = true; model.active = true; model.fixture = false
        model.context.screen = .ask; model.rest = .still
        let capture = SpeechCapture(driver:driver,enabled:{enabled}); capture.model = model
        model.voiceStart = { [weak capture] in capture?.start() }
        model.voiceCancel = { [weak capture] in capture?.cancel() }
        return (model,capture,driver,transport)
    }
    func testFirstPermissionSetupSurvivesSystemSheetButNeverAutoRecords() async {
        let (m,c,d,t) = rig(); d.needsAuthorization = true; d.heldAuthorization = true
        m.startVoice(); await settle()
        XCTAssertTrue(c.requestingPermission); XCTAssertEqual(m.voiceState,"authorizing")
        m.deactivate(preserveVoiceAuthorization:true)
        XCTAssertEqual(m.voiceState,"authorizing"); XCTAssertTrue(c.requestingPermission)
        m.active = true; d.finishPermission(); await settle()
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertEqual(d.starts,0)
        XCTAssertTrue(m.voiceMessage.contains("Tap")); XCTAssertFalse(c.requestingPermission)
        d.heldAuthorization = false
        m.startVoice(); await settle(); XCTAssertEqual(d.starts,1)
        XCTAssertEqual(m.voiceState,"recording"); XCTAssertTrue(m.voiceMessage.isEmpty)
        XCTAssertTrue(t.mutations.isEmpty); m.deactivate()
    }
    func testBackgroundDuringPermissionsDiscardsLateCompletion() async {
        let (m,c,d,_) = rig(); d.needsAuthorization = true; d.heldAuthorization = true
        m.startVoice(); await settle(); m.deactivate()
        d.finishPermission(); await settle()
        XCTAssertFalse(c.requestingPermission); XCTAssertEqual(d.starts,0)
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertTrue(m.voiceMessage.isEmpty)
        XCTAssertTrue(m.transcript.isEmpty)
    }
    func testDeniedPermissionsHaveActionableTypingFallback() async {
        for failure in [SpeechCaptureFailure.microphonePermission,.speechPermission] {
            let (m,c,d,t) = rig(); d.authorizationFailure = failure
            m.startVoice(); await settle()
            XCTAssertEqual(m.voiceState,"unavailable"); XCTAssertEqual(d.starts,0)
            XCTAssertTrue(m.voiceMessage.contains("iPhone Settings"))
            m.setTyping(true); XCTAssertEqual(m.voiceState,"idle"); XCTAssertTrue(m.voiceMessage.isEmpty)
            XCTAssertTrue(t.mutations.isEmpty); m.deactivate(); _ = c
        }
    }
    func testPartialFinalAutomaticallySearchesOnceWithoutPlaying() async {
        let (m,c,d,t) = rig(); m.startVoice(); await settle()
        d.receivers[0](.words("Jeff",final:false)); XCTAssertEqual(m.transcript,"Jeff")
        d.receivers[0](.words("Jeff Buckley",final:true))
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(m.context.query,"Jeff Buckley")
        let historyCount = m.history.count
        d.receivers[0](.words("late duplicate",final:true)); m.finishVoiceSearch(); await settle()
        XCTAssertEqual(m.history.count,historyCount); XCTAssertEqual(m.context.query,"Jeff Buckley")
        XCTAssertTrue(t.mutations.isEmpty); m.deactivate(); _ = c
    }
    func testNowMicStartsCaptureWithOneActionAndManualFinishSearches() async {
        let (m,c,d,t) = rig(); m.context.screen = .now
        m.openVoiceSearch(); await settle()
        XCTAssertEqual(d.starts,1); XCTAssertEqual(m.voiceState,"recording")
        d.receivers[0](.words("quiet piano",final:false))
        m.finishVoiceSearch(); await settle()
        XCTAssertEqual(m.context.screen,.find); XCTAssertEqual(m.context.query,"quiet piano")
        XCTAssertTrue(t.mutations.isEmpty); m.deactivate(); _ = c
    }
    func testEmptyCompletionNeverSearchesAndCanRetry() async {
        let (m,c,d,t) = rig(); m.startVoice(); await settle()
        d.receivers[0](.words("   ",final:true)); await settle()
        XCTAssertEqual(m.context.screen,.ask); XCTAssertEqual(m.voiceState,"idle")
        XCTAssertTrue(m.voiceMessage.contains("Nothing heard")); XCTAssertTrue(t.mutations.isEmpty)
        m.startVoice(); await settle(); XCTAssertEqual(d.starts,2)
        m.deactivate(); _ = c
    }
    func testKeyboardKeepsWordsAndCancelsAutomaticSubmission() async {
        let (m,c,d,t) = rig(); m.startVoice(); await settle()
        let receive = d.receivers[0]; receive(.words("like Bonobo",final:false))
        m.setTyping(true); receive(.words("late final",final:true)); m.finishVoiceSearch(); await settle()
        XCTAssertEqual(m.context.query,"like Bonobo"); XCTAssertEqual(m.context.screen,.ask)
        XCTAssertTrue(m.context.typing); XCTAssertEqual(m.voiceState,"idle")
        XCTAssertTrue(t.mutations.isEmpty); m.deactivate(); _ = c
    }
    func testCancelledCallbacksCannotOverwriteRestartedTranscript() async {
        let (m,c,d,_) = rig(); m.startVoice(); await settle()
        let old = d.receivers[0]
        old(.words("discard",final:false)); m.startVoice(); await settle()
        XCTAssertEqual(d.starts,2); XCTAssertTrue(m.transcript.isEmpty)
        old(.words("late old words",final:true)); old(.failed(.captureUnavailable))
        XCTAssertEqual(m.voiceState,"recording"); XCTAssertTrue(m.transcript.isEmpty)
        d.receivers[1](.words("new artist",final:false)); XCTAssertEqual(m.transcript,"new artist")
        m.deactivate(); _ = c
    }
    func testTypingNavigationAndBackgroundCancelRealCapture() async {
        for path in 0..<3 {
            let (m,c,d,_) = rig(); m.startVoice(); await settle()
            let receive = d.receivers[0]; receive(.words("discard",final:false))
            let cancels = d.cancels
            if path == 0 { m.setTyping(true) }
            else if path == 1 { m.navigate(.now) }
            else { m.deactivate() }
            receive(.words("late",final:true))
            XCTAssertGreaterThan(d.cancels,cancels); XCTAssertEqual(m.voiceState,"idle")
            XCTAssertTrue(m.transcript.isEmpty); m.deactivate(); _ = c
        }
    }
    func testInterruptionStopsAndDoesNotRestartOrSubmit() async {
        let (m,c,d,t) = rig(); m.startVoice(); await settle()
        let receive = d.receivers[0]
        receive(.words("discard",final:false)); receive(.failed(.interrupted))
        receive(.words("late",final:true)); await settle()
        XCTAssertEqual(m.voiceState,"unavailable"); XCTAssertTrue(m.transcript.isEmpty)
        XCTAssertTrue(m.voiceMessage.contains("interrupted")); XCTAssertEqual(d.starts,1)
        XCTAssertEqual(m.context.screen,.ask); XCTAssertTrue(t.mutations.isEmpty)
        m.deactivate(); _ = c
    }
    func testOnDeviceUnavailableNeverFallsBackToServerRecognition() async {
        let (m,c,d,_) = rig(); d.startFailure = .onDeviceUnavailable
        m.startVoice(); await settle()
        XCTAssertEqual(m.voiceState,"unavailable"); XCTAssertTrue(m.voiceMessage.contains("On-device"))
        XCTAssertEqual(d.authorizationCalls,1); XCTAssertEqual(d.starts,0)
        m.deactivate(); _ = c
    }
    func testTranscriptBoundAndLateResultAfterStop() async {
        let (m,c,d,_) = rig(); m.startVoice(); await settle()
        let receive = d.receivers[0]
        receive(.words(String(repeating:"é🎵",count:300),final:false))
        XCTAssertLessThanOrEqual(m.transcript.utf8.count,1000)
        let text = m.transcript; m.stopVoice(); receive(.words("late",final:true))
        XCTAssertEqual(m.transcript,text); XCTAssertEqual(m.voiceState,"stopped")
        m.deactivate(); _ = c
    }
    func testDisabledCaptureNeverRequestsPermissions() async {
        let (m,c,d,_) = rig(enabled:false); m.startVoice(); await settle()
        XCTAssertEqual(d.authorizationCalls,0); XCTAssertEqual(d.starts,0)
        XCTAssertEqual(m.voiceState,"unavailable"); m.deactivate(); _ = c
    }
    func testInactivityExceptionNeverPreservesAnActiveRecording() async {
        let (m,c,d,_) = rig(); m.startVoice(); await settle()
        m.deactivate(preserveVoiceAuthorization:true)
        d.receivers[0](.words("late",final:false))
        XCTAssertEqual(m.voiceState,"idle"); XCTAssertTrue(m.transcript.isEmpty)
        _ = c
    }
    func testRecognitionDiagnosticsDistinguishDictationAssetsAndServiceFailure() {
        let cases: [(String,Int,String,String)] = [
            ("kLSRErrorDomain",102,"speech files","L102"),
            ("kLSRErrorDomain",201,"Enable Dictation","L201"),
            ("kAFAssistantErrorDomain",1100,"still busy","A1100"),
            ("kAFAssistantErrorDomain",1101,"service disconnected","A1101"),
            ("kAFAssistantErrorDomain",1107,"service disconnected","A1107"),
            ("kAFAssistantErrorDomain",1110,"No speech","A1110"),
            ("kAFAssistantErrorDomain",1700,"Allow Speech Recognition","A1700")
        ]
        for (domain,code,guidance,label) in cases {
            let failure = SpeechCaptureFailure.recognition(SpeechErrorReference(NSError(domain:domain,code:code)))
            XCTAssertTrue(failure.message.contains(guidance)); XCTAssertTrue(failure.message.contains(label))
        }
        // The same number in an unrelated domain must not give a false diagnosis.
        let unknown = SpeechErrorReference(NSError(domain:"other",code:201))
        XCTAssertEqual(unknown.label,"Speech S201"); XCTAssertFalse(unknown.guidance.contains("Dictation"))
    }
    func testRecognitionDiagnosticsNeverExposeRawErrorContents() {
        let secret = "private spoken query and system details"
        let error = NSError(domain:secret,code:123,userInfo:[
            NSLocalizedDescriptionKey:secret,NSUnderlyingErrorKey:NSError(domain:secret,code:201)
        ])
        let failure = SpeechCaptureFailure.recognition(SpeechErrorReference(error))
        XCTAssertTrue(failure.message.contains("Speech S123")); XCTAssertFalse(failure.message.contains(secret))
    }
    func testAudioStartupFailureReportsStageAndDoesNotRetryOrPlay() async {
        for stage in [AudioCaptureStage.setup,.activation,.input,.engine] {
            let (m,c,d,t) = rig(); d.startFailure = .audioStartup(stage,code:-123)
            m.startVoice(); await settle()
            XCTAssertEqual(m.voiceState,"unavailable")
            XCTAssertTrue(m.voiceMessage.contains("\(stage.rawValue) -123"))
            XCTAssertEqual(d.authorizationCalls,1); XCTAssertEqual(d.starts,0)
            XCTAssertTrue(t.mutations.isEmpty)
            m.setTyping(true); XCTAssertTrue(m.voiceMessage.isEmpty); m.deactivate(); _ = c
        }
    }
    func testRecognitionFailureAfterStartIsActionableWithoutAutomaticRetry() async {
        let (m,c,d,t) = rig(); m.startVoice(); await settle()
        d.receivers[0](.failed(.recognition(SpeechErrorReference(NSError(domain:"kLSRErrorDomain",code:201)))))
        XCTAssertEqual(m.voiceState,"unavailable"); XCTAssertTrue(m.voiceMessage.contains("Enable Dictation"))
        XCTAssertEqual(d.starts,1); XCTAssertTrue(t.mutations.isEmpty)
        m.setTyping(true); XCTAssertTrue(m.voiceMessage.isEmpty); m.deactivate(); _ = c
    }
}
