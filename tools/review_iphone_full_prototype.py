"""Check full shell slice registration, air core and support layout; no printer I/O."""
from pathlib import Path
import sys,json,hashlib,re,math,zipfile,xml.etree.ElementTree as ET,argparse
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import trimesh,numpy as np
from shapely.geometry import LineString,box
from shapely.ops import polygonize,unary_union
from PIL import Image,ImageDraw,ImageFont
parser=argparse.ArgumentParser();parser.add_argument('--revision',choices=['v1','v2','v3'],default='v1');parser.add_argument('--orientation',choices=['front-down','base-down'],default='front-down');args=parser.parse_args()
BASE=ROOT/'docs/hardware/river-stone/iphone-mount'/('full-prototype-'+args.revision)
OUT=BASE/args.orientation;WORK=ROOT/'local'/('iphone-full-prototype-'+args.revision if args.revision!='v1' else 'iphone-full-prototype')/args.orientation
report=json.loads((OUT/'slice-result.json').read_text())
path=WORK/'plate_1.gcode'
assert hashlib.sha256(path.read_bytes()).hexdigest()==report['gcode_sha256']
pos=dict(X=0.,Y=0.,Z=0.,E=0.);rel_e=True;abs_xyz=True;feature='Custom';height=None
segs=[];features=[];ids={};stats=defaultdict(float)
pattern=re.compile(r'([XYZE])([-+]?(?:[0-9]*[.])?[0-9]+)')
with path.open() as f:
    for raw in f:
        if raw.startswith('; FEATURE:'):feature=raw.split(':',1)[1].strip()
        if raw.startswith('; Z_HEIGHT:'):height=float(raw.split(':',1)[1])
        line=raw.split(';')[0].strip();cmd=line.split(' ')[0]
        if cmd=='M83':rel_e=True
        if cmd=='M82':rel_e=False
        if cmd=='G90':abs_xyz=True
        if cmd=='G91':abs_xyz=False
        if cmd not in ['G0','G1','G92']:continue
        vals={k:float(v) for k,v in pattern.findall(line)}
        if cmd=='G92':pos.update(vals);continue
        nxt=pos.copy()
        for k in ['X','Y','Z']:
            if k in vals:nxt[k]=vals[k] if abs_xyz else pos[k]+vals[k]
        e=vals.get('E',0) if rel_e else vals.get('E',pos['E'])-pos['E']
        if 'E' in vals:nxt['E']=pos['E']+vals['E'] if rel_e else vals['E']
        if e>0 and height is not None and feature!='Custom' and any(k in vals for k in ['X','Y']):
            if feature not in ids:ids[feature]=len(ids)
            segs.append([pos['X'],pos['Y'],nxt['X'],nxt['Y'],height]);features.append(ids[feature]);stats[feature]+=e
        pos=nxt
segs=np.array(segs);features=np.array(features)
raw_points=segs[:,:4].reshape(-1,2)
raw_bounds=np.r_[raw_points.min(axis=0),raw_points.max(axis=0)]
assert np.all(raw_bounds[:2]>.3) and np.all(raw_bounds[2:]<255.7),raw_bounds
assert not np.any((raw_points[:,0]<18.3)&(raw_points[:,1]<28.3)), 'P1S excluded corner'
with zipfile.ZipFile(OUT/'reference.3mf') as z:
    saved=ET.fromstring(z.read('3D/3dmodel.model')).find('.//{*}build/{*}item')
    tx=np.array(list(map(float,saved.get('transform').split())))
