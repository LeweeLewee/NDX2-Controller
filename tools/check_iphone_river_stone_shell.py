"""Check actual community phone mesh against the enclosure; not physical proof."""
from pathlib import Path
import argparse,sys,json,math,hashlib
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);p.add_argument('--phone-bottom',type=float,default=36);p.add_argument('--phone-rear',type=float,default=0);p.add_argument('--rear-shift',type=float,default=0);p.add_argument('--mesh-deps',required=True);p.add_argument('--phone-step',required=True);p.add_argument('--study',default='shell-study-v2');p.add_argument('--fixture',default='retainer-trial-v1/retainer-frame.stl');a=p.parse_args()
sys.path.insert(0,a.deps);sys.path.insert(0,a.mesh_deps)
import cadquery as cq
import trimesh
import numpy as np
from iphone_mesh_ops import boolean
out=Path(__file__).resolve().parents[1]/'docs/hardware/river-stone/iphone-mount'/a.study
raw=cq.importers.importStep(a.phone_step).val()
phone=raw.rotate((0,0,0),(1,0,0),180).rotate((0,0,0),(0,0,1),90).translate((75.456,-37.86,5.36))
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
phone=phone.rotate((0,0,0),(0,1,0),180).rotate((0,0,0),(1,0,0),50).translate((0,a.phone_rear-55+37.85*c-1.6*s,a.phone_bottom+37.85*s+1.6*c))
v,f=phone.tessellate(.025,.08);pm=trimesh.Trimesh(vertices=[[q.x,q.y,q.z] for q in v],faces=f,process=True);pm.merge_vertices(digits_vertex=4);pm.update_faces(pm.nondegenerate_faces());pm.remove_unreferenced_vertices();pm.fix_normals(multibody=True)
print('Phone mesh',pm.is_watertight,pm.is_winding_consistent,pm.is_volume,pm.volume,flush=True)
report={'spacer_mm':0.0,'status':'community CAD collision check only; not physical or acoustic proof','phone_tessellation_tolerance_mm':.025,'checks':{}}
for n in ('shell','keeper--35','keeper-0','cover'):
 m=trimesh.load_mesh(out/(n+'.stl'),process=True)
 # Exported print meshes must pass unchanged; do not globally weld away small features.
 print(n,m.is_volume,m.is_watertight,m.is_winding_consistent,flush=True)
 if not m.is_volume:
  report['status']='BLOCKED: exported '+n+' mesh is not a closed volume; collision and removal checks incomplete'
  report['checks'][n]={'watertight':bool(m.is_watertight),'is_volume':bool(m.is_volume)}
  (out/'phone-collision-check.json').write_text(json.dumps(report,indent=2)+'\n')
  raise SystemExit(report['status'])
 inter=boolean(pm,m,'intersection')
 report['checks'][n]={'phone_overlap_mm3':abs(float(inter.volume)),'watertight':bool(m.is_watertight),'components':len(m.split()),'bounds_mm':m.extents.tolist()}
shell=trimesh.load_mesh(out/'shell.stl',process=True)


