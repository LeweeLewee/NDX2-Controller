"""Dimensioned v5 aperture review; schematic phone, not a photographic fit proof."""
import json, sys, math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parents[1]/'output/crescent-mockup-v1/.deps'))
from shapely.geometry import Polygon,box,LineString
import numpy as np
from PIL import Image,ImageDraw,ImageFont
OUT=ROOT/'docs/hardware/river-stone/iphone-mount/shoreline-concepts-v5'
d=json.loads((OUT/'boundary-contract.json').read_text(encoding='utf-8'));m=d['concepts']['B'];W,H=d['display_mm']
t=np.linspace(0,1,501)[:,None]
pts=np.concatenate([(1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3] for q in np.array(m['cubic_beziers_mm'])]);opening=Polygon(pts)
def rounded(w,h,r):return box(-w/2+r,-h/2+r,w/2-r,h/2-r).buffer(r,quad_segs=150)
active=rounded(W,H,6.47);passed=rounded(138.9,63.7,6.5);body=rounded(150.9,75.7,11)
fonts=lambda n,b=False:ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf' if b else 'C:/Windows/Fonts/segoeui.ttf',n)
BG='#f6f3ed';INK='#253834';TEAL='#00766c';BLUE='#2879ba';ORANGE='#efb578'
def text(draw,xy,s,size=27,fill=INK,b=False):draw.text(xy,s,font=fonts(size,b),fill=fill)
def point(p,cx,cy,s):return(cx+p[0]*s,cy+p[1]*s)
def poly(draw,g,cx,cy,s,fill):
 if g.is_empty:return
 if g.geom_type=='MultiPolygon':
  for part in g.geoms:poly(draw,part,cx,cy,s,fill)
  return
 draw.polygon([point(p,cx,cy,s) for p in g.exterior.coords],fill=fill)
def line(draw,g,cx,cy,s,col,width=3,dash=False):
 coords=list(g.exterior.coords)
 if not dash:draw.line([point(p,cx,cy,s) for p in coords],fill=col,width=width);return
 distance=0
 for p,q in zip(coords,coords[1:]):
  length=math.dist(p,q)*s
  steps=max(1,math.ceil(length/2))
  for k in range(steps):
   f=k/steps;h=(k+1)/steps
   if int(distance/7)%2==0:draw.line([point((p[0]+f*(q[0]-p[0]),p[1]+f*(q[1]-p[1])),cx,cy,s),point((p[0]+h*(q[0]-p[0]),p[1]+h*(q[1]-p[1])),cx,cy,s)],fill=col,width=width)
   distance+=length/steps
im=Image.new('RGB',(1800,1320),BG);dr=ImageDraw.Draw(im)
text(dr,(60,30),'B Drift pool / opening against the screen boundary',42,b=True)
text(dr,(60,100),'Blue dashed: nominal lit-screen perimeter     Grey dotted: passed aperture     Green: revised opening',25)
cx,cy,s=900,540,10
poly(dr,body,cx,cy,s,'#e2dfd7');poly(dr,active,cx,cy,s,'#c9ddeb');poly(dr,passed,cx,cy,s,ORANGE);poly(dr,opening,cx,cy,s,'#e8f3ed')
line(dr,active,cx,cy,s,BLUE,4,True);line(dr,passed,cx,cy,s,'#606462',3,True);line(dr,opening,cx,cy,s,TEAL,4)
text(dr,(625,495),'VISIBLE OPENING',33,b=True)
text(dr,(535,540),'Orange = extra screen covered by the shoreline',24)
text(dr,(60,960),'Remaining cover at top / bottom (mm)',31,b=True)
text(dr,(60,1007),'X from phone centre',25);text(dr,(470,1007),'Extra vs dotted passed aperture',25);text(dr,(1100,1007),'Total vs nominal lit-screen edge',25)
rows=[]
for i,x in enumerate([-50,-30,0,round(m['right_translation_mm'][0]/2,6),30,50]):
 cut=opening.intersection(LineString([(x,-100),(x,100)])).bounds
 vals={'x_mm':x,'top_extra_mm':cut[1]+31.85,'bottom_extra_mm':31.85-cut[3],'top_total_mm':cut[1]+H/2,'bottom_total_mm':H/2-cut[3]};rows.append(vals)
 y=1050+i*35
 text(dr,(90,y),f'{x:+.2f}',24);text(dr,(545,y),f"{vals['top_extra_mm']:.2f} / {vals['bottom_extra_mm']:.2f}",24);text(dr,(1200,y),f"{vals['top_total_mm']:.2f} / {vals['bottom_total_mm']:.2f}",24)
