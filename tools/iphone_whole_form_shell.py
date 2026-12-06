"""Whole-body River Stone engineering rebuild from the selected analytic pebble."""
import argparse,sys,json,math,hashlib,shutil
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);p.add_argument('--form',default='J');a=p.parse_args();sys.path.insert(0,a.deps)
import cadquery as cq
BASE=Path(__file__).resolve().parents[1]/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'shell-study-v5';OUT.mkdir(exist_ok=True)
form=BASE/'whole-form-v5'/a.form
parameters=json.loads((form/'form-parameters.json').read_text(encoding='utf-8'))

def log(s):print(s,flush=True)
def box(w,d,h,x=0,y=0,z=0):return cq.Workplane('XY').box(w,d,h).val().translate((x,y,z))
def rr(w,d,r,z,h):return cq.Workplane('XY',origin=(0,0,z)).rect(w,d).extrude(h).edges('|Z').fillet(r).val()
def cylinder(r,z,h,x,y):return cq.Workplane('XY',origin=(x,y,z)).circle(r).extrude(h).val()
def hexcut(x,y,z,h):return cq.Workplane('XY',origin=(x,y,z)).polygon(6,6.8).extrude(h).val()
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
def pose(sh):return sh.rotate((0,0,0),(0,1,0),180).rotate((0,0,0),(1,0,0),50).translate(tuple(np.array(parameters['phone_pose'])[:3,3]))
def vol(a,b):return abs(a.intersect(b).Volume())
# Mesh Booleans avoid pathological BRep fusion between the detailed fit wall and loft.
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'output/crescent-mockup-v1/.deps'))
import trimesh
import numpy as np
from iphone_mesh_ops import boolean, simplify
SPACER=0.0
GLASS_Z=1.2+SPACER
PHONE_BACK_Z=GLASS_Z+8.32
KEEPER_Z=PHONE_BACK_Z+1.58
PAD_GAP=KEEPER_Z-PHONE_BACK_Z
# The fitted phone seat and keeper system move together as one assembly.
class MeshSolid:
 def __init__(self,source):
  if isinstance(source,trimesh.Trimesh):self.m=source
  else:
   v,f=source.tessellate(.04,.08);self.m=trimesh.Trimesh(vertices=[[q.x,q.y,q.z] for q in v],faces=f,process=True);self.m.fix_normals()
 def cut(self,b):return MeshSolid(boolean(self.m,b.m,'difference'))
 def fuse(self,b):return MeshSolid(boolean(self.m,b.m,'union'))
 def intersect(self,b):return MeshSolid(boolean(self.m,b.m,'intersection'))
 def clean(self):
  pieces=self.m.split(only_watertight=False)
  meaningful=[q for q in pieces if abs(q.volume)>1e-5]
  return MeshSolid(trimesh.util.concatenate(meaningful)) if len(meaningful)<len(pieces) else self
 def isValid(self):return self.m.is_watertight and self.m.is_winding_consistent
 def Solids(self):return self.m.split()
 def Volume(self):return float(self.m.volume)
 def translate(self,v):
  m=self.m.copy();m.apply_translation(v);return MeshSolid(m)
 def rotate(self,origin,end,deg):
  m=self.m.copy();direction=np.array(end)-np.array(origin);m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(deg),direction,origin));return MeshSolid(m)
 def tessellate(self,*args):return [cq.Vector(*v) for v in self.m.vertices],self.m.faces.tolist()
_cad_box,_cad_rr,_cad_cylinder,_cad_hex=box,rr,cylinder,hexcut
box=lambda *v,**k:MeshSolid(_cad_box(*v,**k))
rr=lambda *v,**k:MeshSolid(_cad_rr(*v,**k))
cylinder=lambda *v,**k:MeshSolid(_cad_cylinder(*v,**k))
hexcut=lambda *v,**k:MeshSolid(_cad_hex(*v,**k))
def read_source(name):
 data=np.load(form/(name+'.npz'));return MeshSolid(trimesh.Trimesh(vertices=data['vertices'],faces=data['faces'],process=False))
