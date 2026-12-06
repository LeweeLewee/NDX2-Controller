"""Rebuild the front from the uncut pebble envelope, retaining v3 internals.

The rejected planar facet is replaced by a rounded distance-field surface.
This changes real mesh geometry, not render normals or an appearance overlay.
"""
from pathlib import Path
import argparse,hashlib,json,math,shutil,sys
p=argparse.ArgumentParser();p.add_argument('--deps',required=True);p.add_argument('--depth',type=float,default=10);a=p.parse_args()
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,a.deps);sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import cadquery as cq
import numpy as np,trimesh,shapely
from shapely.geometry import Polygon
from iphone_mesh_ops import boolean,simplify
BASE=ROOT/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'shell-study-v4';OUT.mkdir(exist_ok=True)
def log(s):print(s,flush=True)
def block(lo,hi):
    lo,hi=np.array(lo),np.array(hi);m=trimesh.creation.box(hi-lo);m.apply_translation((lo+hi)/2);return m
def cut(a,b):return boolean(a,b,'difference')
def add(a,b):return boolean(a,b,'union')
def vol(m):return abs(float(m.volume)) if len(m.faces) else 0.
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
T=trimesh.transformations.translation_matrix((0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
def posed(m):q=m.copy();q.apply_transform(T);return q
source=BASE/'shell-study-v3/shell.stl';old=trimesh.load_mesh(source,process=True)
old_local=old.copy();old_local.apply_transform(np.linalg.inv(T))
contract=json.loads((BASE/'shoreline-concepts-v6/boundary-contract.json').read_text())
curves=-np.array(contract['concepts']['B']['cubic_beziers_mm'])
t=np.linspace(0,1,501)[:-1,None]
pts=np.concatenate([(1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3] for q in curves])
opening=Polygon(pts)

log('Reading the uncut pebble exterior')
source_step=BASE/'shell-study-v2/outer-loft-source.step'
source_mesh=OUT/'uncut-pebble-source.npz'
if not source_mesh.exists():shutil.copy2(ROOT/'local/iphone-loft-cache/outer-f66f02a31ba9e4c3.npz',source_mesh)
data=np.load(source_mesh)
outer=trimesh.Trimesh(vertices=data['vertices'],faces=data['faces'],process=True)
assert outer.is_volume
outer.apply_transform(np.linalg.inv(T))
original_cut=cut(outer,block([-300,-300,-300],[300,300,.08]))
# Overlap the existing wall rather than leave coincident exterior skins.
# Scaling about the world base origin keeps its Z=0 datum fixed.
original_cut.apply_transform(np.linalg.inv(T)@trimesh.transformations.scale_matrix(.997)@T)
# Build a single-valued front height field and intersect it with the original
# pebble. Do not project both front and back vertices onto the same surface.
cache=ROOT/'local/organic-shell';cache.mkdir(exist_ok=True)
step=.6
xs=np.arange(outer.bounds[0,0]-2,outer.bounds[1,0]+2+step,step)
ys=np.arange(outer.bounds[0,1]-2,outer.bounds[1,1]+2+step,step)
xx,yy=np.meshgrid(xs,ys);xy=np.c_[xx.ravel(),yy.ravel()]
# Exact front-most triangle rasterization avoids unconstrained Delaunay patches
# jumping between the crown, flank and front surfaces.
heights=np.full(xx.shape,np.inf);back_heights=np.full(xx.shape,-np.inf)
for tri in outer.triangles[np.abs(outer.face_normals[:,2])>1e-9]:
    lo=tri[:,:2].min(axis=0);hi=tri[:,:2].max(axis=0)
    ix0,iy0=np.maximum(np.ceil((lo-[xs[0],ys[0]])/step).astype(int),0)
    ix1,iy1=np.minimum(np.floor((hi-[xs[0],ys[0]])/step).astype(int),[len(xs)-1,len(ys)-1])
    if ix0>ix1 or iy0>iy1:continue
    x=xx[iy0:iy1+1,ix0:ix1+1];y=yy[iy0:iy1+1,ix0:ix1+1]
    aa,bb,cc=tri
    den=(bb[1]-cc[1])*(aa[0]-cc[0])+(cc[0]-bb[0])*(aa[1]-cc[1])
    if abs(den)<1e-12:continue
    u=((bb[1]-cc[1])*(x-cc[0])+(cc[0]-bb[0])*(y-cc[1]))/den
    v=((cc[1]-aa[1])*(x-cc[0])+(aa[0]-cc[0])*(y-cc[1]))/den
    inside=(u>=-1e-8)&(v>=-1e-8)&(u+v<=1+1e-8)
    z=u*aa[2]+v*bb[2]+(1-u-v)*cc[2]
    if den<0:
        region=heights[iy0:iy1+1,ix0:ix1+1];region[inside]=np.minimum(region[inside],z[inside])
    else:
        region=back_heights[iy0:iy1+1,ix0:ix1+1];region[inside]=np.maximum(region[inside],z[inside])
front_height=heights.ravel();front_height[~np.isfinite(front_height)]=-300
d=shapely.distance(shapely.points(xy),opening)
rounded=-a.depth*np.sqrt(-np.expm1(-d/12))
def ramp(v,lo,pl,ph,hi):
    q=np.clip(np.minimum((v-lo)/(pl-lo),(hi-v)/(hi-ph)),0,1);return q*q*(3-2*q)
mic_rise=1.5*ramp(xy[:,0],58,62,71.7,80)*ramp(xy[:,1],-18,-6.5,6.5,18)
target=rounded-mic_rise
k=4.
blend=np.maximum(k-np.abs(front_height-target),0)**2/(4*k)
height=np.maximum(front_height,target)+blend
height[front_height==-300]=-300
nx,ny=len(xs),len(ys);n=nx*ny
vertices=np.r_[np.c_[xy,height],np.c_[xy,np.full(n,300.)]]
a0=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None,:]).ravel();b=a0+1;c0=a0+nx;d0=c0+1
faces=np.r_[np.c_[a0,c0,b],np.c_[b,c0,d0],np.c_[a0+n,b+n,c0+n],np.c_[b+n,d0+n,c0+n]]
loop=np.r_[np.arange(nx),np.arange(1,ny)*nx+nx-1,(ny-1)*nx+np.arange(nx-2,-1,-1),np.arange(ny-2,0,-1)*nx]
next_loop=np.roll(loop,-1)
faces=np.r_[faces,np.c_[loop,next_loop,next_loop+n],np.c_[loop,next_loop+n,loop+n]]
field=trimesh.Trimesh(vertices=vertices,faces=faces,process=True);assert field.is_volume
log(f'Intersecting continuous front height field ({len(field.faces)} triangles)')
outer=simplify(boolean(outer,field,'intersection'),.002)
# Regularize only the bulk exterior. The aperture, microphone and seating
# interfaces are cut/preserved afterwards at their original exact coordinates.
from scipy.ndimage import gaussian_filter
import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
log('Rounding the complete exterior surface before restoring precise interfaces')
pitch=step
zs=np.arange(outer.bounds[0,2]-2,outer.bounds[1,2]+2+pitch,pitch)
valid=(front_height.reshape(xx.shape)>-299)&np.isfinite(back_heights)
occupancy=((zs[None,None,:]>=height.reshape(xx.shape)[:,:,None]) & (zs[None,None,:]<=back_heights[:,:,None]) & valid[:,:,None]).astype(np.float32)
occupancy=np.pad(occupancy,4)
filtered=gaussian_filter(occupancy,1./pitch,mode='constant',cval=0.)
origin=np.array([xs[0],ys[0],zs[0]])-4*pitch
im=vtk.vtkImageData();im.SetDimensions(filtered.shape[1],filtered.shape[0],filtered.shape[2]);im.SetSpacing(pitch,pitch,pitch);im.SetOrigin(*origin)
im.GetPointData().SetScalars(numpy_to_vtk(filtered.transpose(2,0,1).ravel(),deep=True))
iso=vtk.vtkFlyingEdges3D();iso.SetInputData(im);iso.SetValue(0,.25);iso.ComputeNormalsOff();iso.Update()
sinc=vtk.vtkWindowedSincPolyDataFilter();sinc.SetInputConnection(iso.GetOutputPort());sinc.SetNumberOfIterations(40);sinc.SetPassBand(.03);sinc.BoundarySmoothingOn();sinc.FeatureEdgeSmoothingOff();sinc.NonManifoldSmoothingOn();sinc.NormalizeCoordinatesOn();sinc.Update()
poly=sinc.GetOutput();verts=vtk_to_numpy(poly.GetPoints().GetData());fac=vtk_to_numpy(poly.GetPolys().GetData()).reshape(-1,4)[:,1:]
outer=trimesh.Trimesh(vertices=verts,faces=fac,process=True);outer.fix_normals();assert outer.is_volume
outer=simplify(outer,.015)
np.savez_compressed(cache/'curved-envelope-debug.npz',vertices=outer.vertices,faces=outer.faces)
log(f'Curved envelope: {len(outer.faces)} triangles')
# Only add the new outer skin ahead of the old cut envelope. All old locating
# surfaces, cavity, bosses, base and cable clearances remain geometrically intact.
skin=cut(outer,original_cut)
# The continuous skin extends around the shoulders; it stays outside the old
# filled pebble behind the face, so it cannot enter the internal hardware bay.
# Exact Bezier aperture retained, with no change in the app boundary.
edges=[cq.Edge.makeBezier([cq.Vector(x,y,-80) for x,y in q]) for q in curves]
wire=cq.Wire.assembleEdges(edges)
tool=cq.Solid.extrudeLinear(wire,[],cq.Vector(0,0,81.201))
v,f=tool.tessellate(.008,.06);aperture=trimesh.Trimesh(vertices=[[p.x,p.y,p.z] for p in v],faces=f,process=True)
skin=cut(skin,aperture)
duct=block([63.3,-5,-.3],[70.2,5,1.201]);skin=cut(skin,duct)
# Sculpting along the inclined front normal can cross the table plane at the
# bottom edge; trim that hidden boundary back to the original base datum.
world_skin=cut(posed(skin),block([-400,-400,-400],[400,400,0]))
skin=world_skin.copy();skin.apply_transform(np.linalg.inv(T))
log('Joining curved exterior to the preserved internal assembly')
shell=simplify(boolean(add(old,world_skin),posed(outer),'intersection'),.002)
shell=simplify(cut(shell,posed(duct)),.005)
np.savez_compressed(cache/'joined-debug.npz',vertices=shell.vertices,faces=shell.faces)
components=sorted(shell.split(),key=lambda q:abs(q.volume),reverse=True)
log(f'Joined shell closed={shell.is_volume}, component volumes={[float(q.volume) for q in components[:12]]}')
discarded=sum(abs(q.volume) for q in components if abs(q.volume)<1e-5)
# Sub-float joining can leave sealed negative-volume sliver pockets between
# the new skin and old face. Fill only tiny enclosed pockets, never open ducts.
def sealed_sliver(q):
    return -.1<q.volume<-1e-5 or (-100<q.volume<0 and q.bounds[0,2]>100)
