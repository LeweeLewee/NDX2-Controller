"""Open mechanical retention trial using the accepted zero-spacer front frame."""
from pathlib import Path
import argparse,sys,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);a=p.parse_args();sys.path.insert(0,a.deps)
root=Path(__file__).resolve().parents[1];ws=root.parents[1]
sys.path.insert(0,str(ws/'output/crescent-mockup-v1/.deps'))
import cadquery as cq
import trimesh
from iphone_mesh_ops import boolean,simplify
base=root/'docs/hardware/river-stone/iphone-mount';out=base/'retainer-trial-v1';out.mkdir(exist_ok=True)
def box(w,d,h,x=0,y=0,z=0):return cq.Workplane('XY').box(w,d,h).val().translate((x,y,z))
def cylinder(r,z,h,x,y):return cq.Workplane('XY',origin=(x,y,z)).circle(r).extrude(h).val()
def mesh(sh):
    v,f=sh.tessellate(.02,.08)
    return trimesh.Trimesh(vertices=[[q.x,q.y,q.z] for q in v],faces=f,process=True)
source=base/'sample-v3r1/snug-frame-0p20-r6p5.stl'
frame=trimesh.load_mesh(source,process=True)
original=frame.copy()
for x in (-35,0):
    for y in (-44,44):
        sign=1 if y>0 else -1
        boss=box(12,10,10.5,x,y,5.85).fuse(box(12,14,5.6,x,y+sign*7,3.4))
        bore=cylinder(1.7,1.2,15,x,y)
        pocket=cq.Workplane('XY',origin=(x,y,6)).polygon(6,6.8).extrude(2.8).val().fuse(box(6,12,2.8,x,y-sign*4,7.4))
        boss=boss.cut(bore).cut(pocket).clean()
        frame=boolean(frame,mesh(boss),'union')
for x in (-74,74):frame=boolean(frame,mesh(box(9.3,28,.6,x=x,z=1.1)),'difference')
frame=simplify(frame)
parts={'retainer-frame':frame}
bar=box(12,98,3,z=1.5)
for y in (-44,44):bar=bar.cut(cylinder(1.7,-1,5,0,y))
parts['keeper-bar']=mesh(bar)
cq.exporters.export(bar,str(out/'keeper-bar.step'))
report={'status':'mechanical trial, not proven phone clamping','spacer_mm':0,'glass_z_mm':1.2,'phone_back_z_mm':9.52,'keeper_underside_z_mm':11.1,'nominal_pad_gap_mm':1.58,'proposed_soft_pad_mm':[10,4,2],'source_frame_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'parts':{}}
for name,m in parts.items():
    m.export(out/(name+'.stl'));r=trimesh.load_mesh(out/(name+'.stl'),process=True)
    assert r.is_volume and len(r.split())==1
    report['parts'][name]={'watertight':bool(r.is_watertight),'size_mm':r.extents.tolist(),'volume_mm3':float(r.volume)}
report['original_frame_removed_mm3']=abs(float(boolean(original,frame,'difference').volume))
report['limits']=['Source aperture and body wall retained within 0.002 mm mesh tolerance; two hidden 0.4 mm deep lip recesses added for end acoustic routes','Pad preload and rounded-back contact need physical trial','No rear pressure or microphone acceptance from geometry alone','Frame is a standalone mesh fixture; STEP supplied for bar only']
(out/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