text(dr,(60,1270),'Panel position and R6.47 corners are derived, not measured. Notch omitted here; see black-area review.',23)
im.save(OUT/'screen-boundary-overlay.png')
# Illustrative notch with an explicit sensitivity range, not asserted phone geometry.
# A 5.5 mm depth is a trial drawing assumption; actual silhouette is not measured.
depth=5.5;span=35.0
notch=box(-W/2-3,-span/2+2.5,-W/2+depth-2.5,span/2-2.5).buffer(2.5,quad_segs=60).intersection(active)
physical_lit=active.difference(notch)
visible_black=opening.difference(physical_lit)
im=Image.new('RGB',(2200,1180),BG);dr=ImageDraw.Draw(im)
text(dr,(60,30),'iPhone 11 / black hardware versus drawable screen',44,b=True)
text(dr,(60,98),'Schematic: screen size derived; notch shape is illustrative and must be checked on the phone.',27)
for cx,label,masked in [(560,'Phone underneath / opening in green',False),(1640,'What the opening exposes / same assumed notch',True)]:
 cy=470;s=6.5
 text(dr,(cx-490,180),label,29,b=True)
 poly(dr,body,cx,cy,s,'#151918');poly(dr,active,cx,cy,s,'#c8e5df');poly(dr,notch,cx,cy,s,'#101413')
 if masked:
  # Paint only the material outside the opening, retaining physical black inside it.
  mask=Image.new('L',im.size,0);md=ImageDraw.Draw(mask);poly(md,body,cx,cy,s,255);poly(md,opening,cx,cy,s,0)
  im.paste('#ddd9cf',(0,0),mask);dr=ImageDraw.Draw(im)
 line(dr,opening,cx,cy,s,TEAL,4)
 line(dr,active,cx,cy,s,BLUE,2,True)
 # UIKit example safe rectangle is a layout guide, not an opaque black border.
 if not masked:
  ppm=d['points_per_mm'];safe=box(-W/2+44/ppm,-H/2,W/2-44/ppm,H/2-21/ppm)
  line(dr,safe,cx,cy,s,'#975daa',3,True)
 text(dr,(cx-460,755),'BLACK = inactive bezel / notch',26,b=True)
 text(dr,(cx-460,795),'PALE GREEN = drawable display',26)
 if masked:
  text(dr,(cx-460,840),'A black notch sliver can remain in this illustrative case.',24,fill='#a24331')
 else:
  text(dr,(cx-460,840),'Purple dashed = example iOS content safe area, not black.',23)
text(dr,(60,930),'Top/bottom: no inactive black band is predicted by the nominal centred geometry.',29,b=True)
text(dr,(60,978),'Notch: this drawing assumes 5.5 mm depth / 35 mm span; it is not a measured outline or a concealment pass.',25)
text(dr,(60,1020),'The opening leaves about 4.8 mm from the nominal screen edge at the left centre: exact notch depth matters.',25)
text(dr,(60,1062),'iOS safe-area padding remains lit screen. Its background can extend to the edges; it does not have to be black.',25)
text(dr,(60,1104),'No opening, CAD or app changes made for this review. Check actual notch registration with the paper mask.',25)
im.save(OUT/'iphone-black-area-review.png')
(OUT/'screen-overlay-measurements.json').write_text(json.dumps({'status':'Nominal geometric review, not measured phone registration','top_bottom_samples':rows,'notch_assumption_mm':{'depth':depth,'span':span},'notch_assumption_is_measured':False,'left_centre_screen_to_opening_mm':opening.intersection(LineString([(-100,0),(100,0)])).bounds[0]+W/2,'illustrative_black_exposed_mm2':visible_black.area},indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows,indent=2))