rotation=tx[:9].reshape(3,3).T
assert np.allclose(rotation.T@rotation,np.eye(3),atol=1e-7) and np.allclose(rotation[2],[0,0,1])
R=rotation[:2,:2]
segs[:,:2]=segs[:,:2]@R;segs[:,2:4]=segs[:,2:4]@R
mesh=trimesh.load_mesh(OUT/'plate.stl',process=True)
# Match the first-layer raised bank against a section at the slice mid-plane.
# G-code print placement can differ from the saved 3MF build placement.
lines=trimesh.intersections.mesh_plane(mesh,[0,0,1],[0,0,.1])
polys=list(polygonize([LineString(np.round(line[:,:2],5)) for line in lines]))
assert polys,'First-layer section failed'
section=unary_union(polys)
expected=section.buffer(-.4) # .50 bead/2 + .15 elephant-foot compensation
first=segs[(np.abs(segs[:,4]-.2)<1e-6)&(features==ids['Outer wall'])]
pts=first[:,:4].reshape((-1,2));bounds=np.r_[pts.min(axis=0),pts.max(axis=0)]
eb=np.array(expected.bounds);delta=(bounds[:2]+bounds[2:]-eb[:2]-eb[2:])/2
errors=bounds-eb-np.tile(delta,2)
assert max(abs(errors))<.06,{'observed':bounds.tolist(),'expected':eb.tolist(),'errors':errors.tolist()}
segs[:,[0,2]]-=delta[0];segs[:,[1,3]]-=delta[1]
# Map local phone coordinates into this exact supplied print orientation.
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
pose=trimesh.transformations.translation_matrix((0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
if report.get('phone_pose') is not None:pose=np.array(report['phone_pose'])
local_to_print=np.array(report['assembly_to_print_transform'])@pose
off=local_to_print[:3,3]
inv=np.linalg.inv(local_to_print)
local_lo=np.array([63.6,-4.7,-.05]);local_hi=np.array([69.9,4.7,.95])
corners=np.array([[x,y,z] for x in [local_lo[0],local_hi[0]] for y in [local_lo[1],local_hi[1]] for z in [local_lo[2],local_hi[2]]])
projected=trimesh.transform_points(corners,local_to_print)
core=box(projected[:,0].min(),projected[:,1].min(),projected[:,0].max(),projected[:,1].max())
hits=[]
# A 3D swept-bead envelope supports both print orientations. Use layer midpoint;
# conservative .225 mm isotropic radius covers nominal wall/support bead size.
for q,fi in zip(segs,features):
    if q[4]<projected[:,2].min()-.3 or q[4]>projected[:,2].max()+.3:continue
    if max(q[0],q[2])<core.bounds[0]-.225 or min(q[0],q[2])>core.bounds[2]+.225:continue
    if max(q[1],q[3])<core.bounds[1]-.225 or min(q[1],q[3])>core.bounds[3]+.225:continue
    endpoints=trimesh.transform_points(np.array([[q[0],q[1],q[4]-.08],[q[2],q[3],q[4]-.08]]),inv)
    start,end=endpoints;dv=end-start;lo=local_lo-.225;hi=local_hi+.225;t0,t1=0.,1.
    for j in range(3):
        if abs(dv[j])<1e-10:
            if start[j]<lo[j] or start[j]>hi[j]:t0,t1=1.,0.;break
        else:
            a0,a1=sorted([(lo[j]-start[j])/dv[j],(hi[j]-start[j])/dv[j]])
            t0=max(t0,a0);t1=min(t1,a1)
    if t0<=t1:hits.append({'segment':q.tolist(),'feature':list(ids)[fi]})
check={'status':'Offline printed-air-core and support-layout review; not a physical pass',
       'gcode_sha256':report['gcode_sha256'],'plate_sha256':report['plate_sha256'],
       'gcode_xy_origin_mm':(R@delta).tolist(),'saved_z_rotation_degrees':math.degrees(math.atan2(R[1,0],R[0,0])),
       'all_printing_path_xy_bounds_mm':raw_bounds.tolist(),'printing_paths_within_bed_and_clear_of_excluded_corner':True,
       'first_layer_registration_max_error_mm':float(max(abs(errors))),
       'orientation':args.orientation,'local_phone_to_print_transform':local_to_print.tolist(),'extrusion_filament_mm_by_feature':dict(stats),
       'air_core_obstructing_paths':hits,'air_core_pass':not hits,
       'support_removal':'Open underside and screen aperture provide access; actual breakaway effort and surface marks remain prototype observations',
       'limits':['First layer uses the slicer mid-plane and nominal bead/elephant-foot offsets',
                 'Air-core screening leaves boundary allowance and does not prove acoustic performance',
                 'Support layer images are sampled; manual removal remains required before inserting hardware']}
(OUT/'toolpath-review.json').write_text(json.dumps(check,indent=2)+'\n')
if args.revision=='v1':(BASE/'toolpath-review.json').write_text(json.dumps(check,indent=2)+'\n')
assert not hits,hits[:5]
layers=np.unique(segs[:,4]);targets=[float(layers[np.argmin(abs(layers-v))]) for v in [.2,2.6,30,80]]
support_ids=[v for k,v in ids.items() if 'support' in k.lower()]
is_support=np.isin(features,support_ids)
support_layers=np.unique(segs[is_support,4])
im=Image.new('RGB',(1800,1300),'#f3f0e9');d=ImageDraw.Draw(im)
font=lambda n:ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',n)
d.text((35,20),'Full River Stone / '+args.orientation+' / actual extrusion paths',font=font(34),fill='#263833')
for i,z in enumerate(targets):
    ox=35+(i%2)*900;oy=100+(i//2)*555
    sz=float(support_layers[np.argmin(abs(support_layers-z))])
    d.text((ox,oy),f'Part Z {z:.2f} / nearest support Z {sz:.2f} mm',font=font(25),fill='#263833')
    xy=lambda x,y:(ox+425+x*3.5,oy+280-y*2.7)
    selected=((np.abs(segs[:,4]-z)<1e-6)&~is_support)|((np.abs(segs[:,4]-sz)<1e-6)&is_support)
    for q,fi in zip(segs[selected],features[selected]):
        name=list(ids)[fi];color='#b0844b' if 'support' in name.lower() else '#247b74'
        d.line([xy(q[0],q[1]),xy(q[2],q[3])],fill=color,width=1)
    if i==1:
        x0,y0,x1,y1=core.bounds;d.rectangle([xy(x0,y1),xy(x1,y0)],outline='#2278c2',width=2)
d.text((35,1245),'Teal: shell. Ochre: removable supports. Blue: checked microphone air core. Clear all support before assembly.',font=font(23),fill='#263833')
im.save(OUT/'support-and-layer-review.png')
if args.revision=='v1':im.save(BASE/'support-and-layer-review.png')
# Sparse real support paths for an actual-geometry render, not invented support volumes.
select=np.isin(features,support_ids)&np.isin(np.round(segs[:,4],4),np.round(layers[::8],4))
np.savez_compressed(WORK/'support-lines.npz',lines=segs[select])
print(json.dumps({k:v for k,v in check.items() if k!='extrusion_filament_mm_by_feature'},indent=2))
