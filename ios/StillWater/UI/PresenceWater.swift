import SwiftUI
import UIKit

// Approved shoreline water is bundled and decoded only while this screen is
// active. The original engraved-note still remains the accessibility/failure fallback.
struct PresenceWater: View {
    let palette: FieldPalette
    var animated = true
    var reviewTime: TimeInterval?
    var reviewFrame: UIImage?
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.scenePhase) private var scenePhase
    @StateObject private var video = PresenceVideoController()

    var body: some View {
        GeometryReader { geometry in
            ZStack {
                if let reviewFrame, !reduceMotion {
                    Image(uiImage:reviewFrame).resizable().interpolation(.high).scaledToFill()
                        .frame(width:geometry.size.width,height:geometry.size.height).clipped()
                } else {
                    Image("PresenceRiverbed").resizable().interpolation(.high).scaledToFill()
                        .frame(width:geometry.size.width,height:geometry.size.height).clipped()
                        .saturation(0).brightness(0.06).colorMultiply(palette.light.color)
                }
                if let player = video.player {
                    PresenceVideoSurfaceView(player:player)
                        .frame(width:geometry.size.width,height:geometry.size.height).clipped()
                }
                palette.mid.color.opacity(0.12).blendMode(.softLight)
                LinearGradient(colors:[palette.dark.color.opacity(0.12),.clear,palette.dark.color.opacity(0.18)],
                               startPoint:.topLeading,endPoint:.bottomTrailing)
            }.clipped()
        }
        .allowsHitTesting(false).accessibilityHidden(true)
        .onAppear { updatePlayback() }
        .onChange(of:animated) { _,_ in updatePlayback() }
        .onChange(of:reduceMotion) { _,_ in updatePlayback() }
        .onChange(of:scenePhase) { _,_ in updatePlayback() }
        .onChange(of:palette) { _,_ in updatePlayback() }
        .onChange(of:reviewTime) { _,_ in updatePlayback() }
        .onDisappear { video.stop() }
    }

    private func updatePlayback() {
        video.configure(enabled:PresenceVideoPolicy.shouldPlay(animated:animated,reduceMotion:reduceMotion,
                         active:scenePhase == .active,reviewTime:reviewTime),palette:palette)
    }
}
