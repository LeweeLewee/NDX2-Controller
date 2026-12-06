"""Offline supported exterior-face trial. No connection to a printer."""
import sys,json,subprocess,shutil,hashlib,zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]; ws=root.parents[1]
sys.path.insert(0,str(ws/'output/crescent-mockup-v1/.deps'))
import trimesh
out=root/'docs/hardware/river-stone/iphone-mount/shoreline-trial-v1'
source=root/'docs/hardware/river-stone/slice-v1'
work=root/'local/iphone-shoreline-slice';work.mkdir(parents=True,exist_ok=True)
process=json.loads((source/'process.json').read_text())
process.update(name='Shoreline acoustic trial P1S 0.10',layer_height='0.1',
               initial_layer_print_height='0.2',enable_support='1',
               support_type='normal(auto)',support_style='grid',
               support_on_build_plate_only='1',support_top_z_distance='0.2',
               support_interface_top_layers='3',support_interface_spacing='0.25',
               brim_type='outer_only',brim_width='3',enable_arc_fitting='0')
(out/'process.json').write_text(json.dumps(process,indent=2)+'\n')
parts=[]
for name,x in [('shoreline-frame-print',0),('keeper-bar',-95),('keeper-bar',95)]:
    m=trimesh.load_mesh(out/(name+'.stl'));m.apply_translation((x,0,0));parts.append(m)
trimesh.util.concatenate(parts).export(out/'shoreline-trial-plate.stl')
args=[str(ws/'output/river-stone-slicer/orca/orca-slicer.exe'),str(out/'shoreline-trial-plate.stl'),
      '--load-settings',str(out/'process.json')+';'+str(source/'machine.json'),
      '--load-filaments',str(source/'filament.json'),'--arrange','1','--slice','0',
      '--export-3mf','shoreline-trial.3mf','--outputdir',str(work),'--datadir',str(work/'config')]
with (work/'slice.log').open('w') as f:
    result=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
assert result.returncode==0,(work/'slice.log').read_text(errors='replace')[-3000:]
gcode=work/'plate_1.gcode'; assert gcode.exists()
shutil.copy2(work/'shoreline-trial.3mf',out/'shoreline-trial.3mf')
report={'status':'offline trial slice, not printed','input_sha256':hashlib.sha256((out/'shoreline-trial-plate.stl').read_bytes()).hexdigest(),
        'gcode_sha256':hashlib.sha256(gcode.read_bytes()).hexdigest(),
        'profile_sha256':{str(f.relative_to(root)):hashlib.sha256(f.read_bytes()).hexdigest() for f in [out/'process.json',source/'machine.json',source/'filament.json']},
        'summary':[q for q in gcode.read_text().splitlines() if q.startswith(('; model printing time:','; filament used [','; total layer number:','; max_z_height:'))]}
with zipfile.ZipFile(work/'shoreline-trial.3mf') as z:
    info=ET.fromstring(z.read('Metadata/slice_info.config'))
    report['embedded_warnings']=[dict(q.attrib) for q in info.findall('.//warning')]
    report['plate_metadata']={q.get('key'):q.get('value') for q in info.findall('.//plate/metadata')}
(out/'slice-result.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
