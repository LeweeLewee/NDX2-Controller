import SwiftUI
import UIKit
import CoreImage

// The approved riverbed is stationary. Only the light already in that image moves.
struct PresenceWater: View {
    let palette: FieldPalette
    var animated = true
    // Deterministic phases for native review; never set by production UI.
    var reviewTime: TimeInterval?
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var epoch = Date()

    var body: some View {
        GeometryReader { geometry in
            ZStack {
                if animated && !reduceMotion && reviewTime == nil {
                    TimelineView(.periodic(from:epoch,by:1.0/12)) { timeline in
                        riverbed(size:geometry.size,time:max(0,timeline.date.timeIntervalSince(epoch)))
                    }
                } else {
                    riverbed(size:geometry.size,time:reduceMotion ? 0 : reviewTime ?? 0)
                }
                palette.mid.color.opacity(0.12).blendMode(.softLight)
                LinearGradient(colors:[palette.dark.color.opacity(0.12),.clear,palette.dark.color.opacity(0.18)],
                               startPoint:.topLeading,endPoint:.bottomTrailing)
            }.clipped()
        }.allowsHitTesting(false).accessibilityHidden(true)
    }

    private func riverbed(size: CGSize, time: TimeInterval) -> some View {
        let source = Image("PresenceRiverbed")
            .resizable().interpolation(.high).scaledToFill()
            .frame(width:size.width,height:size.height).clipped()
        return Group {
            if let mask = PresenceLightMask.image {
                source.colorEffect(ShaderLibrary.presenceRefraction(
                    .boundingRect, .float(time.truncatingRemainder(dividingBy:24)),
                    .image(Image(uiImage:mask))))
            } else {
                // Preserve the approved still if light-mask construction fails.
                source
            }
        }
        // Retain the approved selected-palette treatment after light reconstruction.
        .saturation(0).brightness(0.06).colorMultiply(palette.light.color)
    }
}

// Built once from the approved asset, not once per frame or on each appearance.
// A band-pass retains broad bright caustic crests and rejects fine mineral grain.
// The source asset is neither repainted nor spatially displaced.
enum PresenceLightMask {
    static let width = 1024
    static let height = 469
    static let image: UIImage? = make()

    private static func make() -> UIImage? {
        guard let source = UIImage(named:"PresenceRiverbed") else { return nil }
        let size = CGSize(width:CGFloat(width),height:CGFloat(height))
        let format = UIGraphicsImageRendererFormat(); format.scale = 1; format.opaque = true
        let resized = UIGraphicsImageRenderer(size:size,format:format).image { _ in
            source.draw(in:CGRect(origin:.zero,size:size))
        }
        guard let cgImage = resized.cgImage else { return nil }
        let extent = CGRect(origin:.zero,size:size)
        let input = CIImage(cgImage:cgImage).clampedToExtent()
        let context = CIContext(options:[.cacheIntermediates:false])
        let colorSpace = CGColorSpaceCreateDeviceRGB()
        func blurred(_ radius: Double) -> [UInt8] {
            var bytes = [UInt8](repeating:0,count:width*height*4)
            let filtered = input.applyingFilter("CIGaussianBlur",parameters:[kCIInputRadiusKey:radius]).cropped(to:extent)
            bytes.withUnsafeMutableBytes { buffer in
                context.render(filtered,toBitmap:buffer.baseAddress!,rowBytes:width*4,
                               bounds:extent,format:.RGBA8,colorSpace:colorSpace)
            }
            return bytes
        }
        let fine = blurred(2), broad = blurred(11)
        var pixels = [UInt8](repeating:0,count:width*height*4)
        for index in stride(from:0,to:pixels.count,by:4) {
            func luma(_ p: [UInt8]) -> Double {
                0.2126*Double(p[index])+0.7152*Double(p[index+1])+0.0722*Double(p[index+2])
            }
            // The note is geometry, not a caustic. Exclude its bevel with a soft
            // asset-space guard so it cannot leak into the displaced light mask.
            let pixel = index/4
            let dx = (Double(pixel%width)/Double(width)-0.532)/0.022
            let dy = (Double(pixel/width)/Double(height)-0.785)/0.055
            let feather = max(0,min(1,(hypot(dx,dy)-1)/0.6))
            let guardWeight = feather*feather*(3-2*feather)
            let light = UInt8(max(0,min(255,(luma(fine)-luma(broad)-3)*4))*guardWeight)
            pixels[index] = light; pixels[index+1] = light; pixels[index+2] = light
            pixels[index+3] = 255
        }
        guard let provider = CGDataProvider(data:Data(pixels) as CFData),
              let mask = CGImage(width:width,height:height,bitsPerComponent:8,bitsPerPixel:32,
                bytesPerRow:width*4,space:colorSpace,
                bitmapInfo:CGBitmapInfo(rawValue:CGImageAlphaInfo.premultipliedLast.rawValue),
                provider:provider,decode:nil,shouldInterpolate:true,intent:.defaultIntent) else { return nil }
        return UIImage(cgImage:mask,scale:1,orientation:.up)
    }
}
