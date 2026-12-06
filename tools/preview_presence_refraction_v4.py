"""Illumination-only shimmer review. No source or mask spatial transport.

The approved photo is read-only. Conservative fixed bright-ridge support gates a
single coherent scalar illumination field; no stone geometry/shading is resampled.
Photographic mineral highlights cannot be perfectly classified automatically.
"""
import argparse,json,math,subprocess
from pathlib import Path
from PIL import Image,ImageFilter,ImageChops,ImageDraw,ImageStat
from preview_presence_refraction_v2 import ROOT,SOURCE,WIDTH,HEIGHT,tint,font,guarded_light

PERIOD=8
FPS=12


def select_ridges(gray):
    fine=gray.filter(ImageFilter.GaussianBlur(2.5));ridge=Image.new('L',gray.size)
    for i in range(8):
        a=i*math.pi/8;dx=round(10*math.cos(a));dy=round(10*math.sin(a));tx=round(-14*math.sin(a));ty=round(14*math.cos(a))
        prominent=ImageChops.darker(ImageChops.subtract(fine,ImageChops.offset(fine,dx,dy)),ImageChops.subtract(fine,ImageChops.offset(fine,-dx,-dy)))
        along=Image.blend(ImageChops.offset(fine,tx,ty),ImageChops.offset(fine,-tx,-ty),.5)
        continuation=ImageChops.subtract(fine,along).point(lambda v:round(255*max(0,min(1,(14-v)/10))))
        ridge=ImageChops.lighter(ridge,ImageChops.multiply(prominent,continuation))
    ridge=ridge.point(lambda v:round(max(0,min(255,(v-4)*12)))).filter(ImageFilter.GaussianBlur(.8))
    _,guard=guarded_light(gray);ridge=ImageChops.multiply(ridge,guard)
    # Reject compact mineral speckles. Retain continuous elongated bright crests.
    w,h=ridge.size;values=ridge.tobytes();seen=bytearray(w*h);keep=bytearray(w*h)
    for start,value in enumerate(values):
        if value<24 or seen[start]:continue
        seen[start]=1;todo=[start];component=[];sx=sy=sxx=syy=sxy=0;left=w;right=0;top=h;bottom=0
        for n in todo:
            component.append(n);x=n%w;y=n//w;sx+=x;sy+=y;sxx+=x*x;syy+=y*y;sxy+=x*y;left=min(left,x);right=max(right,x);top=min(top,y);bottom=max(bottom,y)
            for nx,ny in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                if nx<0 or ny<0 or nx>=w or ny>=h:continue
                k=ny*w+nx
                if not seen[k] and values[k]>=24:seen[k]=1;todo.append(k)
        count=len(component);xx=sxx/count-(sx/count)**2;yy=syy/count-(sy/count)**2;xy=sxy/count-(sx/count)*(sy/count)
        root=math.sqrt((xx-yy)**2+4*xy*xy);ratio=(xx+yy+root)/max(.01,xx+yy-root)
        if count>=60 and max(right-left,bottom-top)>=30 and (ratio>=4 or count>=500):
            for k in component:keep[k]=255
    selected=Image.frombytes('L',ridge.size,bytes(keep)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8))
    ridge=ImageChops.multiply(ridge,selected)
    # Conservative asset-specific exclusions: ambiguous pale veins within the
    # left stone and foreground stone core are not accepted as water caustics.
    protected=Image.new('L',ridge.size);weights=[]
    for y in range(h):
        for x in range(w):
            weight=1.0
            for cx,cy,rx,ry in [(.19,.56,.19,.29),(.51,1.05,.30,.18)]:
                d=math.hypot((x/w-cx)/rx,(y/h-cy)/ry);f=max(0,min(1,(d-.88)/.22));weight*=f*f*(3-2*f)
            if x<4 or y<4 or x>=w-4 or y>=h-4:weight=0
            weights.append(round(255*weight))
    protected.putdata(weights);ridge=ImageChops.multiply(ridge,protected)
    # Raise the response within existing feathered ridge support; no spatial
    # dilation, coordinate movement or illumination outside this fixed support.
    return ridge.point(lambda v:round(255*(v/255)**.65))


def render(gray,mask,t):
    t=t%PERIOD;positive=Image.new('L',(128,59));negative=Image.new('L',(128,59));up=[];down=[]
    for y in range(59):
        for x in range(128):
            px=(x+.5)*WIDTH/128;py=(y+.5)*HEIGHT/59;phase=px/120+py/100+.22*math.sin(px/270);now=phase-t*math.tau/PERIOD
            focus=.5*(math.sin(now)-math.sin(phase))+.1*(math.sin(2*now+.8)-math.sin(2*phase+.8))
            up.append(round(255*max(0,min(1,focus))));down.append(round(255*max(0,min(1,-focus))))
    positive.putdata(up);negative.putdata(down)
    bright=ImageChops.multiply(mask,positive.resize(gray.size,Image.Resampling.BICUBIC)).point(lambda v:round(v*90/255))
    # Dim less than we brighten, avoiding artificial black troughs through stones.
    dim=ImageChops.multiply(mask,negative.resize(gray.size,Image.Resampling.BICUBIC)).point(lambda v:round(v*22/255))
    return tint(ImageChops.add(ImageChops.subtract(gray,dim),bright))


