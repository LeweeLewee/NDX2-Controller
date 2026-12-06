"""Implement approved v6 shoreline as a separate trial and shell revision.

Screen contract x-right/y-down maps to fit CAD (-x,-y,z). Front is z=0;
glass is z=1.2; positive z points into the phone. Never rewrite v2 assets.
"""
from pathlib import Path
import argparse, hashlib, json, math, shutil, sys

p = argparse.ArgumentParser()
p.add_argument('--deps', required=True)
a = p.parse_args()
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, a.deps)
sys.path.insert(0, str(ROOT.parents[1]/'output/crescent-mockup-v1/.deps'))
import cadquery as cq
import numpy as np
import trimesh
from iphone_mesh_ops import boolean, simplify

BASE = ROOT/'docs/hardware/river-stone/iphone-mount'
OUT = BASE/'shoreline-trial-v1'
SHELL = BASE/'shell-study-v3'
OUT.mkdir(exist_ok=True)
SHELL.mkdir(exist_ok=True)
contract_path = BASE/'shoreline-concepts-v6/boundary-contract.json'
contract = json.loads(contract_path.read_text(encoding='utf-8'))
curves = np.array(contract['concepts']['B']['cubic_beziers_mm'])
prior = np.array(json.loads((BASE/'shoreline-concepts-v5/boundary-contract.json').read_text())['concepts']['B']['cubic_beziers_mm'])
assert np.array_equal(curves[:8], prior[:8])

def mesh(shape):
    v, f = shape.tessellate(.008, .06)
    result = trimesh.Trimesh(vertices=[[q.x,q.y,q.z] for q in v], faces=f, process=True)
    assert result.is_volume
    return result

def block(lo, hi):
    lo, hi = np.array(lo), np.array(hi)
    m = trimesh.creation.box(hi-lo)
    m.apply_translation((lo+hi)/2)
    return m

def cut(m, tool): return boolean(m, tool, 'difference')
def union(m, tool): return boolean(m, tool, 'union')
def intersection(m, tool): return boolean(m, tool, 'intersection')
def volume(m): return abs(float(m.volume)) if len(m.faces) else 0.

# True cubic B-spline/Bezier wire, not a hand-traced replacement of the contour.
edges = [cq.Edge.makeBezier([cq.Vector(-x,-y,-4) for x,y in q]) for q in curves]
wire = cq.Wire.assembleEdges(edges)
cutter_cad = cq.Solid.extrudeLinear(wire, [], cq.Vector(0,0,8))
cq.exporters.export(cutter_cad, str(OUT/'aperture-tool.step'))
step_path=OUT/'aperture-tool.step'
step_path.write_text('\n'.join(line.rstrip() for line in step_path.read_text().splitlines())+'\n')
cutter = mesh(cutter_cad)
# 0.3 mm overlap onto the original aperture border gives a robust union.
blank = cq.Workplane('XY').rect(139.5,64.3).extrude(1.2).edges('|Z').fillet(6.8).val()
infill = cut(mesh(blank), cutter)

# Smoothstep plateau covers the duct with a full 1.2 mm roof. A sampled height
# field blends the 1.5 mm rise to zero; maximum grid pitch 0.25 mm.
xs = np.linspace(58,80,89)
ys = np.linspace(-18,18,145)
def ramp(v, lo, plateau_lo, plateau_hi, hi):
    t = np.minimum((v-lo)/(plateau_lo-lo), (hi-v)/(hi-plateau_hi))
    t = np.clip(t,0,1)
    return t*t*(3-2*t)
xx,yy = np.meshgrid(xs,ys)
rise = 1.5*ramp(xx,58,62,71.7,80)*ramp(yy,-18,-6.5,6.5,18)
top = np.column_stack([xx.ravel(),yy.ravel(),-rise.ravel()])
bottom = top.copy(); bottom[:,2] = .1
verts = np.vstack([top,bottom]); n = len(top); faces = []
nx,ny = len(xs),len(ys)
for j in range(ny-1):
    for i in range(nx-1):
        k=j*nx+i
        faces += [[k,k+nx+1,k+1],[k,k+nx,k+nx+1],
                  [k+n,k+1+n,k+nx+1+n],[k+n,k+nx+1+n,k+nx+n]]
boundary = list(range(nx))+[j*nx+nx-1 for j in range(1,ny)]+list(range(n-2,n-nx-1,-1))+[j*nx for j in range(ny-2,0,-1)]
for k,l in zip(boundary,boundary[1:]+boundary[:1]):
    faces += [[k,l,l+n],[k,l+n,k+n]]
raised = trimesh.Trimesh(vertices=verts,faces=faces,process=True)
raised.fix_normals(); assert raised.is_volume
raised = cut(raised,cutter)
added = union(infill,raised)
# Clear underside pocket: glass z1.2; ceiling z-0.3. Slight exit overshoot.
duct = block([63.3,-5,-.3],[70.2,5,1.201])
added = cut(added,duct)