outer=read_source('outer-source');outer_base=read_source('uncut-source')
log('Using new analytic whole-body envelope '+a.form)
pocket_skin_outside=abs(pose(rr(160,85,11,1.2,1.2)).cut(outer).Volume())
log('Front pocket band outside exterior: '+str(pocket_skin_outside))
assert pocket_skin_outside<.001, 'Phone clearance pocket must not break through the visible crown'
inner=MeshSolid(outer_base.m.copy());inner.m.vertices=inner.m.vertices*.95+np.array([0,0,2])
inner=inner.cut(box(400,400,200,z=parameters['height']-3+100))
inner=inner.cut(pose(box(400,400,300,z=-148.8)))
shell=outer.cut(inner)
# Remove shell intrusions behind the screen, then restore the precise passed wall.
shell=shell.cut(pose(rr(160,85,11,1.2,55)))
# The exact v6 aperture is cut once, after integration. No legacy rectangular opening.
fit=MeshSolid(trimesh.load_mesh(BASE/'sample-v3r1/snug-frame-0p20-r6p5.stl',process=True))
log('Imported passed frame')
# Preserve the entire fitted seat, not only a collision-free clipped fragment.
fit_outside=abs(pose(fit).cut(outer).Volume());log('Passed frame outside exterior: '+str(fit_outside))
assert fit_outside<.001, 'Exterior must enclose the complete passed phone frame'
fit_world=pose(fit);shell=shell.fuse(fit_world);log('Fitted frame integrated by mesh union')
# Broad bay cavity; this is an envelope, not exact bank restraint yet.
bank=box(147,72,28,y=28,z=22);bay=box(151,76,32,y=28,z=22)
shell=shell.cut(bay)
# Underside opening and flush cover, 0.3 mm perimeter gap.
opening=MeshSolid(cq.Workplane('XY',origin=(0,28,-5)).ellipse(90,55).extrude(10).val())
shell=shell.cut(opening)
cover=MeshSolid(cq.Workplane('XY',origin=(0,28,0)).ellipse(89.7,54.7).extrude(3).val())
base_fasteners=[(x,y) for x in (-82.5,82.5) for y in (16,40)]
for x,y in base_fasteners:
 boss=cylinder(6,3,10,x,y).fuse(box(28,12,10,x=x+math.copysign(10,x),y=y,z=8))
 shell=shell.fuse(boss.intersect(outer))
 shell=shell.cut(cylinder(1.7,2,12,x,y)).cut(hexcut(x,y,9,5))
 cover=cover.cut(cylinder(1.7,-1,5,x,y)).cut(cylinder(3.1,-.1,1.9,x,y))
# Bank supports: 0.5 mm pad space above four 4.5 mm risers; no hard battery clamping.
for x in (-60,60):
 for y in (0,56):cover=cover.fuse(box(12,10,4.5,x=x,y=y,z=5.25))
# Two 10 mm removable strap paths and sheltered underside ventilation.
for x in (-50,50):
 for y in (-10,66):cover=cover.cut(box(10.4,2.4,6,x=x,y=y,z=2))
for x in (-25,-15,-5,5,15,25):cover=cover.cut(box(2,12,6,x=x,y=60,z=2))
cover=cover.clean()
# Rear keeper bars on hard stops. Pads only at the chassis perimeter, away from camera.
keepers={};pads={}
for x in (-35,0):
 bar=box(12,98,3,x=x,z=KEEPER_Z+1.5)
 for y in (-44,44):
  boss=box(12,10,KEEPER_Z-.6,x=x,y=y,z=(KEEPER_Z+.6)/2)
  # Tether to the outer shell behind the face without crossing the body.
  boss=boss.fuse(box(12,14,5.6,x=x,y=y+math.copysign(7,y),z=3.4))
  shell=shell.fuse(pose(boss).intersect(outer))
  bore=cylinder(1.7,1.2,15,x,y)
  # Side-access nut slot at z6..8.8; no heat-set insert dimensions assumed.
  pocket=hexcut(x,y,6,2.8).fuse(box(6,12,2.8,x=x,y=y-math.copysign(4,y),z=7.4))
  shell=shell.cut(pose(bore)).cut(pose(pocket))
  bar=bar.cut(cylinder(1.7,10,7,x,y))
 for y in (-34,34):pads[f'pad-{x}-{y}']=pose(box(10,4,PAD_GAP,x=x,y=y,z=PHONE_BACK_Z+PAD_GAP/2))
 keepers[f'keeper-{x}']=pose(bar)
# Protected routes, above table plane. Exact inlet registration remains a physical check.
channels={
 'front-notch':pose(box(70,36,6.8,x=95,z=4.6)),
 'lightning-end':pose(box(70,52.8,15,x=-95,z=8.7)),
 'rear-camera':pose(box(90,24,9,x=85,y=22,z=15.5)),
}
# Recesses in the rear of the lip maintain an end route with zero front spacers.
# Front face/aperture remain unchanged; 0.8 mm lip material remains under these routes.
# Broad internal end clearances terminate inside the cavity, preserving the exterior skin.
channels={name:ch.intersect(inner) for name,ch in channels.items()}
for x in (-74,74):
 channels[f'lip-relief-{x}']=pose(box(9.3,28,.6,x=x,z=1.1))
