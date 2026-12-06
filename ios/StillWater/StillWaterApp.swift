import SwiftUI

enum RuntimeMode {
    #if STILL_WATER_LIVE_BETA
    static let demoOnly = false
    #else
    static let demoOnly = true
    #endif
    // Only the authorized live build can capture; fixtures never request permissions.
    static var speechEnabled: Bool { !demoOnly && !fixture }
    static let fixture = demoOnly || ProcessInfo.processInfo.arguments.contains("--fixture") || ProcessInfo.processInfo.environment["STILL_WATER_FIXTURE"] == "1"
}

@MainActor final class AppDelegate: NSObject, UIApplicationDelegate {
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey:Any]? = nil) -> Bool {
        if !RuntimeMode.fixture { BatteryReports.register() }
        return true
    }
    func application(_ application: UIApplication, supportedInterfaceOrientationsFor window: UIWindow?) -> UIInterfaceOrientationMask { .landscapeRight }
}

@main @MainActor struct StillWaterApp: App {
    @UIApplicationDelegateAdaptor(AppDelegate.self) var delegate
    @Environment(\.scenePhase) private var phase
    @StateObject private var model: ControllerModel
    private let speech = SpeechCapture()
    init() {
        let transport: BridgeTransport
        if RuntimeMode.fixture { transport = FixtureTransport(seedCollection:true) }
        else if let record = try? SecureEnrollment.load(), record.state == "paired" { transport = BridgeClient(record) }
        else { transport = UnconfiguredTransport() }
        let controller = ControllerModel(transport:transport)
        if RuntimeMode.fixture && ProcessInfo.processInfo.arguments.contains("--rest-test") {
            controller.preferences = DisplayPreferences(); controller.preferences.setTimeout(30)
        }
        if transport is UnconfiguredTransport { controller.context.screen = .pairing }
        _model = StateObject(wrappedValue:controller)
    }
    var body: some Scene {
        WindowGroup {
            KioskHost(model:model).persistentSystemOverlays(.hidden).statusBarHidden()
                .onAppear {
                    UIDevice.current.isBatteryMonitoringEnabled = true
                    model.applyBrightness = { DisplayBrightness.apply($0) }
                    speech.model = model
                    model.voiceStart = { speech.start() }; model.voiceCancel = { speech.cancel() }
                    model.applyIdlePolicy = { if UIApplication.shared.isIdleTimerDisabled != $0 { UIApplication.shared.isIdleTimerDisabled = $0 } }
                    model.reportBattery = {
                        let id = model.fixture ? "silent-display" : (try? SecureEnrollment.load())?.device ?? "silent-display"
                        if let request = BatteryReports.request(clientID:id) { _ = await model.perform(request) }
                    }
                    let args = ProcessInfo.processInfo.arguments
                    if args.contains("--fixture"), let index = args.firstIndex(of:"--review-state"), args.indices.contains(index+1) {
                        model.snapshotMode = true; model.active = true
                        Task { await ReviewStates.apply(args[index+1],to:model) }
                    } else if phase == .active { model.activate() }
                }
                .onChange(of:phase) { _,value in
                    if value == .active { model.activate() }
                    else {
                        model.deactivate(preserveVoiceAuthorization:value == .inactive && speech.requestingPermission)
                        if value == .background && !model.fixture && !RuntimeMode.fixture { BatteryReports.schedule() }
                    }
                }
        }
    }
}

struct KioskHost: View {
    @ObservedObject var model: ControllerModel
    var body: some View {
        GeometryReader { proxy in
            let scale = Design.fit(proxy.size)
            StillWaterView(model:model, drawsBackground:false)
                .scaleEffect(scale)
                .frame(width:Design.width * scale,height:Design.height * scale)
                .clipped().position(x:proxy.size.width/2,y:proxy.size.height/2)
        }
        .ignoresSafeArea(.keyboard)
        .background { ControllerField(model:model).ignoresSafeArea().allowsHitTesting(false) }
    }
}

// Only the colour field extends underneath the notch and home indicator.
// The GeometryReader above retains UIKit's safe area in the locked orientation.
struct ControllerField: View {
    @ObservedObject var model: ControllerModel
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var palette = FieldPalette.fallback("sage")
    private var utility: Bool { [.settings,.display,.connection,.device,.wifi,.pairing].contains(model.context.screen) }
    private var intensity: Double { model.context.screen == .ask ? 0.28 : model.context.screen == .queue ? 0.6 : model.context.screen == .detail ? 0.5 : [.find,.library].contains(model.context.screen) ? 0.35 : [.settings,.display,.connection,.device,.wifi,.pairing].contains(model.context.screen) ? 0.6 : 1 }
    private var paletteKey: String { (model.fieldPreview?.reference ?? "fallback") + ":" + model.preferences.palette }
    var body: some View {
        Group {
            if model.rest == .asleep { Color.black }
            else if model.rest == .presence {
                PresenceWater(palette:model.presencePlaying ? .fallback(model.preferences.palette) : .fallback("sage"),animated:model.active && !model.snapshotMode)
            } else { MusicField(palette:utility ? .fallback(model.preferences.palette) : palette,intensity:intensity) }
        }
            .onAppear { updatePalette() }
            .onChange(of:paletteKey) { _,_ in updatePalette() }
    }
    private func updatePalette() {
        let next = model.fieldPreview.map { FieldPalette.extract($0,fallback:model.preferences.palette) } ?? .fallback(model.preferences.palette)
        withAnimation(reduceMotion ? nil : .easeInOut(duration:0.6)) { palette = next }
    }
}

// Restore the user's system brightness whenever Still Water leaves the foreground.
@MainActor enum DisplayBrightness {
    private static var previous: CGFloat?
    static func apply(_ value: Double?) {
        if let value {
            if previous == nil { previous = UIScreen.main.brightness }
            let next = CGFloat(value)
            if abs(UIScreen.main.brightness-next) > 0.001 { UIScreen.main.brightness = next }
        } else if let saved = previous {
            UIScreen.main.brightness = saved; previous = nil
        }
    }
}
