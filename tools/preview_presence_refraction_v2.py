"""Stronger caustic-motion REVIEW ONLY. Does not update the native shader.

Uses a morphological opening to recover broader existing light crests while
retaining high-frequency mineral detail in the stationary image. The mask is an
image-based approximation, not a recovered light transport/depth solution.
"""
import argparse, json, math, subprocess
from pathlib import Path
from PIL import Image, ImageFilter, ImageChops, ImageDraw, ImageFont, ImageStat

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'ios/StillWater/Resources/Assets.xcassets/PresenceRiverbed.imageset/PresenceRiverbed.png'
WIDTH,HEIGHT=1024,469
PERIOD=18
FPS=12
AMPLITUDE=6.0
HARMONIC=1.8


def guarded_light(gray):
    # Removing only a blurred lighting estimate leaves the original fine mineral
    # grain in the stationary residual, even where broad crests are reconstructed.
    fine=gray.filter(ImageFilter.GaussianBlur(2.5))
    under=fine.filter(ImageFilter.MinFilter(25)).filter(ImageFilter.MaxFilter(25))
    light=ImageChops.subtract(fine,under).filter(ImageFilter.GaussianBlur(1.2))
    guard=Image.new('L',gray.size)
    values=[]
    for y in range(HEIGHT):
        for x in range(WIDTH):
            d=math.hypot((x/WIDTH-.532)/.022,(y/HEIGHT-.785)/.055)
            f=max(0,min(1,(d-1)/.6));values.append(round(255*f*f*(3-2*f)))
    guard.putdata(values)
    return ImageChops.multiply(light,guard),guard


def shifted(light,t):
    mesh=[]
    def point(x,y):
        phase=x/120+y/90
        origin=AMPLITUDE*math.sin(phase)+HARMONIC*math.sin(2*phase+.8)
        a=phase-t*math.tau/PERIOD
        current=AMPLITUDE*math.sin(a)+HARMONIC*math.sin(2*a+.8)
        return x+.32*(current-origin),y-.9474*(current-origin)
    for y in range(0,HEIGHT,16):
        for x in range(0,WIDTH,16):
            r=min(x+16,WIDTH);b=min(y+16,HEIGHT)
            mesh.append(((x,y,r,b),sum((point(px,py) for px,py in [(x,y),(x,b),(r,b),(r,y)]),())))
    return light.transform(light.size,Image.Transform.MESH,mesh,Image.Resampling.BILINEAR)


def render(gray,light,guard,t):
    # No extra contrast gain or synthetic light is added. Recover the residual
    # stone, then put the same existing light energy back in its refracted place.
    residual=ImageChops.subtract(gray,light)
    moved=ImageChops.add(residual,shifted(light,t))
    return Image.composite(moved,gray,guard)


def tint(gray):
    # Same approximate sage treatment as v1 video, keeping comparison meaningful.
    return Image.merge('RGB',tuple(gray.point(lambda v,c=c:round(min(255,v+15.3)*c/255)) for c in (207,211,196)))


def font(size):
    p=Path('C:/Windows/Fonts/segoeui.ttf')
    return ImageFont.truetype(str(p),size) if p.exists() else ImageFont.load_default()


def framed(image,t,width=1024,label='Revised: existing caustics moving'):
    height=round(width*HEIGHT/WIDTH)
    frame=Image.new('RGB',(width,height+64),'#141a19');d=ImageDraw.Draw(frame)
    d.text((12,5),label,font=font(18 if width>=720 else 14),fill='#e9eade')
    frame.paste(image.resize((width,height),Image.Resampling.LANCZOS),(0,32))
    y=height+48
    d.line((12,y,width-100,y),fill='#4e5c51',width=2)
    d.line((12,y,12+(width-112)*t/PERIOD,y),fill='#cad6bf',width=3)
    d.text((width-88,height+36),f'{t:04.1f} / 18s',font=font(14),fill='#e9eade')
    return frame