# A long straight driver cannot be assumed to clear the rear wall. Check an L-key
# pose with 16 mm short arm and 110 mm long arm, 3 mm conservative round envelope.
T=trimesh.transformations.translation_matrix((0,a.phone_rear-55+37.85*c-1.6*s,a.phone_bottom+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
fixture_path=out.parent/a.fixture
fixture=trimesh.load_mesh(fixture_path,process=True);fixture.apply_transform(T)
report['retainer_trial_phone_overlap_mm3']=abs(float(boolean(pm,fixture,'intersection').volume))
report['rear_pad_gap_samples']=[]
for x in (-35,0):
 for y in (-34,34):
  starts=np.array([[x+dx,y+dy,11.1] for dx in (-4,0,4) for dy in (-1.5,0,1.5)])
  starts=trimesh.transform_points(starts,T)
  directions=np.tile(T[:3,:3]@np.array([0,0,-1.]),(len(starts),1))
  gaps=[]
  tri=pm.triangles;e1=tri[:,1]-tri[:,0];e2=tri[:,2]-tri[:,0]
  for origin,direction in zip(starts,directions):
   h=np.cross(np.broadcast_to(direction,e2.shape),e2);det=np.einsum('ij,ij->i',e1,h)
   valid=np.abs(det)>1e-9;inv=np.zeros_like(det);inv[valid]=1/det[valid]
   delta=origin-tri[:,0];u=inv*np.einsum('ij,ij->i',delta,h);q=np.cross(delta,e1)
   v=inv*np.einsum('ij,j->i',q,direction);t=inv*np.einsum('ij,ij->i',e2,q)
   good=valid&(u>=-1e-8)&(v>=-1e-8)&(u+v<=1+1e-8)&(t>0)
   gaps.append(float(t[good].min()) if np.any(good) else None)
  report['rear_pad_gap_samples'].append({'x':x,'y':y,'gap_mm':gaps,'min_mm':min(v for v in gaps if v is not None),'max_mm':max(v for v in gaps if v is not None)})
report['keeper_tool_access']={'tool':'L-key, 16 mm short arm / 110 mm long arm / 3 mm diameter envelope','pose_only_not_insertion_sweep':True,'checks':[]}
for x in (-35,0):
 for y in (-44,44):
  # Start 2 mm above printed bar, at the assumed button-head top.
  short=trimesh.creation.cylinder(radius=1.5,segment=[[x,y,16.1],[x,y,32.1]],sections=24)
  long=trimesh.creation.cylinder(radius=1.5,segment=([[x,y,32.1],[x,y-110,32.1]] if y>0 else [[x,y,16.1],[x,y,126.1]]),sections=24)
  short.apply_transform(T);long.apply_transform(T)
  report['keeper_tool_access']['checks'].append({'station_x':x,'station_y':y,'orientation':'short end into upper screw' if y>0 else 'long end into lower screw','short_arm_shell_overlap_mm3':abs(float(boolean(shell,short,'intersection').volume)),'long_arm_shell_overlap_mm3':abs(float(boolean(shell,long,'intersection').volume)),'tool_phone_overlap_mm3':abs(float(boolean(pm,short,'intersection').volume))+abs(float(boolean(pm,long,'intersection').volume))})

path=[]
for i in range(9):path.append(('rear',i,(0,i*s,-i*c)))
for i in (np.linspace(0,a.rear_shift,16)[1:] if a.rear_shift>0 else []):path.append(('rearward',float(i),(0,8*s+i,-8*c-i/7)))
for i in range(5,126,5):path.append(('down',i,(0,8*s+a.rear_shift,-8*c-a.rear_shift/7-i)))
report['sampled_removal']={'bank_cover_and_keepers_removed':True,'rear_travel_mm':8,'extra_world_y_shift_mm':a.rear_shift,'then_vertical_down_mm':125,'samples':[],'continuous_sweep_proven':False}
for stage,travel,shift in path:
 moved=pm.copy();moved.apply_translation(shift)
 hit=boolean(shell,moved,'intersection')
 report['sampled_removal']['samples'].append({'stage':stage,'travel_mm':travel,'overlap_mm3':abs(float(hit.volume))})
report['sampled_removal']['max_overlap_mm3']=max(q['overlap_mm3'] for q in report['sampled_removal']['samples'])
report['input_sha256']={n:hashlib.sha256((out/(n+'.stl')).read_bytes()).hexdigest() for n in ('shell','cover','keeper--35','keeper-0')}
report['collision_tolerance_mm3']=0.001
report['checked_positions_pass']=all(v['phone_overlap_mm3']<.001 for v in report['checks'].values()) and report['retainer_trial_phone_overlap_mm3']<.001 and report['sampled_removal']['max_overlap_mm3']<.001 and all(v[k]<.001 for v in report['keeper_tool_access']['checks'] for k in ('short_arm_shell_overlap_mm3','long_arm_shell_overlap_mm3','tool_phone_overlap_mm3'))
(out/'phone-collision-check.json').write_text(json.dumps(report,indent=2)+'\n')
if not report['checked_positions_pass']:raise SystemExit('Collision checks failed; inspect report')
print(json.dumps(report,indent=2))
