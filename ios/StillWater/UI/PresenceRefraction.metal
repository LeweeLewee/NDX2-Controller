#include <metal_stdlib>
using namespace metal;

// One coherent shallow-water field below one fixed light direction. This is an
// image-based approximation, not a ray-traced reconstruction of riverbed depth.
[[ stitchable ]] half4 presenceRefraction(float2 position, half4 color,
                                         float4 bounds, float time,
                                         texture2d<half> lightMask) {
    constexpr sampler linearSampler(coord::normalized, address::clamp_to_edge, filter::linear);
    const float2 imageSize = float2(1852.0,849.0);
    const float2 maskSize = float2(1024.0,469.0);
    // Match the source image's centred scaledToFill crop at every view aspect.
    const float scale = max(bounds.z/imageSize.x,bounds.w/imageSize.y);
    const float2 uv = ((position-bounds.xy-bounds.zw*0.5)/scale+imageSize*0.5)/imageSize;
    const float2 p = uv*maskSize;
    const float phase = p.x/120.0+p.y/90.0;
    const float t = time*(2.0*M_PI_F/24.0);
    const float initial = 3.0*sin(phase)+0.9*sin(2.0*phase+0.8);
    const float moving = 3.0*sin(phase-t)+0.9*sin(2.0*(phase-t)+0.8);
    const float2 offset = float2(0.32,-0.9474)*(moving-initial);
    const half originalLight = lightMask.sample(linearSampler,uv).r;
    const half refractedLight = lightMask.sample(linearSampler,uv+offset/maskSize).r;
    // Subtract the extracted light at its old location before putting it back at
    // its refracted location. Stone texture, note, shadows and camera never move.
    const float noteDistance = length((uv-float2(0.532,0.785))/float2(0.022,0.055));
    const half noteGuard = half(smoothstep(1.0,1.6,noteDistance));
    const half delta = (refractedLight-originalLight)*0.25h*noteGuard;
    return half4(clamp(color.rgb+delta*color.a,half3(0),half3(color.a)),color.a);
}