def framed(art,t,width=1024):
    height=round(width*HEIGHT/WIDTH);f=Image.new('RGB',(width,height+64),'#141a19');d=ImageDraw.Draw(f)
    d.text((12,5),'Fixed riverbed · shimmering light only',font=font(18),fill='#e9eade');f.paste(art.resize((width,height),Image.Resampling.LANCZOS),(0,32))
    y=height+48;d.line((12,y,width-100,y),fill='#4e5c51',width=2);d.line((12,y,12+(width-112)*t/PERIOD,y),fill='#cad6bf',width=3)
    d.text((width-88,height+36),f'{t:04.1f} / 8s',font=font(14),fill='#e9eade');return f


def generate(output,exe=None):
    output.mkdir(parents=True,exist_ok=True)
    gray=Image.open(SOURCE).convert('RGB').resize((WIDTH,HEIGHT),Image.Resampling.LANCZOS).convert('L',matrix=(.2126,.7152,.0722,0));mask=select_ridges(gray);mask.save(output/'shimmer-fixed-ridge-mask.png')
    frames={t:render(gray,mask,t) for t in [0,1,2,3,4,6]};baseline=frames[0];zero=mask.point(lambda v:255 if v==0 else 0).convert('RGB');e={}
    for t,f in frames.items():
        f.save(output/f'shimmer-{t:02d}s.png');diff=ImageChops.difference(baseline,f)
        thumb=ImageChops.difference(baseline.resize((160,73),Image.Resampling.LANCZOS),f.resize((160,73),Image.Resampling.LANCZOS))
        e[str(t)]={'mean':ImageStat.Stat(diff).mean,'outside_mask_max':[v[1] for v in ImageStat.Stat(ImageChops.multiply(diff,zero)).extrema],
           'note_centre_max':[v[1] for v in ImageStat.Stat(diff.crop((535,356,553,382))).extrema],
           'top_caustic_mean':ImageStat.Stat(diff.crop((40,10,420,140))).mean,'top_caustic_max':[v[1] for v in ImageStat.Stat(diff.crop((40,10,420,140))).extrema],
           'thumbnail160_mean':ImageStat.Stat(thumb).mean,'thumbnail160_max':[v[1] for v in ImageStat.Stat(thumb).extrema]}
    crop=(50,140,590,430);sheet=Image.new('RGB',(1620,325),'#141a19');d=ImageDraw.Draw(sheet)
    for i,t in enumerate([0,1,2]):sheet.paste(frames[t].crop(crop),(i*540,35));d.text((i*540+12,8),f'{t}s — fixed rock / note coordinates',font=font(16),fill='#e9eade')
    sheet.save(output/'shimmer-rock-crops-0-1-2s.jpg',quality=97)
    diff=ImageChops.difference(baseline,frames[2]);diff.point(lambda v:min(255,v*3)).save(output/'shimmer-light-difference-2s-x3.png')
    proof=Image.new('RGB',(WIDTH*2,HEIGHT+35),'#141a19');d=ImageDraw.Draw(proof);proof.paste(frames[2],(0,35));proof.paste(diff.point(lambda v:min(255,v*3)),(WIDTH,35));d.text((12,8),'2s — fixed riverbed, illumination only',font=font(16),fill='#e9eade');d.text((WIDTH+12,8),'Light difference ×3; black = unchanged',font=font(16),fill='#e9eade');proof.save(output/'shimmer-proof.jpg',quality=96)
    (output/'shimmer-source-evidence.json').write_text(json.dumps(e,indent=2),encoding='utf-8');print('SHIMMER_PROOF_READY',flush=True)
    if not exe:return
    proc=subprocess.Popen([str(exe),'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{WIDTH}x{HEIGHT+65}','-r',str(FPS),'-i','-',
       '-an','-c:v','libx264','-preset','slow','-crf','10','-pix_fmt','yuv420p','-movflags','+faststart',str(output/'illumination-only-shimmer.mp4')],stdin=subprocess.PIPE)
    pal=Image.new('P',(1,1));palette=[]
    for v in range(255):palette.extend(round(min(255,v*255/254+15.3)*c/255) for c in (207,211,196))
    palette.extend([20,26,25]);pal.putpalette(palette);gif=[];small=[];mean_luma=[]
    for n in range(PERIOD*FPS):
        t=n/FPS;art=render(gray,mask,t);full=framed(art,t);padded=Image.new('RGB',(WIDTH,HEIGHT+65),'#141a19');padded.paste(full,(0,0));proc.stdin.write(padded.tobytes());mean_luma.append(ImageStat.Stat(art.convert('L')).mean[0])
        if n%2==0:
            gif.append(framed(art,t,720).quantize(palette=pal,dither=Image.Dither.NONE));small.append(art.resize((160,73),Image.Resampling.LANCZOS).quantize(palette=pal,dither=Image.Dither.NONE))
    proc.stdin.close()
    if proc.wait()!=0:raise RuntimeError('Encoder failed')
    duration=[170,170,160]*16
    gif[0].save(output/'illumination-only-shimmer.gif',save_all=True,append_images=gif[1:],duration=duration,loop=0,optimize=True,disposal=1)
    small[0].save(output/'illumination-only-shimmer-160px-proxy.gif',save_all=True,append_images=small[1:],duration=duration,loop=0,optimize=True,disposal=1)
    (output/'shimmer-global-luminance.json').write_text(json.dumps({'mean_range':max(mean_luma)-min(mean_luma),'minimum':min(mean_luma),'maximum':max(mean_luma)},indent=2),encoding='utf-8')
    print('SHIMMER_ENCODE_READY',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'local/presence-refraction-review-v4');p.add_argument('--ffmpeg',type=Path);a=p.parse_args();generate(a.output,a.ffmpeg)
