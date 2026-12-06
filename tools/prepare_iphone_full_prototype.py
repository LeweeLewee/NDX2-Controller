"""Prepare and slice the full approved River Stone prototype, offline only."""
from pathlib import Path
import argparse,hashlib,json,math,shutil,subprocess,sys,zipfile
import xml.etree.ElementTree as ET

p=argparse.ArgumentParser();p.add_argument('--orientation',choices=['front-down','base-down','parts'],required=True);p.add_argument('--revision',choices=['v1','v2','v3'],default='v1');a=p.parse_args()
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import trimesh,numpy as np
BASE=ROOT/'docs/hardware/river-stone/iphone-mount'
SOURCE=BASE/({'v1':'shell-study-v3','v2':'shell-study-v4','v3':'shell-study-v5'}[a.revision])
OUT=BASE/('full-prototype-'+a.revision)/a.orientation;OUT.mkdir(parents=True,exist_ok=True)
WORK=ROOT/'local'/('iphone-full-prototype-'+a.revision if a.revision!='v1' else 'iphone-full-prototype')/a.orientation;WORK.mkdir(parents=True,exist_ok=True)
PROFILES=ROOT/'docs/hardware/river-stone/slice-v1'
T=np.eye(4)
source_hashes={}
if a.orientation=='parts':
    meshes=[]
    for name,x in [('cover',0),('keeper--35-print',-109),('keeper-0-print',109)]:
        path=SOURCE/(name+'.stl');m=trimesh.load_mesh(path,process=True)
        source_hashes[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
        # Keeper print meshes retain their assembly X station; centre each part.
        m.apply_translation((-m.bounds[:,0].mean()+x,-m.bounds[:,1].mean(),-m.bounds[0,2]))
        assert m.is_volume
        m.export(OUT/(name+'-print.stl'));meshes.append(m)
    m=trimesh.util.concatenate(meshes)
else:
    path=SOURCE/'shell.stl';m=trimesh.load_mesh(path,process=True)
    source_hashes[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
    if a.orientation=='front-down':
        s,c=math.sin(math.radians(50)),math.cos(math.radians(50))
        pose=trimesh.transformations.translation_matrix((0,-55+37.85*c-1.6*s,36+37.85*s+1.6*c)) @ trimesh.transformations.rotation_matrix(math.radians(50),(1,0,0)) @ trimesh.transformations.rotation_matrix(math.pi,(0,1,0))
        if a.revision=='v3':pose=np.array(json.loads((SOURCE/'validation.json').read_text())['phone_pose'])
        T=np.linalg.inv(pose);m.apply_transform(T)
    if a.revision=='v3' and a.orientation=='base-down':
        T=trimesh.transformations.rotation_matrix(math.radians(45),(0,0,1));m.apply_transform(T)
    shift=np.array([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
    m.apply_translation(shift);T=trimesh.transformations.translation_matrix(shift)@T
    assert m.is_volume and len(m.split())==1
m.export(OUT/'plate.stl')
roundtrip=trimesh.load_mesh(OUT/'plate.stl',process=True)
encoding='binary'
if not roundtrip.is_volume and a.revision in ('v2','v3'):
    m.export(OUT/'plate.stl',file_type='stl_ascii');roundtrip=trimesh.load_mesh(OUT/'plate.stl',process=True);encoding='ASCII'
assert roundtrip.is_volume
process=json.loads((PROFILES/'process.json').read_text())
process.update(name='River Stone full prototype '+a.orientation,layer_height='0.16',initial_layer_print_height='0.2',
               enable_support='0' if a.orientation=='parts' else '1',support_type='normal(auto)',support_style='grid',
               support_on_build_plate_only='0',support_top_z_distance='0.2',support_interface_top_layers='3',
               support_interface_spacing='0.25',brim_type='outer_only',brim_width='5',enable_prime_tower='0',
               enable_arc_fitting='0',outer_wall_speed=['80','80'])
(OUT/'process.json').write_text(json.dumps(process,indent=2)+'\n',encoding='utf-8',newline='\n')
args=[str(WS/'output/river-stone-slicer/orca/orca-slicer.exe'),str(OUT/'plate.stl'),'--load-settings',
      str(OUT/'process.json')+';'+str(PROFILES/'machine.json'),'--load-filaments',str(PROFILES/'filament.json'),
      '--arrange','1','--slice','0','--export-3mf','reference.3mf','--outputdir',str(WORK),'--datadir',str(WORK/'config')]
with (WORK/'slice.log').open('w') as f:
    result=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
assert result.returncode==0,(WORK/'slice.log').read_text(errors='replace')[-2500:]
blocker=None
if a.revision in ('v2','v3') and a.orientation=='base-down':
    from iphone_mic_support_blocker import add_blocker
    phone_pose=np.array(json.loads((SOURCE/'validation.json').read_text())['phone_pose']) if a.revision=='v3' else None
    blocker=add_blocker(WORK/'reference.3mf',WORK/'input-with-mic-blocker.3mf',T,phone_pose=phone_pose)
    args[1]=str(WORK/'input-with-mic-blocker.3mf')
    with (WORK/'slice-with-blocker.log').open('w') as f:
        result=subprocess.run(args,stdout=f,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    assert result.returncode==0,(WORK/'slice-with-blocker.log').read_text(errors='replace')[-2500:]
gcode=WORK/'plate_1.gcode';assert gcode.exists()
shutil.copy2(WORK/'reference.3mf',OUT/'reference.3mf')
report={'status':'offline full-prototype preparation; no physical print','microphone_support_blocker':blocker,'orientation':a.orientation,'stl_encoding':encoding,
        'phone_pose':json.loads((SOURCE/'validation.json').read_text()).get('phone_pose') if a.revision=='v3' else None,'source_sha256':source_hashes,'plate_sha256':hashlib.sha256((OUT/'plate.stl').read_bytes()).hexdigest(),
        'gcode_sha256':hashlib.sha256(gcode.read_bytes()).hexdigest(),
        'bounds_mm':roundtrip.bounds.tolist(),'size_mm':roundtrip.extents.tolist(),'single_solid_components':len(roundtrip.split()),
        'assembly_to_print_transform':T.tolist() if a.orientation!='parts' else None,
        'process':{'layer_height_mm':.16,'first_layer_mm':.2,'walls':3,'infill_percent':15,'support':'none' if a.orientation=='parts' else 'normal automatic, including internal'},
        'profile_sha256':{str(f.relative_to(ROOT)).replace('\\','/'):hashlib.sha256(f.read_bytes()).hexdigest() for f in [OUT/'process.json',PROFILES/'machine.json',PROFILES/'filament.json']},
        'summary':[q for q in gcode.read_text().splitlines() if q.startswith(('; model printing time:','; filament used [','; total layer number:','; max_z_height:'))]}
with zipfile.ZipFile(WORK/'reference.3mf') as z:
    info=ET.fromstring(z.read('Metadata/slice_info.config'))
    report['embedded_warnings']=[dict(q.attrib) for q in info.findall('.//warning')]
    report['plate_metadata']={q.get('key'):q.get('value') for q in info.findall('.//plate/metadata')}
assert report['plate_metadata']['outside']=='false'
(OUT/'slice-result.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,indent=2),flush=True)