for name,ch in channels.items():shell=shell.cut(ch)
# User measured plug, with separate provisional manufacturing allowances.
cable=json.loads((BASE/'cable-measurements.json').read_text(encoding='utf-8'))
plug_dims=cable['lightning_plug_mm'];allow=cable['provisional_clearance_mm']
plug_length=plug_dims['length']+allow['beyond_plug_end']+allow['cut_overlap_into_phone_end']
plug_x=-75.45+allow['cut_overlap_into_phone_end']-plug_length/2
plug=pose(box(plug_length,plug_dims['width']+2*allow['radial_each_side'],plug_dims['height']+2*allow['radial_each_side'],x=plug_x,z=GLASS_Z+6))
# Turn space remains a placeholder, centred at the measured flexible-cable start.
turn=pose(box(10,16,24,x=-75.45-plug_dims['length']+2,z=GLASS_Z+18))
bank_port=box(24,30,18,x=85.5,y=28,z=23)
shell=shell.cut(plug).cut(turn).cut(bank_port)
# Exact v6 aperture and shaded acoustic duct, reapplied after every union.
curves=-np.array(json.loads((BASE/'shoreline-concepts-v6/boundary-contract.json').read_text())['concepts']['B']['cubic_beziers_mm'])
wire=cq.Wire.assembleEdges([cq.Edge.makeBezier([cq.Vector(x,y,-100) for x,y in q]) for q in curves])
aperture_cad=cq.Solid.extrudeLinear(wire,[],cq.Vector(0,0,101.201))
av,af=aperture_cad.tessellate(.008,.04)
aperture=MeshSolid(trimesh.Trimesh(vertices=[[q.x,q.y,q.z] for q in av],faces=af,process=True))
shell=shell.cut(pose(aperture)).cut(pose(box(6.9,10,1.501,x=66.75,z=.4505)))
# Hidden driver clearance into the lower-left keeper through the service opening.
shell=shell.cut(pose(cylinder(2.,14.101,112,-35,-44)))
# All engineered additions stay inside the accepted curved envelope.
shell=shell.intersect(outer)
shell=shell.cut(box(600,600,400.004,z=-199.998))
shell=shell.clean();shell=MeshSolid(simplify(shell.m))
# Boolean cuts introduce rim vertices by linear interpolation across the curved
# surface. Put those vertices on the analytic lip height to avoid a scalloped rim.
import shapely
from shapely.geometry import Polygon
from iphone_pebble_form import curves_points
local=shell.m.copy();local.apply_transform(np.linalg.inv(np.array(parameters['phone_pose'])))
from shapely.geometry import MultiLineString
aperture_lines=trimesh.intersections.mesh_plane(aperture.m,[0,0,1],[0,0,0])
aperture_boundary=MultiLineString(aperture_lines[:,:,:2].tolist())
near=shapely.distance(shapely.points(local.vertices[:,:2]),aperture_boundary)<.003
front_faces=(local.face_normals[:,2]<-.05)&(local.triangles_center[:,2]<-.5)
front_vertices=np.zeros(len(local.vertices),dtype=bool);front_vertices[local.faces[front_faces].ravel()]=True
rim=near&front_vertices&(local.vertices[:,2]<-.5)
xy=local.vertices[rim,:2]
def ramp(v,lo,pl,ph,hi):
 q=np.clip(np.minimum((v-lo)/(pl-lo),(hi-v)/(hi-ph)),0,1);return q*q*(3-2*q)
rise=1.5*ramp(xy[:,0],58,62,71.7,80)*ramp(xy[:,1],-18,-6.5,6.5,18)
local.vertices[rim,2]=-.8-rise
local.apply_transform(np.array(parameters['phone_pose']));shell=MeshSolid(simplify(local,.001))
log('Analytic lip registration: '+str(int(rim.sum()))+' boundary vertices')
log('Shell operations complete')
phone=pose(box(150.9,75.7,8.3,z=GLASS_Z+8.3/2))
camera=pose(box(34.3,31.1,5,x=55.836,y=19.62,z=PHONE_BACK_Z+2.5))
parts={'shell':shell,'cover':cover,**keepers}
report={'status':'engineering study, not released for printing','passed_frame_outside_exterior_mm3':fit_outside,'front_pocket_band_outside_exterior_mm3':pocket_skin_outside,'form_parameters':parameters,'phone_pose':parameters['phone_pose'],'aperture_contract':'shoreline-concepts-v6/boundary-contract.json / B; exact Bezier tool','original_fit_window_mm':[138.9,63.7],'integral_passed_fit':'Mesh union of passed fit STL; analytic whole-body exterior; no fused STEP','spacer_assumption_mm':SPACER,'phone_glass_local_z_mm':GLASS_Z,'phone_back_local_z_mm':PHONE_BACK_Z,'keeper_hardstop_local_z_mm':KEEPER_Z,'pad_gap_mm':PAD_GAP,'proposed_foam_uncompressed_mm':2,'base_fasteners_xy_mm':base_fasteners,'fasteners':'M3 clearance 3.4; nut pockets 6.8 circumscribed diameter; actual hardware trial pending','checks':{},'limits':['Cable route installation and bending untested','Microphone route geometry is not acoustic proof','Scaled cavity is not a constant normal wall offset','Numerical isolated components below 0.00001 mm3 are discarded','Final shell mesh simplification tolerance 0.002 mm','Camera location is conservative community-model estimate','Retainer pad pressure and service access untested']}
report['cable_inputs']=cable
report['plug_cut_mm']=[plug_length,plug_dims['width']+2*allow['radial_each_side'],plug_dims['height']+2*allow['radial_each_side']]
for name,sh in parts.items():
 report['checks'][name]={'valid':sh.isValid(),'solids':len(sh.Solids()),'volume_mm3':sh.Volume()}
 log(name+': '+str(report['checks'][name]))
 if not sh.isValid() or len(sh.Solids())!=1:raise ValueError(name+' must be one closed solid')
 if sh.isValid():
  sh.m.export(OUT/(name+'.stl'))
  reread=trimesh.load_mesh(OUT/(name+'.stl'),process=True)
  encoding='binary'
  if not reread.is_volume:
   sh.m.export(OUT/(name+'.stl'),file_type='stl_ascii');reread=trimesh.load_mesh(OUT/(name+'.stl'),process=True);encoding='ASCII'
  report['checks'][name]['stl_encoding']=encoding
  report['checks'][name]['exported_stl_watertight']=bool(reread.is_watertight)
  report['checks'][name]['exported_stl_is_volume']=bool(reread.is_volume)
  if not reread.is_volume:raise ValueError(name+' failed STL round trip')
