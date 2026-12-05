import SwiftUI

// Natural mineral detail is bundled once; only translucent reflected light moves.
// No camera drift, expanding rings, sensors or network work.
struct PresenceWater: View {
    let palette: FieldPalette
    var animated = true
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var epoch = Date()

    var body: some View {
        GeometryReader { geometry in
            ZStack {
                Image("PresenceRiverbed")
                    .resizable().interpolation(.high).scaledToFill()
                    .frame(width:geometry.size.width,height:geometry.size.height)
                    .clipped().saturation(0)
                    .colorMultiply(palette.light.color)
                palette.mid.color.opacity(0.12).blendMode(.softLight)
                TimelineView(.animation(minimumInterval:1.0/12,paused:!animated || reduceMotion)) { timeline in
                    let time = animated && !reduceMotion ? max(0,timeline.date.timeIntervalSince(epoch)) : 3.0
                    Canvas { context, size in
                        context.scaleBy(x:size.width/1048,y:size.height/480)
                        reflections(context,time:time)
                    }.blur(radius:18)
                }
                LinearGradient(colors:[palette.dark.color.opacity(0.12),.clear,palette.dark.color.opacity(0.18)],
                               startPoint:.topLeading,endPoint:.bottomTrailing)
            }.clipped()
        }.allowsHitTesting(false).accessibilityHidden(true)
    }

    private func reflections(_ context: GraphicsContext, time: Double) {
        let bounds = CGRect(x:0,y:0,width:1048,height:480)
        // Open, asymmetric folds of light. Independent phases avoid a repeated
        // pulse; wide translucent edges dissolve into the water.
        for i in 0..<4 {
            let seed = Double(i)*2.37
            let drift = sin(time*0.16+seed)*18
            let origin = -140+Double(i)*155+drift
            var light = context
            light.translateBy(x:0,y:origin)
            light.rotate(by:.degrees(14))
            var ribbon = Path()
            ribbon.move(to:CGPoint(x:-160,y:8))
            ribbon.addCurve(to:CGPoint(x:420,y:20+sin(time*0.13+seed)*28),
                            control1:CGPoint(x:80,y:-48+cos(time*0.11+seed)*20),
                            control2:CGPoint(x:260,y:90))
            ribbon.addCurve(to:CGPoint(x:1200,y:-36),
                            control1:CGPoint(x:680,y:-65),control2:CGPoint(x:880,y:72+drift))
            ribbon.addLine(to:CGPoint(x:1200,y:40))
            ribbon.addCurve(to:CGPoint(x:420,y:58+sin(time*0.13+seed)*28),
                            control1:CGPoint(x:870,y:122+drift),control2:CGPoint(x:710,y:-18))
            ribbon.addCurve(to:CGPoint(x:-160,y:76),
                            control1:CGPoint(x:250,y:132),control2:CGPoint(x:90,y:4))
            ribbon.closeSubpath()
            light.fill(ribbon,with:.linearGradient(Gradient(stops:[
                .init(color:.clear,location:0),
                .init(color:palette.light.color.opacity(0.10+0.025*sin(time*0.19+seed)),location:0.5),
                .init(color:.clear,location:1)]),startPoint:CGPoint(x:0,y:-55),endPoint:CGPoint(x:0,y:150)))
        }
        for i in 0..<3 {
            let seed = Double(i)*2.13
            let center = CGPoint(x:150+Double(i)*360+sin(time*0.09+seed)*85,
                                 y:170+cos(time*0.12+seed)*100)
            context.fill(Path(bounds),with:.radialGradient(Gradient(colors:[
                palette.light.color.opacity(0.075+0.025*sin(time*0.17+seed)),.clear]),
                center:center,startRadius:0,endRadius:240))
        }
    }
}
