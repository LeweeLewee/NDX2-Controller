"""Inspect sliced extrusion in the critical acoustic pocket; no printer access."""
from pathlib import Path
import json,re,sys,hashlib,zipfile,xml.etree.ElementTree as ET
from collections import defaultdict
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root.parents[1]/'output/crescent-mockup-v1/.deps'))
from shapely.geometry import LineString,box
from PIL import Image,ImageDraw,ImageFont
out=root/'docs/hardware/river-stone/iphone-mount/shoreline-trial-v1'
gcode=root/'local/iphone-shoreline-slice/plate_1.gcode'
# Verify the identity rotation/translation used below against the actual 3MF.
with zipfile.ZipFile(out/'shoreline-trial.3mf') as z:
    r=ET.fromstring(z.read('3D/3dmodel.model'))
    item=r.find('.//{*}build/{*}item')
    transform=list(map(float,item.get('transform').split()))
    assert transform==[1,0,0,0,1,0,0,0,1,128,128,0],transform
pos=dict(X=0.,Y=0.,Z=0.,E=0.);relative_e=True;absolute_xyz=True;feature='Custom';height=None
segs=[];stats=defaultdict(float)
for raw in gcode.read_text().splitlines():
    if raw.startswith('; FEATURE:'):feature=raw.split(':',1)[1].strip()
    if raw.startswith('; Z_HEIGHT:'):height=float(raw.split(':',1)[1])
    line=raw.split(';')[0].strip();cmd=line.split(' ')[0]
    if cmd=='M83':relative_e=True
    if cmd=='M82':relative_e=False
    if cmd=='G90':absolute_xyz=True
    if cmd=='G91':absolute_xyz=False
    vals={k:float(v) for k,v in re.findall(r'([XYZE])([-+]?(?:[0-9]*[.])?[0-9]+)',line)}
    if cmd=='G92':pos.update(vals);continue
    if cmd not in ['G0','G1']:continue
    nxt=pos.copy()
    for k in ['X','Y','Z']:
        if k in vals:nxt[k]=vals[k] if absolute_xyz else pos[k]+vals[k]
    extrusion=vals.get('E',0) if relative_e else vals.get('E',pos['E'])-pos['E']
    if 'E' in vals:nxt['E']=pos['E']+vals['E'] if relative_e else vals['E']
    if extrusion>0 and height is not None and feature!='Custom' and any(k in vals for k in ['X','Y']):
        stats[feature]+=extrusion
        pts=[(pos['X']-128,pos['Y']-128),(nxt['X']-128,nxt['Y']-128)]
        segs.append((height,feature,pts))
    pos=nxt
# Orca's plate export can retain the pre-slice build transform. Register the
# actual G-code independently to the two known symmetric keeper rectangles.
# Their isolated first-layer wall bounds also detect rotation or wrong scaling.
bar_centres=[]
for sign in [-1,1]:
    pts=[v for h,f,pair in segs if abs(h-.2)<1e-5 and f=='Outer wall'
         for v in pair if 85<sign*v[0]<105]
    xmin,xmax=min(v[0] for v in pts),max(v[0] for v in pts)
    ymin,ymax=min(v[1] for v in pts),max(v[1] for v in pts)
    # 0.50 first-layer bead + two 0.15 elephant-foot offsets = 0.80 reduction.
    assert abs((xmax-xmin)-11.2)<.05 and abs((ymax-ymin)-97.2)<.05,(xmin,xmax,ymin,ymax)
    bar_centres.append(((xmin+xmax)/2-sign*95,(ymin+ymax)/2))
assert max(abs(bar_centres[0][i]-bar_centres[1][i]) for i in [0,1])<.01
dx,dy=bar_centres[0]
segs=[(h,f,[(x-dx,y-dy) for x,y in pts]) for h,f,pts in segs]
critical=box(63.6,-4.7,69.9,4.7)
hits=[]
for h,feat,pts in segs:
    if 1.3-1e-6<=h<=2.6+1e-6 and LineString(pts).buffer(.225).intersects(critical):
        hits.append({'z':h,'feature':feat,'points':pts})
report={'gcode_sha256':hashlib.sha256(gcode.read_bytes()).hexdigest(),
        'mapping':'G-code registration from both known keeper rectangles; verified 3MF has no rotation',
        'gcode_xy_origin_mm':[128+dx,128+dy],
        'extrusion_filament_mm_by_feature':dict(stats),'critical_air_core_local_xy_mm':[63.6,-4.7,69.9,4.7],
        'checked_layer_tops_mm':[1.3,2.6],'assumed_bead_half_width_mm':.225,
        'model_or_support_paths_in_air_core':hits,'pass':not hits,
        'limits':'Toolpath clearance only; extrusion spread, roughness and actual acoustic performance require the physical print'}
(out/'toolpath-check.json').write_text(json.dumps(report,indent=2)+'\n')
assert not hits, hits[:5]
im=Image.new('RGB',(1500,1180),'#f3f0e9');d=ImageDraw.Draw(im)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
d.text((30,20),'Acoustic lip / actual P1S trial toolpaths',font=font(32),fill='#263833')
for i,z in enumerate([.2,1.2,1.6,2.6]):
    ox=40+(i%2)*750;oy=100+(i//2)*500
    d.text((ox,oy),f'Z {z:.1f} mm / '+('roof' if z<=1.2 else 'open air pocket'),font=font(25),fill='#263833')
    xy=lambda x,y:(ox+80+(x-58)*19,oy+70+(20-y)*9)
    d.rectangle([xy(63.3,5),xy(70.2,-5)],fill='#d4e6ec')
    for h,f,pts in segs:
        if abs(h-z)<1e-5 and any(57<x<81 and -21<y<21 for x,y in pts):
            clipped=LineString(pts).intersection(box(57,-21,81,21))
            if clipped.geom_type=='LineString' and not clipped.is_empty:
                color='#b48b58' if 'support' in f.lower() else '#297b73'
                d.line([xy(*v) for v in clipped.coords],fill=color,width=2)
d.text((30,1120),'Blue: passage footprint. Teal: part. Ochre: removable support. Roof is printed first; pocket remains open.',font=font(22),fill='#263833')
im.save(out/'acoustic-toolpaths.png');print(json.dumps({k:v for k,v in report.items() if k!='extrusion_filament_mm_by_feature'},indent=2))
