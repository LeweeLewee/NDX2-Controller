"""Concept-only local notch concealment and front acoustic passage. No CAD writes."""
from pathlib import Path
import json,sys,math,hashlib,copy
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT.parents[1]/'output/crescent-mockup-v1/.deps'))
import numpy as np
from shapely.geometry import Polygon,box,LineString
from PIL import Image,ImageDraw,ImageFont
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
BASE=ROOT/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'shoreline-concepts-v6';OUT.mkdir(exist_ok=True)
old=json.loads((BASE/'shoreline-concepts-v5/boundary-contract.json').read_text());ref=json.loads((BASE/'notch-microphone-review-v1/apple-reference.json').read_text());contract=copy.deepcopy(old);m=contract['concepts']['B'];previous=np.array(m['cubic_beziers_mm']);cs=previous.copy()
cs[8,2:,0]+=1.2;cs[9:11,:,0]+=1.2;cs[11,:2,0]+=1.2
assert np.array_equal(cs[:8],previous[:8]);assert np.array_equal(cs[8,:2],previous[8,:2]);assert np.array_equal(cs[11,2:],previous[11,2:])
for q,r in zip(cs,np.roll(cs,-1,axis=0)):
 assert np.allclose(q[-1],r[0]);a=q[-1]-q[-2];b=r[1]-r[0];assert np.dot(a,b)>0 and abs(float(np.linalg.det(np.stack([a,b]))))<1e-8
sample=lambda curves:np.concatenate([(1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3] for q in curves])
t=np.linspace(0,1,1001)[:,None];poly=Polygon(sample(cs));prior=Polygon(sample(previous));notch=Polygon(ref['notch_profile_landscape_mm']);clear=poly.distance(notch)
assert clear>=.8 and poly.intersection(notch).is_empty and prior.buffer(1e-6).covers(poly)
slot=LineString([(-68.885,-3.23),(-68.885,3.23)]).buffer(.69,quad_segs=100)
footprint=box(-70.2,-5,-63.3,5)
assert footprint.covers(slot) and footprint.intersects(poly)
W,H=contract['display_mm'];PPM=contract['points_per_mm'];safe=poly.buffer(-2)
for b in m['content_bands'].values():
 y0,y1=b['y_interval_mm'];rows=[safe.intersection(LineString([(-100,y),(100,y)])).bounds for y in np.linspace(y0,y1,501)]
 l=math.ceil((W/2+max(r[0] for r in rows))*PPM);r=math.ceil((W/2-min(r[2] for r in rows))*PPM)
 b.update(left_inset_pt=l,right_inset_pt=r);assert safe.buffer(1e-5).covers(box(-W/2+l/PPM,y0,W/2-r/PPM,y1))
