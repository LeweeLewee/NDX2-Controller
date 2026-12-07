import SwiftUI

/// A small pool gathering around a musical pebble. Indeterminate motion only:
/// it never pretends to know model progress or catalogue verification stages.
struct SearchWater: View {
    var palette: FieldPalette
    var animated = true
    var phase: Double? = nil
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.scenePhase) private var scenePhase
    @State private var started = Date()

    var body: some View {
        TimelineView(.animation(minimumInterval:1.0/24.0,
                                paused:!animated || reduceMotion || scenePhase != .active || phase != nil)) { timeline in
            let time = phase ?? (animated && !reduceMotion && scenePhase == .active
                ? timeline.date.timeIntervalSince(started) : 0)
            ZStack {
                Ellipse()
                    .fill(palette.light.color.opacity(0.12))
                    .frame(width:340,height:132).blur(radius:35)
                Canvas { context, size in
                    for band in 0..<5 {
                        let path = Self.contour(time:time,band:band,size:size)
                        var glow = context
                        glow.addFilter(.blur(radius:5))
                        glow.stroke(path,with:.color(palette.light.color.opacity(0.15)),
                                    lineWidth:5)
                        context.stroke(path,with:.linearGradient(
                            Gradient(colors:[palette.light.color.opacity(0.04),
                                             palette.light.color.opacity(0.52),
                                             Design.accent.opacity(0.3),
                                             palette.light.color.opacity(0.04)]),
                            startPoint:CGPoint(x:size.width*0.15,y:0),
                            endPoint:CGPoint(x:size.width*0.85,y:size.height)),
                                       style:StrokeStyle(lineWidth:1.5,lineCap:.round))
                        // A short glint travels with the same current as the contour.
                        let head = (time/11 + Double(band)*0.17).truncatingRemainder(dividingBy:1)
                        context.stroke(path.trimmedPath(from:head,to:min(1,head+0.09)),
                                       with:.color(palette.light.color.opacity(0.6)),
                                       style:StrokeStyle(lineWidth:2.5,lineCap:.round))
                    }
                }
                MusicalPebble()
                    .fill(LinearGradient(colors:[palette.mid.color,palette.dark.color],
                                         startPoint:.topLeading,endPoint:.bottomTrailing))
                    .overlay {
                        MusicalPebble().stroke(palette.light.color.opacity(0.3),lineWidth:1)
                    }
                    .overlay {
                        Image(systemName:"music.note")
                            .font(.system(size:35,weight:.light))
                            .foregroundStyle(Design.ink.opacity(0.88))
                            .shadow(color:.black.opacity(0.6),radius:1,x:0,y:1)
                    }
                    .frame(width:84,height:72)
                    .shadow(color:palette.dark.color.opacity(0.8),radius:18,x:0,y:9)
            }
        }
        .allowsHitTesting(false).accessibilityHidden(true)
    }

    static func contour(time:Double,band:Int,size:CGSize) -> Path {
        var path = Path()
        let radius = 0.20 + Double(band)*0.058
        for step in 0...144 {
            let angle = Double(step)/144 * .pi*2
            let swell = 1 + 0.055*sin(angle*3-time*0.8)
                + 0.035*cos(angle*5+time*0.45+Double(band)*0.4)
            let x = size.width/2 + cos(angle)*size.width*radius*swell
            let y = size.height/2 + sin(angle)*size.height*radius*0.91*swell
                + sin(angle*2+time*0.6)*4
            let point = CGPoint(x:x,y:y)
            if step == 0 { path.move(to:point) } else { path.addLine(to:point) }
        }
        path.closeSubpath()
        return path
    }
}

private struct MusicalPebble: Shape {
    func path(in rect:CGRect) -> Path {
        Path { p in
            p.move(to:CGPoint(x:rect.width*0.45,y:0))
            p.addCurve(to:CGPoint(x:rect.width,y:rect.height*0.45),
                       control1:CGPoint(x:rect.width*0.76,y:-rect.height*0.02),
                       control2:CGPoint(x:rect.width*0.99,y:rect.height*0.15))
            p.addCurve(to:CGPoint(x:rect.width*0.52,y:rect.height),
                       control1:CGPoint(x:rect.width*1.02,y:rect.height*0.8),
                       control2:CGPoint(x:rect.width*0.83,y:rect.height*0.96))
            p.addCurve(to:CGPoint(x:0,y:rect.height*0.52),
                       control1:CGPoint(x:rect.width*0.2,y:rect.height*1.04),
                       control2:CGPoint(x:-rect.width*0.03,y:rect.height*0.85))
            p.addCurve(to:CGPoint(x:rect.width*0.45,y:0),
                       control1:CGPoint(x:rect.width*0.02,y:rect.height*0.2),
                       control2:CGPoint(x:rect.width*0.17,y:rect.height*0.02))
            p.closeSubpath()
        }
    }
}
