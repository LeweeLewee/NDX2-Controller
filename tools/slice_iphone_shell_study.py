"""Offline shell orientation study. Not a print release; never contacts hardware."""
import sys,json,subprocess,hashlib,zipfile,math
import xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1];ws=root.parents[1]
sys.path.insert(0,str(ws/'output/crescent-mockup-v1/.deps'))
import trimesh,numpy as np
out=root/'docs/hardware/river-stone/iphone-mount/shell-study-v2'
profiles=root/'docs/hardware/river-stone/slice-v1';work=root/'local/iphone-shell-v2-slice';work.mkdir(exist_ok=True)
s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
T=trimesh.transformations.translation_matrix((0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
m=trimesh.load_mesh(out/'shell.stl');m.apply_transform(np.linalg.inv(T));m.apply_translation((0,0,-m.bounds[0,2]));assert m.is_volume
m.export(work/'shell-front-down.stl')
process=json.loads((profiles/'process.json').read_text());process.update({'enable_support':'1','support_type':'normal(auto)','support_on_build_plate_only':'0','enable_prime_tower':'0'})
(work/'process.json').write_text(json.dumps(process,indent=2))
args=[str(ws/'output/river-stone-slicer/orca/orca-slicer.exe'),str(work/'shell-front-down.stl'),'--load-settings',str(work/'process.json')+';'+str(profiles/'machine.json'),'--load-filaments',str(profiles/'filament.json'),'--arrange','1','--slice','0','--export-3mf','shell-study.3mf','--outputdir',str(work),'--datadir',str(work/'config')]
with (work/'slice.log').open('w') as f:r=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
assert r.returncode==0,(work/'slice.log').read_text(errors='replace')[-3000:]
g=work/'plate_1.gcode';assert g.exists()
report={'status':'offline orientation/support study only; NOT released for printing','orientation':'screen facet down','print_bounds_mm':m.extents.tolist(),'input_shell_sha256':hashlib.sha256((out/'shell.stl').read_bytes()).hexdigest(),'gcode_sha256':hashlib.sha256(g.read_bytes()).hexdigest(),'process':{'layer_height_mm':.2,'walls':3,'support':'normal automatic, including internal supports'},'summary':[q for q in g.read_text().splitlines() if q.startswith(('; model printing time:','; filament used [','; total layer number:','; max_z_height:'))],'warnings':[q for q in (work/'slice.log').read_text(errors='replace').splitlines() if 'warning' in q.lower()]}
with zipfile.ZipFile(work/'shell-study.3mf') as z:
    info=ET.fromstring(z.read('Metadata/slice_info.config'));report['embedded_warnings']=[dict(q.attrib) for q in info.findall('.//warning')];report['plate_metadata']={q.get('key'):q.get('value') for q in info.findall('.//plate/metadata')}
report['limits']=['Support removal and actual surface quality unproven','Study G-code and 3MF retained locally, not issued as print files','Retention pressure and closed enclosure acoustics need physical trials']
(out/'slice-study.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
