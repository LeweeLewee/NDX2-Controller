"""Distance-visible travelling-water concepts. PREVIEW ONLY; native unchanged.

Transport the approved image's existing light crests through one broad travelling
wave field. Local concentration is derived from that field's spatial derivative,
not another glow/light source. Source mineral texture and engraved note stay fixed.
"""
import argparse,json,math,subprocess
from pathlib import Path
from PIL import Image,ImageFilter,ImageChops,ImageDraw,ImageStat,ImageOps
from preview_presence_refraction_v2 import ROOT,SOURCE,WIDTH,HEIGHT,tint,font,guarded_light

FPS=12
CONCEPTS={
 'river-current':dict(label='A  Gentle river current',period=12,amplitude=34,wavelength=620,harmonic=.18,direction=(.5,.8660254),focus_min=.55,focus_max=1.65),
 'broad-waves':dict(label='B  Broad gentle waves',period=10,amplitude=25,wavelength=420,harmonic=.05,direction=(.12,.9927739),focus_min=.60,focus_max=1.55)
}


def extraction(gray):
    fine=gray.filter(ImageFilter.GaussianBlur(3.5))
    under=fine.filter(ImageFilter.MinFilter(55)).filter(ImageFilter.MaxFilter(55))
    light=ImageChops.subtract(fine,under).filter(ImageFilter.GaussianBlur(2.5))
    _,guard=guarded_light(gray)
    light=ImageChops.multiply(light,guard)
    # Reflect only outside the visible canvas, to avoid blank light strips when
    # the existing pattern travels across the image edge. Never transform stones.
    pad=100;extended=Image.new('L',(WIDTH+2*pad,HEIGHT+2*pad))
    extended.paste(light,(pad,pad))
    extended.paste(ImageOps.mirror(light.crop((0,0,pad,HEIGHT))),(0,pad))
    extended.paste(ImageOps.mirror(light.crop((WIDTH-pad,0,WIDTH,HEIGHT))),(WIDTH+pad,pad))
    extended.paste(ImageOps.flip(extended.crop((0,pad,WIDTH+2*pad,pad*2))),(0,0))
    extended.paste(ImageOps.flip(extended.crop((0,HEIGHT,WIDTH+2*pad,HEIGHT+pad))),(0,HEIGHT+pad))
    return light,guard,extended,pad


def wave(x,y,t,c):
    t=t%c['period']
    dx,dy=c['direction'];cross=-dy*x+dx*y
    k=math.tau/c['wavelength']
    phase=(dx*x+dy*y)*k+.32*math.sin(cross/240)
    now=phase-t*math.tau/c['period']
    h=c['harmonic'];a=c['amplitude']
    offset=a*(math.sin(now)+h*math.sin(2*now)-math.sin(phase)-h*math.sin(2*phase))
    # The derivative of inverse light transport produces the same field's
    # concentrating/spreading action. Finite artistic bounds avoid harsh flashes.
    jacobian=1+a*k*(math.cos(now)+2*h*math.cos(2*now)-math.cos(phase)-2*h*math.cos(2*phase))
    focus=max(c['focus_min'],min(c['focus_max'],jacobian))
    return offset,focus


def render(gray,light,guard,extended,pad,t,c):
    mesh=[];dx,dy=c['direction']
    def point(x,y):
        o,_=wave(x,y,t,c);return x+pad+dx*o,y+pad+dy*o
    for y in range(0,HEIGHT,16):
        for x in range(0,WIDTH,16):
            r=min(x+16,WIDTH);b=min(y+16,HEIGHT)
            mesh.append(((x,y,r,b),sum((point(px,py) for px,py in [(x,y),(x,b),(r,b),(r,y)]),())))
    moved=extended.transform((WIDTH,HEIGHT),Image.Transform.MESH,mesh,Image.Resampling.BILINEAR)
    small=Image.new('L',(128,59));values=[]
    for y in range(59):
        for x in range(128):
            _,f=wave((x+.5)*WIDTH/128,(y+.5)*HEIGHT/59,t,c);values.append(round(f*127.5))
    small.putdata(values)
    focus=small.resize((WIDTH,HEIGHT),Image.Resampling.BICUBIC)
    concentrated=ImageChops.multiply(moved,focus).point(lambda v:min(255,v*2))
    result=ImageChops.add(ImageChops.subtract(gray,light),concentrated)
    return tint(Image.composite(result,gray,guard))


def frame(art,t,c,width=1024):
    height=round(width*HEIGHT/WIDTH);out=Image.new('RGB',(width,height+64),'#141a19');d=ImageDraw.Draw(out)
    d.text((12,5),c['label'],font=font(18 if width>=720 else 12),fill='#e9eade')
    out.paste(art.resize((width,height),Image.Resampling.LANCZOS),(0,32));y=height+48
    d.line((12,y,width-100,y),fill='#4e5c51',width=2)
    d.line((12,y,12+(width-112)*(t%c['period'])/c['period'],y),fill='#cad6bf',width=3)
    d.text((width-88,height+36),f'{t:04.1f} / {c["period"]}s',font=font(14),fill='#e9eade')
    return out