def generate(output,ffmpeg=None):
    output.mkdir(parents=True,exist_ok=True)
    gray=Image.open(SOURCE).convert('RGB').resize((WIDTH,HEIGHT),Image.Resampling.LANCZOS).convert('L',matrix=(.2126,.7152,.0722,0))
    light,guard=guarded_light(gray)
    light.save(output/'derived-light-mask.png')
    residual=ImageChops.subtract(gray,light)
    residual.save(output/'stationary-residual.png')
    selected=[0,3,6,9,12,15]
    phases={t:tint(render(gray,light,guard,t)) for t in selected}
    sheet=Image.new('RGB',(WIDTH*2,(HEIGHT+32)*3),'#141a19');draw=ImageDraw.Draw(sheet)
    for i,t in enumerate(selected):
        x=(i%2)*WIDTH;y=(i//2)*(HEIGHT+32)
        draw.text((x+12,y+6),f'{t} seconds',fill='#f1ebdf',font=font(16));sheet.paste(phases[t],(x,y+32))
        phases[t].save(output/f'phase-{t:02d}.png')
    sheet.save(output/'revised-phase-sheet.jpg',quality=96)
    baseline=phases[0]
    evidence={}
    for t in [3,6,9,12,15,18]:
        frame=tint(render(gray,light,guard,t))
        delta=ImageChops.difference(baseline,frame)
        evidence[str(t)]={'mean_rgb':ImageStat.Stat(delta).mean,'max_rgb':[v[1] for v in ImageStat.Stat(delta).extrema],
          'note_centre_max':[v[1] for v in ImageStat.Stat(delta.crop((535,356,553,382))).extrema]}
    (output/'source-frame-evidence.json').write_text(json.dumps(evidence,indent=2),encoding='utf-8')
    print('PHASES_READY',output.resolve(),flush=True)
    if not ffmpeg:return
    # Encode from full-resolution RGB source frames, not from quantised GIF frames.
    video_size=(WIDTH,HEIGHT+65) # even video height
    cmd=[str(ffmpeg),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{video_size[0]}x{video_size[1]}','-r',str(FPS),'-i','-',
         '-an','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p','-movflags','+faststart',str(output/'coherent-water-revised.mp4')]
    process=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    gif_frames=[]
    pal=Image.new('P',(1,1));palette=[]
    for v in range(255):
        value=v*255/254;palette.extend(round(min(255,value+15.3)*c/255) for c in (207,211,196))
    palette.extend([20,26,25]);pal.putpalette(palette)
    compare=subprocess.Popen([str(ffmpeg),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x430','-r',str(FPS),'-i','-',
       '-an','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p','-movflags','+faststart',str(output/'original-versus-revised.mp4')],stdin=subprocess.PIPE)
    for n in range(PERIOD*FPS):
        t=n/FPS;art=tint(render(gray,light,guard,t))
        frame=framed(art,t)
        padded=Image.new('RGB',video_size,'#141a19');padded.paste(frame,(0,0));process.stdin.write(padded.tobytes())
        side=Image.new('RGB',(1600,430),'#141a19')
        side.paste(framed(baseline,t,800,'Original lighting: still'),(0,0));side.paste(framed(art,t,800,'Revised: existing caustics moving'),(800,0))
        compare.stdin.write(side.tobytes())
        if n%2==0: # six frames/s, full 18-second loop; MP4 remains 12fps.
            gif_frames.append(framed(art,t,720).quantize(palette=pal,dither=Image.Dither.NONE))
    process.stdin.close();compare.stdin.close()
    if process.wait()!=0 or compare.wait()!=0:raise RuntimeError('Video encoder failed')
    gif_frames[0].save(output/'coherent-water-revised.gif',save_all=True,append_images=gif_frames[1:],
      duration=[170,170,160]*36,loop=0,optimize=True,disposal=1)
    print('ENCODES_READY',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'local/presence-refraction-review-v2');p.add_argument('--ffmpeg',type=Path)
    args=p.parse_args();generate(args.output,args.ffmpeg)
