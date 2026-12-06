"""Compare unchanged shoreline with Apple R10 iPhone 11 dimensional reference."""
from pathlib import Path
import json,sys,math
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT.parents[1]/'output/crescent-mockup-v1/.deps'))
import numpy as np
from shapely.geometry import Polygon,box,LineString
from PIL import Image,ImageDraw,ImageFont
OUT=ROOT/'docs/hardware/river-stone/iphone-mount/notch-microphone-review-v1';ref=json.loads((OUT/'apple-reference.json').read_text());m=json.loads((OUT.parent/'shoreline-concepts-v5/boundary-contract.json').read_text())['concepts']['B']
t=np.linspace(0,1,2001)[:,None];q=np.array(m['cubic_beziers_mm']);pts=np.concatenate([(1-t)**3*c[0]+3*(1-t)**2*t*c[1]+3*(1-t)*t*t*c[2]+t**3*c[3] for c in q]);opening=Polygon(pts)
notch=Polygon(ref['notch_profile_landscape_mm']);exposed=opening.intersection(notch)
slot=box(-75.455+5.88+.69,-3.92+.69,-75.455+5.88+1.38-.69,3.92-.69).buffer(.69,quad_segs=100)
# Degenerate box buffers correctly to the dimensioned capsule.
assert slot.is_valid and not slot.intersects(opening)
ys=np.linspace(-17.98,17.98,20001)
left=pts[pts[:,0]<-45];left=left[np.argsort(left[:,1])]
profile=np.array(ref['notch_profile_landscape_mm']);profile=profile[np.argsort(profile[:,1])]
depths=np.interp(ys,profile[:,1],profile[:,0])-np.interp(ys,left[:,1],left[:,0])
maxdepth=float(depths.max());peak_y=float(ys[depths.argmax()])
minslot=opening.distance(slot)
results={'notch_fully_concealed':exposed.is_empty,'exposed_notch_area_mm2':exposed.area,'maximum_exposed_width_mm':maxdepth,'maximum_at_landscape_y_mm':peak_y,'centre_exposed_width_mm':-64.735-opening.intersection(LineString([(-100,0),(100,0)])).bounds[0],'receiver_front_mic_exposed_to_front':False,'minimum_planar_slot_to_aperture_distance_mm':minslot,'status':'Nominal Apple geometry; not physical measurement; no acoustic pass','shoreline_sha256':__import__('hashlib').sha256((OUT.parent/'shoreline-concepts-v5/boundary-contract.json').read_bytes()).hexdigest()};(OUT/'checks.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results,indent=2))
BG='#f5f2eb';INK='#263833';TEAL='#008373';RED='#c13b32';BLUE='#287db0';BLACK='#171c1a'
def f(n,b=False):return ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf' if b else 'C:/Windows/Fonts/segoeui.ttf',n)
def text(d,x,y,s,n=28,c=INK,b=False):d.text((x,y),s,font=f(n,b),fill=c)
def drawpoly(d,g,xy,fill,outline=None):
 if g.is_empty:return
 if g.geom_type=='MultiPolygon':
  for part in g.geoms:drawpoly(d,part,xy,fill,outline)
  return
 p=[xy(*a) for a in g.exterior.coords];d.polygon(p,fill=fill)
 if outline:d.line(p,fill=outline,width=3)
body=box(-75.455+11,-37.86+11,75.455-11,37.86-11).buffer(11,quad_segs=100)
active=box(-69.885+6.47,-32.29+6.47,69.895-6.47,32.29-6.47).buffer(6.47,quad_segs=100)
im=Image.new('RGB',(2000,1430),BG);d=ImageDraw.Draw(im)
text(d,55,25,'iPhone 11 / actual dimensioned notch against current B',42,b=True)
text(d,55,90,'Apple R10, sheet 29.3 / 132. Green = current shoreline. Red = notch still visible.',28)
xy=lambda x,y:(1000+x*10,560+y*10)
drawpoly(d,body,xy,'#dedad0');drawpoly(d,opening,xy,'#d8ece5',TEAL);drawpoly(d,exposed,xy,RED)
# Dashed full notch outline and blue front inlet behind the opaque shore.
p=list(notch.exterior.coords)
for a,b in zip(p,p[1:]):d.line([xy(*a),xy(*b)],fill=BLACK,width=2)
drawpoly(d,slot,xy,BLUE)
text(d,610,490,'CURRENT OPENING',33,b=True)
text(d,570,540,'Notch outline and microphone inlet shown through case',24)
text(d,70,975,'Left end enlarged / rotated for clarity',31,b=True)
# Rotate for a shallow landscape detail: notch span runs horizontally.
zoom=lambda x,y:(510+y*21,1080+(x+70)*30)
region=box(-71,-21,-62.9,21)
drawpoly(d,region,zoom,'#dedad0');drawpoly(d,opening.intersection(region),zoom,'#d8ece5');drawpoly(d,notch,zoom,BLACK);drawpoly(d,exposed,zoom,RED);drawpoly(d,slot,zoom,BLUE)
for seg in q[8:12]:
 tt=np.linspace(0,1,300)[:,None];pp=(1-tt)**3*seg[0]+3*(1-tt)**2*tt*seg[1]+3*(1-tt)*tt*tt*seg[2]+tt**3*seg[3]
 visible=[zoom(*p) for p in pp if -21<=p[1]<=21 and -71<=p[0]<=-62.9]
 if len(visible)>1:d.line(visible,fill=TEAL,width=4)
text(d,1050,1005,'Not fully concealed',36,c=RED,b=True)
text(d,1050,1060,f'Up to {maxdepth:.2f} mm of black notch remains exposed.',27)
text(d,1050,1107,'Apple cutout: 35.96 mm wide x 5.15 mm deep.',27)
text(d,1050,1154,'Blue inlet: receiver / front microphone, 7.84 x 1.38 mm.',25)
text(d,1050,1200,'It is behind the material, not exposed by the aperture.',26,b=True)
text(d,55,1340,'Nominal body-centred registration; physical tolerance is not included. No geometry changed.',26)
text(d,55,1382,'Contour follows Apple vector outline calibrated to its dimensions; corner blends extend beyond the width datum.',23)
im.save(OUT/'actual-notch-overlay.png')
# A separate, plainly schematic section avoids suggesting a duct is already in CAD.
im=Image.new('RGB',(1800,1030),BG);d=ImageDraw.Draw(im)
text(d,55,30,'Front microphone / covered now, acoustic route still required',39,b=True)
text(d,55,100,'Apple identifies the front microphone and receiver at the shared front opening in the notch.',27)
text(d,55,175,'CURRENT CONCEPT',29,b=True);text(d,940,175,'PROPOSED SECTION / NOT IMPLEMENTED',29,b=True)
for left,proposed in [(70,False),(950,True)]:
 # Glass and recessed inlet shown in section, not to scale.
 d.rectangle((left,560,left+740,650),fill='#303d3a');d.rectangle((left+200,550,left+290,600),fill=BLUE)
 d.rectangle((left,340,left+550,535),fill='#d5cdbd')
 if proposed:
  d.rectangle((left+185,492,left+550,535),fill=BG)
  d.line((left+680,510,left+235,510,left+235,550),fill=BLUE,width=8)
  d.polygon([(left+235,557),(left+222,536),(left+248,536)],fill=BLUE)
 else:
  d.line((left+238,220,left+238,325),fill=RED,width=7)
  d.line((left+214,305,left+262,353),fill=RED,width=7);d.line((left+214,353,left+262,305),fill=RED,width=7)
 text(d,left+20,390,'STONE / LEFT SHORE',25)
 text(d,left+350,680,'PHONE GLASS',24)
 text(d,left+50,740,'Original receiver / front-mic inlet',25,c=BLUE)
 if proposed:text(d,left,800,'Room air -> shaded inner-lip inlet -> short recess -> mic',23)
 else:text(d,left,800,'No verified front opening or connected duct in this mask.',23,c=RED)
text(d,55,890,f'The dimensioned inlet is about {minslot:.1f} mm behind the aperture edge in plan.',29,b=True)
text(d,55,940,'Channel width/depth, printability and voice pickup need a separate design and test. Keep zero-spacer seating.',25)
im.save(OUT/'microphone-path-status.png')