# Also close the isolated crown seam above Z100, outside every hardware or
# acoustic reservation. This is an enclosed manufacturing void, not an air path.
filled_pockets=[{'volume_mm3':abs(float(q.volume)),'bounds_mm':q.bounds.tolist()} for q in components if sealed_sliver(q)]
shell=trimesh.util.concatenate([q for q in components if abs(q.volume)>=1e-5 and not sealed_sliver(q)])
assert shell.is_volume and len(shell.split())==1
# Remove coincident zero-thickness faces at the hidden table datum only.
shell=simplify(cut(shell,block([-300,-300,-300],[300,300,.001])),.001)
# Validate the binary STL without any post-export repair.
shell.export(OUT/'shell.stl');reload=trimesh.load_mesh(OUT/'shell.stl',process=True)
log(f'Export closed={reload.is_volume}, components={len(reload.split())}')
assert reload.is_volume and len(reload.split())==1
local=reload.copy();local.apply_transform(np.linalg.inv(T))
def flat_area(m):
    mask=(np.abs(m.triangles_center[:,2])<.01)&(m.face_normals[:,2]<-.9999)
    return float(m.area_faces[mask].sum())
before,after=flat_area(old_local),flat_area(local)
assert after<before*.03,(before,after)
air=block([63.301,-4.999,-.299],[70.199,4.999,1.199])
air_hit=vol(boolean(local,air,'intersection'));assert air_hit<.001
designed_back=vol(boolean(skin,block([-79,-41,1.201],[79,41,12]),'intersection'));assert designed_back<.001
for name in ['cover.stl','keeper--35.stl','keeper-0.stl','keeper--35-print.stl','keeper-0-print.stl']:
    shutil.copy2(BASE/'shell-study-v3'/name,OUT/name)
