import SwiftUI

// Deterministic, bounded water study: sixteen submerged stones, four soft lights,
// one moon path and three rings. No sensors, images, blur or network work per frame.
struct PresenceWater: View {
    let palette: FieldPalette
    var animated = true
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var epoch = Date()
    var body: some View {
        TimelineView(.animation(minimumInterval:1.0/12,paused:!animated || reduceMotion)) { timeline in
            let time = animated && !reduceMotion ? max(0,timeline.date.timeIntervalSince(epoch)) : 3.0
            Canvas { context, size in
                context.scaleBy(x:size.width/800,y:size.height/480)
                draw(context,time:time)
            }
        }.allowsHitTesting(false).accessibilityHidden(true)
    }
    private func draw(_ ctx: GraphicsContext, time t: Double) {
        var c = ctx
        let bounds = CGRect(x:0,y:0,width:800,height:480)
        c.fill(Path(bounds),with:.linearGradient(Gradient(stops:[
            .init(color:palette.mid.scale(0.34).color,location:0),
            .init(color:palette.dark.scale(0.55).color,location:0.6),
            .init(color:RGB(0x040606).color,location:1)]),startPoint:.zero,endPoint:CGPoint(x:0,y:480)))
        let stones: [(Double,Double,Double,Double,Double)] = [
            (96,404,54,30,-0.3),(214,446,40,22,0.4),(318,418,62,34,0.1),
            (452,452,36,20,-0.5),(568,404,70,38,0.25),(692,442,46,26,-0.15),
            (760,388,32,18,0.6),(30,458,44,24,0.2),(400,476,52,26,-0.2),
            (644,482,40,20,0.35),(170,330,28,15,0.3),(520,318,24,13,-0.4),
            (720,336,30,16,0.1),(300,352,20,11,0.5),(610,362,26,14,-0.25),(60,342,22,12,-0.1)]
        let tones: [(RGB,RGB)] = [(RGB(0xCFC5B2),RGB(0x8D8477)),(RGB(0xB9B3A4),RGB(0x767065)),(RGB(0xD8D0BF),RGB(0x9A9082))]
        for (i,stone) in stones.enumerated() {
            let (x,y,rx,ry,rotation) = stone, phase = Double(i)*1.7
            let depth = min(1,max(0,(y-300)/180)), tone = tones[i%3]
            var stoneContext = c
            stoneContext.translateBy(x:x+sin(t*0.35+phase)*1.6,y:y+cos(t*0.27+phase)*0.8)
            stoneContext.rotate(by:.radians(rotation))
            stoneContext.opacity = 0.22+0.2*depth
            stoneContext.fill(Path(ellipseIn:CGRect(x:-rx*0.94,y:-ry*0.25,width:rx*2.04,height:ry*1.5)),with:.color(.black))
            stoneContext.opacity = 0.3+0.22*depth
            stoneContext.fill(Path(ellipseIn:CGRect(x:-rx,y:-ry,width:rx*2,height:ry*2)),with:.radialGradient(Gradient(stops:[
                .init(color:tone.0.mix(palette.mid,0.55).color,location:0),
                .init(color:tone.1.mix(palette.mid,0.6).color,location:0.55),
                .init(color:tone.1.mix(palette.dark,0.85).color,location:1)]),center:CGPoint(x:-rx*0.35,y:-ry*0.45),startRadius:2,endRadius:rx))
            var rim = Path()
            rim.addArc(center:CGPoint(x:-rx*0.1,y:-ry*0.15),radius:rx*0.72,startAngle:.degrees(189),endAngle:.degrees(333),clockwise:false,
                       transform:CGAffineTransform(scaleX:1,y:ry*0.55/(rx*0.72)))
            stoneContext.opacity = 0.10+0.08*depth
            stoneContext.stroke(rim,with:.color(tone.0.mix(palette.light,0.4).color),lineWidth:1)
        }
        c.fill(Path(bounds),with:.color(palette.dark.color.opacity(0.32)))
        for i in 0..<4 {
            let phase = Double(i)*1.9
            let center = CGPoint(x:120+Double(i)*190+sin(t*0.025+phase)*60,y:210+cos(t*0.04+phase)*100)
            let radius = 210+Double(i%2)*70
            c.fill(Path(bounds),with:.radialGradient(Gradient(colors:[palette.light.color.opacity(0.13+0.04*sin(t*0.5+phase)),.clear]),center:center,startRadius:0,endRadius:radius))
        }
        var light = c
        light.translateBy(x:400+sin(t*0.07)*200,y:201.6+cos(t*0.05)*30)
        light.scaleBy(x:2.8,y:1)
        light.fill(Path(ellipseIn:CGRect(x:-95,y:-95,width:190,height:190)),with:.radialGradient(Gradient(stops:[
            .init(color:palette.light.color.opacity(0.2),location:0),
            .init(color:palette.light.color.opacity(0.06),location:0.5),
            .init(color:.clear,location:1)]),center:.zero,startRadius:0,endRadius:95))
        let cycle = floor(t/7), age = t.truncatingRemainder(dividingBy:7)/5.2
        if age < 1 {
            let x = 260+sin(cycle*2.3)*130, y = 240+cos(cycle*1.7)*45
            for k in 0..<3 {
                let radius = age*260-Double(k)*22
                if radius > 0 {
                    c.stroke(Path(ellipseIn:CGRect(x:x-radius,y:y-radius*0.42,width:radius*2,height:radius*0.84)),
                             with:.color(palette.light.color.opacity(0.45*pow(1-age,2))),lineWidth:1.2)
                }
            }
        }
        c.fill(Path(CGRect(x:0,y:472,width:800,height:1)),with:.color(Design.ink.opacity(0.06)))
    }
}
