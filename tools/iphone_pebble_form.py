"""Whole-body analytic pebble studies. No reuse of the rejected boxy envelope."""
from pathlib import Path
import sys,json,math,argparse
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import numpy as np,trimesh,shapely
from shapely.geometry import Polygon
from manifold3d import CrossSection
from iphone_mesh_ops import mesh,boolean,simplify
BASE=ROOT/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'whole-form-v5';OUT.mkdir(exist_ok=True)

def phone_pose(bottom=22,angle=50,rear=16):
    s,c=math.sin(math.radians(angle)),math.cos(math.radians(angle))
    return trimesh.transformations.translation_matrix((0,rear-55+37.85*c-1.6*s,bottom+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(angle),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))

def curves_points():
    curves=-np.array(json.loads((BASE/'shoreline-concepts-v6/boundary-contract.json').read_text())['concepts']['B']['cubic_beziers_mm'])
    t=np.linspace(0,1,151)[:-1,None]
    return np.concatenate([(1-t)**3*q[0]+3*(1-t)**2*t*q[1]+3*(1-t)*t*t*q[2]+t**3*q[3] for q in curves])

def envelope(p):
    h=p['height'];mid=p['widest_height'];rz=h-mid;nr,nt=200,480
    theta=np.linspace(math.asin(-mid/rz),math.pi/2,nr+1)[:-1]
    phi=np.linspace(0,2*math.pi,nt,endpoint=False)
    z=np.maximum(mid+rz*np.sin(theta),0);power=np.where(z<mid,p['lower_vertical_power'],p['vertical_power']);f=np.maximum(1-np.abs(np.sin(theta))**power,0)**(1/power)
    cx=-7*(z/h)**1.5;cy=16-8*(z/h)**1.2
    xx=cx[:,None]+p['width']/2*f[:,None]*np.cos(phi)
    yy=cy[:,None]+p['depth']/2*f[:,None]*np.sin(phi)
    zz=np.broadcast_to(z[:,None],xx.shape).copy()-4*(xx/(p['width']/2))*(z[:,None]/h)**2
    v=np.c_[xx.ravel(),yy.ravel(),zz.ravel()]
    # One apex, no flat crown cap. Only the hidden table contact is planar.
    v=np.r_[v,[[-7,8,h+4*7/(p['width']/2)],[0,16,0]]]
    i=(np.arange(nr-1)[:,None]*nt+np.arange(nt)[None,:]).ravel();j=(i//nt)*nt+(i+1)%nt;k=i+nt;l=j+nt
    faces=np.r_[np.c_[i,j,k],np.c_[j,l,k],np.c_[(nr-1)*nt+np.arange(nt),(nr-1)*nt+(np.arange(nt)+1)%nt,np.full(nt,nr*nt)],np.c_[np.arange(nt),(np.arange(nt)+1)%nt,np.full(nt,nr*nt+1)]]
    m=trimesh.Trimesh(vertices=v,faces=faces,process=True);m.fix_normals();assert m.is_volume
    T=phone_pose(p['phone_bottom'],rear=p['phone_rear']);m.apply_transform(np.linalg.inv(T))
    original=m.copy();back_min=float(m.vertices[m.vertex_normals[:,2]>.01,2].min())
    # Only the outward front hemisphere is sculpted; rear vertices stay fixed.
    front=(m.vertices[:,2]<0)&(m.vertex_normals[:,2]<0);xy=m.vertices[front,:2];d=shapely.distance(shapely.points(xy),Polygon(curves_points()))
    def ramp(v,lo,pl,ph,hi):
        q=np.clip(np.minimum((v-lo)/(pl-lo),(hi-v)/(hi-ph)),0,1);return q*q*(3-2*q)
    rise=1.5*ramp(xy[:,0],58,62,71.7,80)*ramp(xy[:,1],-18,-6.5,6.5,18)
    target=p['lip_z']-p['front_sqrt_coefficient']*np.sqrt(d)-rise
    old=m.vertices[front,2];blend=np.maximum(p['front_blend_mm']-np.abs(old-target),0)**2/(4*p['front_blend_mm'])
    m.vertices[front,2]=np.maximum(old,target)+blend
    assert m.is_volume
    m.apply_transform(T);original.apply_transform(T)
    # A minuscule floor trim avoids nearly coplanar cap edges after transforms.
    floor=trimesh.creation.box([600,600,400.002]);floor.apply_translation([0,0,-199.999])
    m=simplify(boolean(m,floor,'difference'),.006)
    return m,original,back_min

def build_studies():
    settings=[('J',228,164,98,31,3.0)]
    reports=[]
    for name,w,d,h,mid,n in settings:
        p=dict(name=name,width=w,depth=d,height=h,widest_height=mid,vertical_power=n,phone_bottom=22,front_sqrt_coefficient=3.1,lip_z=-.8,front_blend_mm=8,lower_vertical_power=2.,phone_rear=16)
        print('Building whole form '+name,flush=True)
        m,raw,bmin=envelope(p);folder=OUT/name;folder.mkdir(exist_ok=True)
        # Preserve double precision source for subsequent engineering operations.
        np.savez_compressed(folder/'outer-source.npz',vertices=m.vertices,faces=m.faces)
        np.savez_compressed(folder/'uncut-source.npz',vertices=raw.vertices,faces=raw.faces)
        p['phone_pose']=phone_pose(p['phone_bottom'],rear=p['phone_rear']).tolist();p['bank_center']=[0,28,22];p['rear_surface_minimum_phone_z']=bmin
        tool=mesh(CrossSection([curves_points()]).extrude(112));tool.apply_translation([0,0,-100]);tool.apply_transform(np.array(p['phone_pose']))
        preview=simplify(boolean(m,tool,'difference'),.006);preview.export(folder/'form-preview.stl')
        reread=trimesh.load_mesh(folder/'form-preview.stl');p['preview_watertight']=bool(reread.is_volume);p['bounds']=reread.bounds.tolist()
        angles=[]
        for angle in range(0,91):
            r=trimesh.transformations.rotation_matrix(math.radians(angle),(0,0,1));xy=trimesh.transform_points(m.vertices,r)[:,:2];extent=np.ptp(xy,axis=0)
            angles.append((float(max(extent)),angle,extent.tolist()))
        best=min(angles);p['best_xy_rotation_deg']=best[1];p['body_xy_extent_at_best_rotation_mm']=best[2]
        p['body_plus_5mm_brim_xy_mm']=(np.array(best[2])+10).tolist()
        (folder/'form-parameters.json').write_text(json.dumps(p,indent=2)+'\n',encoding='utf-8');reports.append(p)
        print(name,p['preview_watertight'],p['bounds'],p['best_xy_rotation_deg'],flush=True)
    (OUT/'study-index.json').write_text(json.dumps(reports,indent=2)+'\n')

if __name__=='__main__':build_studies()