def encoder(exe,path,size,fps=FPS):
    return subprocess.Popen([str(exe),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r',str(fps),'-i','-',
      '-an','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p','-movflags','+faststart',str(path)],stdin=subprocess.PIPE)


def generate(output,exe=None):
    output.mkdir(parents=True,exist_ok=True)
    gray=Image.open(SOURCE).convert('RGB').resize((WIDTH,HEIGHT),Image.Resampling.LANCZOS).convert('L',matrix=(.2126,.7152,.0722,0))
    light,guard,extended,pad=extraction(gray)
    light.save(output/'existing-light-mask.png');ImageChops.subtract(gray,light).save(output/'stationary-stone-residual.png')
    evidence={};all_phases={};sheet=Image.new('RGB',(WIDTH*2,(HEIGHT+32)*3),'#141a19');d=ImageDraw.Draw(sheet)
    for col,(name,c) in enumerate(CONCEPTS.items()):
        phases={t:render(gray,light,guard,extended,pad,t,c) for t in [0,1,2,3,6]};all_phases[name]=phases
        for t,im in phases.items():im.save(output/f'{name}-{t:02d}s.png')
        for row,t in enumerate([0,2,3]):
            x=col*WIDTH;y=row*(HEIGHT+32);sheet.paste(phases[t],(x,y+32));d.text((x+12,y+6),f'{c["label"]} — {t}s',font=font(16),fill='#e9eade')
        evidence[name]={}
        for t in [1,2,3,6]:
            delta=ImageChops.difference(phases[0],phases[t]);thumb0=phases[0].resize((160,73),Image.Resampling.LANCZOS);thumb=phases[t].resize((160,73),Image.Resampling.LANCZOS)
            td=ImageChops.difference(thumb0,thumb)
            evidence[name][str(t)]={'source_mean':ImageStat.Stat(delta).mean,'note_centre_max':[v[1] for v in ImageStat.Stat(delta.crop((535,356,553,382))).extrema],
                'thumbnail160_mean':ImageStat.Stat(td).mean,'thumbnail160_max':[v[1] for v in ImageStat.Stat(td).extrema]}
    sheet.save(output/'travelling-water-concepts.jpg',quality=96)
    mini=Image.new('RGB',(340,3*105),'#141a19');d=ImageDraw.Draw(mini)
    for col,name in enumerate(CONCEPTS):
        for row,t in enumerate([0,2,3]):
            x=col*170;y=row*105;mini.paste(all_phases[name][t].resize((160,73),Image.Resampling.LANCZOS),(x,y+26));d.text((x+3,y+5),f'{"A" if col==0 else "B"} / {t}s',font=font(12),fill='#e9eade')
    mini.save(output/'thumbnail-perceptibility-proxy.png')
    (output/'source-evidence.json').write_text(json.dumps(evidence,indent=2),encoding='utf-8')
    print('CONCEPTS_READY',output.resolve(),flush=True)
    if not exe:return
    pal=Image.new('P',(1,1));palette=[]
    for v in range(255):palette.extend(round(min(255,v*255/254+15.3)*c/255) for c in (207,211,196))
    palette.extend([20,26,25]);pal.putpalette(palette)
    for name,c in CONCEPTS.items():
        proc=encoder(exe,output/f'{name}.mp4',(WIDTH,HEIGHT+65));frames=[];thumbnails=[]
        for n in range(c['period']*FPS):
            t=n/FPS;art=render(gray,light,guard,extended,pad,t,c)
            full=frame(art,t,c);padded=Image.new('RGB',(WIDTH,HEIGHT+65),'#141a19');padded.paste(full,(0,0));proc.stdin.write(padded.tobytes())
            if n%2==0:
                frames.append(frame(art,t,c,720).quantize(palette=pal,dither=Image.Dither.NONE))
                thumbnails.append(art.resize((160,73),Image.Resampling.LANCZOS).quantize(palette=pal,dither=Image.Dither.NONE))
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('Encoder failure')
        durations=([170,170,160]*((len(frames)+2)//3))[:len(frames)]
        frames[0].save(output/f'{name}.gif',save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=1)
        thumbnails[0].save(output/f'{name}-160px-proxy.gif',save_all=True,append_images=thumbnails[1:],duration=durations,loop=0,optimize=True,disposal=1)
        print('ENCODE_READY',name,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'local/presence-refraction-review-v3');p.add_argument('--ffmpeg',type=Path)
    a=p.parse_args();generate(a.output,a.ffmpeg)
