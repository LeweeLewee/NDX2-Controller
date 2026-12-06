"""Build a local algorithm preview; this is not a native iOS capture.

The approved source PNG is read-only. Pillow supplies the prototype's Gaussian
filter; native uses Core Image, so native GPU/color-space review remains required.
"""
import argparse
import base64
import io
import math
from pathlib import Path
from PIL import Image, ImageFilter, ImageChops

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'ios/StillWater/Resources/Assets.xcassets/PresenceRiverbed.imageset/PresenceRiverbed.png'

def generate(output, gif=False):
    output.mkdir(parents=True, exist_ok=True)
    im = Image.open(SOURCE).convert('RGB').resize((1024,469),Image.Resampling.LANCZOS)
    gray = im.convert('L',matrix=(.2126,.7152,.0722,0))
    fine = gray.filter(ImageFilter.GaussianBlur(2))
    broad = gray.filter(ImageFilter.GaussianBlur(11))
    mask = ImageChops.subtract(fine,broad).point(lambda v:max(0,min(255,(v-3)*4)))
    guard=Image.new('L',mask.size)
    values=[]
    for y in range(469):
        for x in range(1024):
            distance=math.hypot((x/1024-.532)/.022,(y/469-.785)/.055)
            f=max(0,min(1,(distance-1)/.6));values.append(round(255*f*f*(3-2*f)))
    guard.putdata(values);mask=ImageChops.multiply(mask,guard)
    mask.save(output/'derived-light-mask.png')
    def url(image):
        b=io.BytesIO(); image.save(b,format='PNG')
        return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    html = TEMPLATE.replace('__SOURCE__',url(im)).replace('__MASK__',url(mask))
    (output/'index.html').write_text(html,encoding='utf-8')
    if gif:
        # Fixed global palette prevents quantisation/dither shimmer being mistaken for water.
        size=(800,366); w,h=size
        palette=[]
        for v in range(256):
            palette.extend(round(min(255,(v+15.3))*c/255) for c in (207,211,196))
        base=gray.resize(size,Image.Resampling.LANCZOS)
        m=mask.resize(size,Image.Resampling.LANCZOS)
        stationary=ImageChops.subtract(base,m.point(lambda v:round(v/4)))
        frames=[]
        for frame in range(288):
            t=frame/12; mesh=[]
            def coord(x,y):
                phase=(x/w*1024)/120+(y/h*469)/90
                a=3*math.sin(phase)+.9*math.sin(2*phase+.8)
                b=3*math.sin(phase-t*math.tau/24)+.9*math.sin(2*(phase-t*math.tau/24)+.8)
                return x+.32*(b-a)*w/1024,y-.9474*(b-a)*h/469
            for y in range(0,h,16):
                for x in range(0,w,16):
                    r=min(x+16,w); b=min(y+16,h)
                    mesh.append(((x,y,r,b),sum((coord(px,py) for px,py in [(x,y),(x,b),(r,b),(r,y)]),())))
            moved=m.transform(size,Image.Transform.MESH,mesh,Image.Resampling.BILINEAR)
            result=ImageChops.add(stationary,moved.point(lambda v:round(v/4)))
            result=Image.composite(result,base,guard.resize(size,Image.Resampling.BILINEAR))
            result=result.convert('P'); result.putpalette(palette);frames.append(result)
        frames[0].save(output/'coherent-water-prototype.gif',save_all=True,append_images=frames[1:],
                       duration=[83,83,84]*96,loop=0,optimize=False,disposal=1)
    print(output.resolve())

