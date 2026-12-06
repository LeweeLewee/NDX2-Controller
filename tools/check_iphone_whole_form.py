"""Verify final whole-body export, acoustic route and preservation evidence."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import numpy as np,trimesh
from iphone_mesh_ops import boolean
BASE=ROOT/'docs/hardware/river-stone/iphone-mount';OUT=BASE/'shell-study-v5'
r=json.loads((OUT/'validation.json').read_text());T=np.array(r['phone_pose'])
m=trimesh.load_mesh(OUT/'shell.stl',process=True);local=m.copy();local.apply_transform(np.linalg.inv(T))
def block(lo,hi):
 lo,hi=np.array(lo),np.array(hi);q=trimesh.creation.box(hi-lo);q.apply_translation((hi+lo)/2);return q
def hit(q):return abs(float(boolean(local,q,'intersection').volume))
checks={
 'duct_core_overlap_mm3':hit(block([63.31,-4.99,-.29],[70.19,4.99,1.19])),
 'connection_to_screen_opening_overlap_mm3':hit(block([55,-4.7,-.25],[70.19,4.7,1.15])),
 'passed_frame_outside_exterior_mm3':r['passed_frame_outside_exterior_mm3'],
 'front_pocket_band_outside_exterior_mm3':r['front_pocket_band_outside_exterior_mm3'],
}
for k in ['bank_shell_overlap','plug_shell_overlap','cable_turn_shell_overlap','bank_front_port_shell_overlap','cover_shell_overlap','camera_shell_overlap']:
 checks[k]=r['checks'][k]
report={'source_sha256':hashlib.sha256((OUT/'shell.stl').read_bytes()).hexdigest(),'checks':checks,
 'passed':all(v<.001 for v in checks.values()),'tolerance_mm3':.001,
 'meaning':'Geometric evidence only. Acoustic response, physical assembly and finish remain untested.'}
(OUT/'whole-form-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2));assert report['passed']