# STL files for fabrication use bed-flat keeper coordinates, separately from assembly views.
for name,sh in keepers.items():
 flat=sh.m.copy();T=np.array(parameters['phone_pose'])
 flat.apply_transform(np.linalg.inv(T));flat.apply_translation((0,0,-flat.bounds[0,2]));flat.export(OUT/(name+'-print.stl'))
# The notch-concealment area must remain opaque except for the defined acoustic duct.
mask_local=rr(138.9,63.7,6.5,0,.6).cut(aperture).cut(box(6.9,10,1.501,x=66.75,z=.4505))
mask=pose(mask_local);missing=mask.cut(shell)
report['checks']['concealment_mask_missing_mm3']=abs(missing.Volume())
lines=trimesh.intersections.mesh_plane(mask_local.m,[0,0,1],[0,0,.3])
missing_xy=trimesh.transform_points(missing.m.vertices,np.linalg.inv(np.array(parameters['phone_pose'])))[:,:2]
edge_error=float(shapely.distance(shapely.points(missing_xy),MultiLineString(lines[:,:,:2].tolist())).max()) if len(missing_xy) else 0.
report['checks']['concealment_mask_edge_error_mm']=edge_error
assert report['checks']['concealment_mask_missing_mm3']<.01 and edge_error<.025, (report['checks']['concealment_mask_missing_mm3'],edge_error)
report['checks']['bank_shell_overlap']=vol(bank,shell)
for name,reservation in [('plug',plug),('cable_turn',turn),('bank_front_port',bank_port)]:
 report['checks'][name+'_shell_overlap']=vol(reservation,shell)
 report['checks'][name+'_outside_outer_mm3']=abs(reservation.cut(outer).Volume())
report['checks']['bank_bay_shell_overlap']=vol(bay,shell)
report['checks']['cover_shell_overlap']=vol(cover,shell)
report['checks']['camera_shell_overlap']=vol(camera,shell)
# The box proxy overestimates rounded corners; record it without a false fit assertion.
report['checks']['nominal_phone_box_shell_overlap']=vol(phone,shell)
for name,sh in keepers.items():
 report['checks'][name+'_shell_overlap']=vol(sh,shell)
 report['checks'][name+'_bank_overlap']=vol(sh,bank)
 report['checks'][name+'_phone_box_overlap']=vol(sh,phone)
 report['checks'][name+'_outside_outer_volume']=abs(sh.cut(outer).Volume())
for name,ch in channels.items():report['checks'][name+'_channel_shell_overlap']=vol(ch,shell)


report['checks']['combined_shell']={'watertight':bool(shell.m.is_watertight),'consistent_winding':bool(shell.m.is_winding_consistent),'components':len(shell.m.split()),'volume_mm3':float(shell.m.volume),'bounds_mm':shell.m.bounds.tolist()}
# No duplicate JSON triangle archive.
# Preview is rendered directly from exported STL geometry.
scene=trimesh.Scene({n:sh.m for n,sh in {**parts,'phone':phone,'bank':bank}.items()});scene.export(OUT/'assembly-study.glb')
(OUT/'validation.json').write_text(json.dumps(report,indent=2)+'\n')
log(json.dumps(report,indent=2))