TEMPLATE = r'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Quiet water — coherent refraction prototype</title>
<style>body{margin:0;background:#141a19;color:#e8e7da;font:16px system-ui; padding:24px}main{max-width:1100px;margin:auto}h1{font:28px Georgia;margin:0 0 12px}p{line-height:1.5;color:#adb8b0}canvas{width:100%;aspect-ratio:1852/849;display:block;border-radius:16px}nav{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin:18px 0}button,select{font:inherit;color:inherit;background:#29352e;border:1px solid #718073;border-radius:24px;padding:9px 18px}label{display:flex;align-items:center;gap:8px}small{color:#adb8b0}input{accent-color:#b5c5a5}</style>
<main><h1>Light carried by gently moving water</h1><p>Same riverbed, fixed sun. The existing bright caustic lines subtly deform; the stones and engraved note stay still.</p>
<canvas id="water" width="1852" height="849"></canvas><nav><button id="toggle">Pause movement</button><button id="compare">Hold for original lighting</button><label>Palette <select id="palette"><option>sage</option><option>sand</option><option>slate</option></select></label><label>Phase <input id="phase" type="range" min="0" max="24" step=".01" value="0"></label></nav><small>Algorithm prototype, not a native iPhone capture. Source raster unchanged. Browser Gaussian filtering / colour conversion may differ from Core Image / Metal; native review is still required. No changes to tap-to-wake or screen timeout.</small></main>
<script>
const canvas=document.querySelector('canvas'),gl=canvas.getContext('webgl',{alpha:false});
const vs=`attribute vec2 a;varying vec2 uv;void main(){uv=vec2((a.x+1.)/2.,(1.-a.y)/2.);gl_Position=vec4(a,0.,1.);}`;
const fs=`precision highp float;varying vec2 uv;uniform sampler2D src;uniform sampler2D mask;uniform float time;uniform vec3 light;uniform vec3 mid;uniform vec3 dark;
void main(){vec3 c=texture2D(src,uv).rgb;vec2 p=uv*vec2(1024.,469.);float phase=p.x/120.+p.y/90.;float t=time*6.28318530718/24.;float initial=3.*sin(phase)+.9*sin(2.*phase+.8);float moving=3.*sin(phase-t)+.9*sin(2.*(phase-t)+.8);vec2 offset=vec2(.32,-.9474)*(moving-initial);float guard=smoothstep(1.,1.6,length((uv-vec2(.532,.785))/vec2(.022,.055)));float delta=(texture2D(mask,uv+offset/vec2(1024.,469.)).r-texture2D(mask,uv).r)*.25*guard;c=clamp(c+delta,0.,1.);float y=dot(c,vec3(.2126,.7152,.0722));c=clamp(vec3(y+.06),0.,1.)*light;vec3 blend=mix(c-(1.-2.*mid)*c*(1.-c),c+(2.*mid-1.)*(sqrt(c)-c),step(vec3(.5),mid));c=mix(c,blend,.12);float g=(uv.x+uv.y)/2.;float a=g<.5?.12*(1.-g*2.):.18*(g*2.-1.);c=mix(c,dark,a);gl_FragColor=vec4(c,1.);}`;
function shader(type,s){let sh=gl.createShader(type);gl.shaderSource(sh,s);gl.compileShader(sh);if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh));return sh}
const program=gl.createProgram();gl.attachShader(program,shader(gl.VERTEX_SHADER,vs));gl.attachShader(program,shader(gl.FRAGMENT_SHADER,fs));gl.linkProgram(program);gl.useProgram(program);const buffer=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buffer);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]),gl.STATIC_DRAW);const a=gl.getAttribLocation(program,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
async function texture(url,index,name){const im=new Image();im.src=url;await im.decode();const tx=gl.createTexture();gl.activeTexture(gl.TEXTURE0+index);gl.bindTexture(gl.TEXTURE_2D,tx);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);gl.uniform1i(gl.getUniformLocation(program,name),index)}
const palettes={sage:['cfd3c4','5a6360','141a19'],sand:['e2cfaf','7a6858','231a16'],slate:['c8d2d8','4e5b66','161c21']};function color(hex){return [0,2,4].map(i=>parseInt(hex.slice(i,i+2),16)/255)}
let playing=true,held=false,t=0,previous=performance.now(),lastDraw=0;const phase=document.querySelector('#phase'),toggle=document.querySelector('#toggle'),compare=document.querySelector('#compare');toggle.onclick=()=>{playing=!playing;toggle.textContent=playing?'Pause movement':'Resume movement'};phase.oninput=()=>{playing=false;t=+phase.value;toggle.textContent='Resume movement'};compare.onpointerdown=()=>held=true;window.onpointerup=()=>held=false;
Promise.all([texture('__SOURCE__',0,'src'),texture('__MASK__',1,'mask')]).then(()=>{function frame(now){if(playing&&!held)t=(t+(now-previous)/1000)%24;previous=now;if(now-lastDraw>=1000/12){lastDraw=now;phase.value=t;gl.uniform1f(gl.getUniformLocation(program,'time'),held?0:t);palettes[document.querySelector('#palette').value].forEach((v,i)=>gl.uniform3fv(gl.getUniformLocation(program,['light','mid','dark'][i]),color(v)));gl.drawArrays(gl.TRIANGLES,0,6)}requestAnimationFrame(frame)}requestAnimationFrame(frame)});
</script></html>'''

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'local/presence-refraction-review');p.add_argument('--gif',action='store_true');a=p.parse_args();generate(a.output,a.gif)