skin.export(cache/'curved-front-skin-local.stl')
report={'status':'Real exterior redesign; visual and full print review in progress',
        'source_shell_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_pebble_step_sha256':hashlib.sha256(source_step.read_bytes()).hexdigest(),
        'output_shell_sha256':hashlib.sha256((OUT/'shell.stl').read_bytes()).hexdigest(),
        'method':'Continuous front height field smoothly blended with the uncut pebble, intersected as a solid; v3 internals retained',
        'front_profile_depth_parameter_mm':a.depth,'skin_overlap_tool_scale':.997,'front_height_field_grid_mm':step,'exterior_regularization':{'voxel_pitch_mm':pitch,'gaussian_sigma_mm':1.,'occupancy_isovalue':.25,'surface_sinc_iterations':40,'surface_sinc_passband':.03,'surface_simplification_mm':.015},'final_mesh_simplification_mm':.005,
        'stl_encoding':'binary; no post-export repair','hidden_base_cleanup_mm':.001,'uncut_source_mesh_sha256':hashlib.sha256(source_mesh.read_bytes()).hexdigest(),
        'discarded_numerical_island_volume_mm3':discarded,
        'filled_sealed_join_sliver_pockets':filled_pockets,
        'front_flat_area_before_mm2':before,'front_flat_area_after_mm2':after,'flat_front_area_reduction_percent':100*(1-after/before),
        'bounds_mm':reload.bounds.tolist(),'volume_mm3':float(reload.volume),'watertight':bool(reload.is_watertight),'solids':len(reload.split()),
        'microphone_core_obstruction_mm3':air_hit,'new_skin_inside_phone_seat_region_mm3':designed_back,
        'opening_beziers_unchanged':True,'zero_spacers':True,
        'limits':['A concept image is not dimensional surface data; this is a fresh CAD interpretation of its continuous curved banks',
                  'No flat shading trick or displacement-only render; exported STL contains the new surface',
                  'Collision, wall and slicing checks must be rerun for the revised exterior']}
(OUT/'organic-surface-validation.json').write_text(json.dumps(report,indent=2)+'\n')
log(json.dumps(report,indent=2))