bands=m['content_bands'];l=max(bands[b]['left_inset_pt'] for b in ['upper','middle','lower']);r=max(bands[b]['right_inset_pt'] for b in ['upper','middle','lower']);m['hardware_content_insets_pt'].update(left=l,right=r)
f=lambda pt:','.join(f'{v:.5f}' for v in pt);path='M '+f(cs[0,0])+' '+' '.join('C '+' '.join(f(p) for p in q[1:]) for q in cs)+' Z'
for k in ['unchanged_left_segments','translated_right_segments','source_boundary','minimum_left_trim_mm_over_notch_band_y_plus_minus_18']:m.pop(k,None)
m.update(name='Drift pool - concealed notch and acoustic lip',cubic_beziers_mm=cs.tolist(),svg_path_mm=path,bounds_mm=list(poly.bounds),area_mm2=round(poly.area,2),percent_of_current_aperture_area=round(poly.area/8811.662235030199*100,1),centroid_mm=[poly.centroid.x,poly.centroid.y],centroid_full_screen_pt=[round((poly.centroid.x+W/2)*PPM,2),round((poly.centroid.y+H/2)*PPM,2)],source_boundary='shoreline-concepts-v5, original B profiles',unchanged_segments=list(range(8)),modified_segments=[8,9,10,11],minimum_notch_clearance_mm=clear,left_middle_shift_mm=1.2)
contract.update(basis='v5 right/top/bottom exact; only left middle shifted inward, shoulder tangents preserved; zero spacers',status='CONCEPT ONLY - revised boundary and acoustic passage not physically accepted or implemented',hardware_reference='../notch-microphone-review-v1/apple-reference.json')
contract['limits']=['Apple dimensioned notch reference used; actual part registration not measured','0.84 mm nominal in-plane margin; viewing angle and tolerance need physical check','Acoustic passage is a connected concept volume, not implemented CAD or a voice-search pass','Software mapping retained from v5 for continuity; Apple physical panel bounds differ slightly']
contract['acoustic_concept']={'status':'Proposed, not CAD','plan_footprint_mm':[-70.2,-5,-63.3,5],'clear_width_mm':10,'clear_height_mm':1.5,'roof_thickness_mm':1.2,'local_glass_to_bank_top_mm':2.7,'existing_glass_to_face_mm':1.2,'local_bank_rise_mm':1.5,'entry':'Inner vertical lip face, across y=-5..5, below the opaque rim','receiver_to_aperture_shortest_plan_distance_mm':poly.distance(slot),'mouth_cross_section_mm2':15,'receiver_port_area_mm2':slot.area,'seating':'Zero spacers unchanged','route':'Room -> shaded inner-lip mouth -> open underside recess -> original receiver/front-mic inlet','manufacturing':'Local bank needs 1.5 mm buildup; open underside recess, roof bridge about 7 mm in preferred orientation; verify overhangs and slice before print','physical_validation':'Compare front voice pickup and actual app voice search with/without cover; preserve other mic paths'}
(OUT/'boundary-contract.json').write_text(json.dumps(contract,indent=2)+'\n',encoding='utf-8');(OUT/'b-boundary.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="150.9mm" height="75.7mm" viewBox="-75.45 -37.85 150.9 75.7"><path d="{path}" fill="none" stroke="black" stroke-width="0.15"/></svg>',encoding='utf-8')
cad=list((BASE/'shell-study-v2').glob('*.stl'))+list((BASE/'sample-v3r1').glob('*.stl'))
audit={'status':'Concept geometry only','right_top_bottom_control_points_identical_to_v5':True,'left_shoulder_endpoints_and_tangents_preserved':True,'all_joins_tangent_continuous':True,'minimum_notch_clearance_mm':clear,'notch_overlap_mm2':poly.intersection(notch).area,'remaining_clearance_after_0p2_registration_plus_0p2_print_allowance_mm':clear-.4,'allowances_are_design_budget_not_measured':True,'opening_area_lost_vs_v5_mm2':prior.area-poly.area,'passage_covers_entire_receiver_port_in_plan':footprint.covers(slot),'passage_intersects_open_air_at_aperture':footprint.intersects(poly),'cad_sha256':{str(p.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in cad},'acoustic_performance_verified':False}
assert audit['cad_sha256']==json.loads((BASE/'shoreline-concepts-v5/checks.json').read_text())['cad_sha256']
(OUT/'checks.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
BG='#f5f2eb';INK='#263833';TEAL='#008373';BLUE='#287db0';ORANGE='#e7bb74'
font=lambda n,b=False:ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf' if b else 'C:/Windows/Fonts/segoeui.ttf',n)
def txt(d,x,y,s,n=27,c=INK,b=False):d.text((x,y),s,font=font(n,b),fill=c)
def shape(d,g,xy,col,stroke=None):
 if g.is_empty:return
 if g.geom_type=='MultiPolygon':
  for z in g.geoms:shape(d,z,xy,col,stroke)
  return
 p=[xy(*a) for a in g.exterior.coords];d.polygon(p,fill=col)
 if stroke:d.line(p,fill=stroke,width=3)
def stroke(d,g,xy,col,width=3):d.line([xy(*a) for a in g.exterior.coords],fill=col,width=width)
body=box(-64.455,-26.86,64.455,26.86).buffer(11,quad_segs=80)
im=Image.new('RGB',(2000,1430),BG);dr=ImageDraw.Draw(im)
txt(dr,55,25,'B Drift pool / notch hidden, acoustic inlet beneath the left lip',39,b=True)
txt(dr,55,88,'Right, top and bottom are identical to v5. Only the middle of the left sweep moves inward.',27)
xy=lambda x,y:(1000+x*10,550+y*10)
shape(dr,body,xy,'#dedad0');shape(dr,poly,xy,'#d8ece5',TEAL);stroke(dr,prior,xy,'#adaca6',2)
shape(dr,notch,xy,'#262b29');shape(dr,slot,xy,BLUE);stroke(dr,footprint,xy,BLUE,2)
txt(dr,540,460,'REVISED OPENING',34,b=True)
txt(dr,540,515,'Grey hairline: previous edge   Green: revised edge',25)
txt(dr,540,560,'Notch and acoustic recess shown through the cover',25)
txt(dr,55,950,'Left end enlarged / rotated for clarity',30,b=True)
zoom=lambda x,y:(510+y*21,1050+(x+70)*31);region=box(-71,-21,-62.2,21)
shape(dr,region,zoom,'#dedad0');shape(dr,poly.intersection(region),zoom,'#d8ece5');shape(dr,notch.buffer(.8).intersection(region),zoom,ORANGE);shape(dr,notch,zoom,'#262b29');shape(dr,slot,zoom,BLUE)
# Draw current and previous shoreline only inside the zoom window.
for curve,col in [(cs,TEAL),(previous,'#99978e')]:
 points=sample(curve)[sample(curve)[:,0]<-45]
 for a,b in zip(points,points[1:]):
  if region.covers(LineString([a,b])):dr.line([zoom(*a),zoom(*b)],fill=col,width=3)
txt(dr,1040,1000,'0.84 mm minimum notch concealment margin',31,b=True)
txt(dr,1040,1054,'Amber: 0.8 mm clearance envelope around the notch.',25)
txt(dr,1040,1100,'Left middle moves 1.2 mm; shoulder joins stay fixed.',25)
txt(dr,1040,1146,'No notch overlap remains in nominal geometry.',27,b=True)
txt(dr,1040,1192,'Blue: receiver inlet and connected underside recess.',25)
txt(dr,55,1342,'Concept only. Allowance covers nominal in-plane variation; seated-angle visibility and voice pickup need a physical trial.',24)
im.save(OUT/'revised-concept.png')
im=Image.new('RGB',(1900,1160),BG);dr=ImageDraw.Draw(im)
txt(dr,55,25,'A clear microphone path / shaded side entry, unchanged phone seating',37,b=True)
txt(dr,55,91,'The 10 mm-wide open recess reaches the whole receiver/front-mic port. No membrane or foam across it.',25)
txt(dr,55,170,'UNDERSIDE PLAN',28,b=True);txt(dr,1010,170,'SECTION THROUGH INLET / SCHEMATIC',28,b=True)
# Plan rotate like detail, receiver centred x=-68.885.
plan=lambda x,y:(480+y*43,295+(x+70.2)*55)
shape(dr,box(-71,-7,-62,7),plan,'#dedad0');shape(dr,poly.intersection(box(-71,-7,-62,7)),plan,'#d8ece5');shape(dr,footprint,plan,'#b7d7e8',BLUE);shape(dr,slot,plan,BLUE)
txt(dr,70,810,'10 mm clear width x 1.5 mm clear height',28,b=True)
txt(dr,70,857,f'Receiver to inner-lip mouth: about {poly.distance(slot):.1f} mm in plan.',25)
# Section: glass z0, channel roof underside1.5, top2.7.
left=1010;dr.rectangle((left,690,left+800,770),fill='#303d3a')
# Raised bank top with side-entry duct, schematic only.
dr.polygon([(left,330),(left+570,330),(left+570,510),(left+200,510),(left+200,690),(left,690)],fill='#d5cdbd')
dr.rectangle((left+230,680,left+320,730),fill=BLUE)
dr.line((left+760,590,left+275,590,left+275,675),fill=BLUE,width=8);dr.polygon([(left+275,682),(left+262,660),(left+288,660)],fill=BLUE)
txt(dr,left+30,380,'Opaque roof: 1.2 mm',27)
txt(dr,left+320,540,'1.5 mm clear air height',24)
txt(dr,left+590,640,'Room air',24,c=BLUE)
txt(dr,left+30,810,'Local left-bank height: 2.7 mm above glass',27,b=True)
txt(dr,left+30,857,'1.5 mm local buildup above the existing 1.2 mm lip.',24)
txt(dr,55,960,'Print concept: open underside pocket; keep a solid roof and verify the short bridge/overhang in the slicer.',26)
txt(dr,55,1008,'A connected air volume is defined, but voice performance and off-axis concealment are not yet tested.',26)
txt(dr,55,1056,'No final CAD changed. The top/bottom/right aperture edges and zero-spacer phone position remain fixed.',26)
im.save(OUT/'acoustic-passage-concept.png')
# Reusable 1:1 paper outline, visual only; it cannot simulate the acoustic recess.
pdf=canvas.Canvas(str(OUT/'paper-mask-trial.pdf'),pagesize=A4);pdf.setTitle('B Drift pool v6 - notch concealment paper trial')
pdf.setFont('Helvetica-Bold',19);pdf.drawString(18*mm,277*mm,'B Drift pool / left notch correction')
pdf.setFont('Helvetica',10);pdf.drawString(18*mm,268*mm,'Print 100% / Actual size. This paper trial does not simulate the acoustic passage.')
pdf.saveState();pdf.translate(105*mm,195*mm);pdf.scale(mm,-mm);pdf.setFillColorRGB(.88,.86,.81);pdf.rect(-75.45,-37.85,150.9,75.7,fill=1,stroke=0)
p=pdf.beginPath();p.moveTo(*cs[0,0]);
for q in cs:p.curveTo(*q[1],*q[2],*q[3])
p.close();pdf.setFillColorRGB(1,1,1);pdf.setLineWidth(.15);pdf.drawPath(p,fill=1,stroke=1)
pdf.setDash(1,.8);pdf.roundRect(-69.45,-31.85,138.9,63.7,6.5,stroke=1,fill=0);pdf.setDash();
for x,y,dx,dy in [(0,-37.85,0,4),(0,37.85,0,-4),(-75.45,0,4,0),(75.45,0,-4,0)]:pdf.line(x,y,x+dx,y+dy)
pdf.restoreState();pdf.setFont('Helvetica',10)
lines=['Notch / receiver LEFT. Lightning end RIGHT.','Cut the white opening and outer rectangle. Align centre ticks to the passed aperture.','Attach only to the case; do not press or tape onto glass or microphone openings.','Left middle moved 1.2 mm. Nominal minimum notch margin is 0.84 mm.','Right, top and bottom curves are identical to v5. Zero spacers.','Check concealment straight on and at normal seated angles; check touch access.','Paper is for visual checks only. Remove it for voice use: it has no acoustic recess.','The proposed printed channel needs its own physical test before final CAD approval.']
for i,line in enumerate(lines):pdf.drawString(18*mm,(145-i*7)*mm,line)
pdf.line(18*mm,60*mm,68*mm,60*mm);pdf.drawString(18*mm,53*mm,'This calibration line must measure 50 mm.')
pdf.setFont('Helvetica',8);pdf.drawString(18*mm,25*mm,'6 December 2026 | Concept v6 | Final shell and retainer CAD unchanged');pdf.save()
print(json.dumps({'margin':clear,'insets':m['hardware_content_insets_pt'],'bands':m['content_bands'],'acoustic':contract['acoustic_concept'],'area_lost':prior.area-poly.area},indent=2))