sources = [BASE/'sample-v3r1/snug-frame-0p20-r6p5.stl',BASE/'retainer-trial-v1/retainer-frame.stl']+list((BASE/'shell-study-v2').glob('*.stl'))
source_hashes = {str(f.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in sources}
frame_source = trimesh.load_mesh(BASE/'retainer-trial-v1/retainer-frame.stl',process=True)
# Trial rise stops at the fixture exterior; shell gets the complete smooth blend.
outer_fit = cq.Workplane('XY',origin=(0,0,-4)).rect(157.7,82.5).extrude(8).edges('|Z').fillet(12).val()
trial_added = intersection(added,mesh(outer_fit))
frame = simplify(cut(union(frame_source,trial_added),duct),.001)

s,c = math.sin(math.radians(50)),math.cos(math.radians(50))
T = trimesh.transformations.translation_matrix((0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
def pose(m):
    result=m.copy(); result.apply_transform(T); return result
shell_source=trimesh.load_mesh(BASE/'shell-study-v2/shell.stl',process=True)
# One-micron simplification removes sub-float32 slivers before STL export.
# It can produce tiny volume differences on the old shell; actual phone and
# service-path collision checks remain separate required gates.
shell=simplify(cut(union(shell_source,pose(added)),pose(duct)),.001)

report={'status':'approved direction implemented for physical trial; full shell not released',
        'date':'2026-12-06','source_sha256':source_hashes,
        'boundary_contract_sha256':hashlib.sha256(contract_path.read_bytes()).hexdigest(),
        'spacer_mm':0,'glass_local_z_mm':1.2,'local_rise_mm':1.5,
        'duct_clear_mm':[6.9,10,1.5],'roof_mm':1.2,
        'screen_to_fit_mapping':'(-x,-y,z); front z0, glass z1.2',
        'top_right_bottom_control_points_exactly_v5':True,
        'bezier_tessellation_tolerance_mm':.008,'height_field_pitch_mm':.25,'mesh_simplification_bound_mm':.001,
        'parts':{},'limits':['No new physical fit, retention, notch-angle or acoustic pass',
        'Trial exterior blend clipped at fixture outline; shell receives full blend',
        'Mesh shell revision, not a fused final STEP; exact Bezier cutter supplied',
        'Full shell slicing/support, thermal and closed-assembly acoustics still required']}
for name,m,folder in [('shoreline-frame',frame,OUT),('shell',shell,SHELL)]:
    assert m.is_volume and len(m.split())==1, name
    m.export(folder/(name+'.stl'))
    reread=trimesh.load_mesh(folder/(name+'.stl'),process=True)
    assert reread.is_volume and len(reread.split())==1, name+' export'
    report['parts'][name]={'volume_mm3':float(reread.volume),'bounds_mm':reread.bounds.tolist(),
                         'watertight':bool(reread.is_watertight),'components':len(reread.split())}

# Source frame is face-down as before, but the raised bank now reaches -1.5.
# Print STL translated to Z0; exterior support is required under the flat rim.
print_frame=frame.copy(); print_frame.apply_translation((0,0,1.5))
print_frame.export(OUT/'shoreline-frame-print.stl')
shutil.copy2(BASE/'retainer-trial-v1/keeper-bar.stl',OUT/'keeper-bar.stl')
for name in ['cover.stl','keeper--35.stl','keeper-0.stl','keeper--35-print.stl','keeper-0-print.stl']:
    shutil.copy2(BASE/'shell-study-v2'/name,SHELL/name)

# The full passage must be empty after the Boolean, not just drawn as an overlay.
inner_duct=block([63.301,-4.999,-.299],[70.199,4.999,1.199])
roof=cut(block([63.3,-4.99,-1.499],[70.19,4.99,-.301]),cutter)
report['frame_duct_obstruction_mm3']=volume(intersection(frame,inner_duct))
report['shell_duct_obstruction_mm3']=volume(intersection(shell,pose(inner_duct)))
report['roof_missing_mm3']=volume(cut(roof,frame))
report['frame_added_behind_glass_mm3']=volume(intersection(cut(frame,frame_source),block([-200,-200,1.201],[200,200,100])))
report['shell_added_behind_glass_mm3']=volume(intersection(cut(shell,shell_source),pose(block([-200,-200,1.201],[200,200,200]))))
report['designed_addition_behind_glass_mm3']=volume(intersection(added,block([-200,-200,1.201],[200,200,100])))
print(json.dumps({k:v for k,v in report.items() if k.endswith('_mm3')},indent=2),flush=True)
assert max(report[k] for k in ['frame_duct_obstruction_mm3','shell_duct_obstruction_mm3','roof_missing_mm3','frame_added_behind_glass_mm3','designed_addition_behind_glass_mm3'])<.001
assert source_hashes=={str(f.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in sources}
report['source_assets_unchanged']=True
(OUT/'validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
(SHELL/'shoreline-validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
accepted=json.loads(json.dumps(contract))
accepted['status']='User-approved design direction, 2026-12-06; implemented in trial CAD; physical trial pending'
accepted['acoustic_concept']['status']='Implemented in shoreline-trial-v1 and shell-study-v3; physical acoustic performance unverified'
accepted['limits']=['Nominal Apple reference registration; physical concealment and viewing-angle test pending',
                    'Open trial does not prove final closed-shell acoustic performance',
                    'Software mapping remains identical to v6; no app implementation performed by this CAD work']
accepted['software_rule']=accepted['software_rule'].replace('no implementation until mask selected','coordinate any implementation with the app-build brief; physical review pending')
(OUT/'boundary-contract.json').write_text(json.dumps(accepted,indent=2)+'\n',encoding='utf-8')
added.export(OUT/'local-lip-geometry.stl')
print(json.dumps(report,indent=2),flush=True)
