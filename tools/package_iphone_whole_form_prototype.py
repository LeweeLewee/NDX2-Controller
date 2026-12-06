"""Publish the revised organic exterior only after matching offline checks pass."""
from pathlib import Path
import argparse, hashlib, json, shutil, sys
p=argparse.ArgumentParser();p.add_argument('--orientation',choices=['base-down','front-down'],required=True);a=p.parse_args()
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import trimesh
BASE=ROOT/'docs/hardware/river-stone/iphone-mount'
SOURCE=BASE/'full-prototype-v3';SHELL=BASE/'shell-study-v5'
PACK=ROOT/'printing/river-stone-whole-form-prototype-v3'
DELIVERY=WS/'3D Printing/04 - River Stone whole-form prototype'
PACK.mkdir(parents=True,exist_ok=True);DELIVERY.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
organic=json.loads((SHELL/'whole-form-check.json').read_text())
assert organic['source_sha256']==sha(SHELL/'shell.stl') and organic['passed']
assert json.loads((SHELL/'validation.json').read_text())['checks']['concealment_mask_edge_error_mm']<.025
phone=json.loads((SHELL/'phone-collision-check.json').read_text())
assert phone['checked_positions_pass']
assert all(sha(SHELL/(name+'.stl'))==value for name,value in phone['input_sha256'].items())
wall=json.loads((SHELL/'print-audit.json').read_text());assert wall['sha256']==sha(SHELL/'shell.stl')
review=json.loads((SOURCE/a.orientation/'toolpath-review.json').read_text())
assert review['air_core_pass'] and review['printing_paths_within_bed_and_clear_of_excluded_corner']
validation={'status':'Rebuilt organic exterior, prepared for full prototype printing',
            'geometry_changed':True,'spacers_mm':0,'physical_print_completed':False,
            'source_shell_sha256':sha(SHELL/'shell.stl'),'selected_orientation':a.orientation,
            'phone_and_sampled_service_checks_pass':True,'microphone_air_core_path_check_pass':True,'selected_slices':{}}
for name in [a.orientation,'parts']:
    folder=SOURCE/name;r=json.loads((folder/'slice-result.json').read_text())
    assert sha(folder/'plate.stl')==r['plate_sha256']
    assert all(sha(SHELL/f)==h for f,h in r['source_sha256'].items())
    m=trimesh.load_mesh(folder/'plate.stl',process=True)
    assert m.is_volume and len(m.split())==(3 if name=='parts' else 1)
    assert r['plate_metadata']['outside']=='false'
    assert all(sha(ROOT/f)==h for f,h in r['profile_sha256'].items())
    if name==a.orientation:
        assert review['gcode_sha256']==r['gcode_sha256'] and review['plate_sha256']==r['plate_sha256']
        original=trimesh.load_mesh(SHELL/'shell.stl',process=True)
        assert abs(m.volume-original.volume)/original.volume<1e-6
    validation['selected_slices'][name]={'plate_sha256':r['plate_sha256'],'size_mm':r['size_mm'],'summary':r['summary']}
(SOURCE/'prototype-validation.json').write_text(json.dumps(validation,indent=2)+'\n')
files={SOURCE/a.orientation/'plate.stl':'01 - Organic River Stone shell.stl',
       SOURCE/'parts/plate.stl':'02 - Underside cover and two keepers.stl',
       SOURCE/a.orientation/'reference.3mf':'01 - Shell project - includes microphone support blocker.3mf',
       SOURCE/'parts/reference.3mf':'02 - Cover and keepers project.3mf',
       BASE/'whole-form-v5/engineered-form-review.png':'Actual STL - reference and three views.png',
       SOURCE/'prototype-build-guide.png':'Assembly and print orientation.png',
       SOURCE/a.orientation/'support-and-layer-review.png':'Support layer review.png'}
manifest={'purpose':'Whole-body replacement for rejected boxy prototype v2',
          'source_directory':str(SOURCE.relative_to(ROOT)).replace('\\','/'),
          'source_shell_sha256':sha(SHELL/'shell.stl'),'files':{}}
for source,name in files.items():
    shutil.copy2(source,PACK/name)
    manifest['files'][name]={'source':str(source.relative_to(ROOT)).replace('\\','/'),'sha256':sha(PACK/name)}
assert (PACK/'START HERE.md').exists(),'Write the current orientation-specific assembly guide before publishing'
guide=PACK/'START HERE.md'
guide.write_text(guide.read_text(encoding='utf-8-sig'),encoding='utf-8',newline='\n')
manifest['files']['START HERE.md']={'sha256':sha(PACK/'START HERE.md')}
(PACK/'file-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
for f in PACK.iterdir():
    if f.is_file():
        shutil.copy2(f,DELIVERY/f.name);assert sha(f)==sha(DELIVERY/f.name)
(WS/'3D Printing/START HERE.md').write_text('# Current print: River Stone whole-form prototype v3\n\nOpen [04 - River Stone whole-form prototype / START HERE](04%20-%20River%20Stone%20whole-form%20prototype/START%20HERE.md). This is the rebuilt oval body, with its new underside cover.\n\nFolders 02 and 03 are withdrawn. Folder 01 is a skipped historical trial. Use the complete 04 package at 100% scale.\n',encoding='utf-8')
print(json.dumps({'delivered_to':str(DELIVERY),'files':len(manifest['files']),'checks':'passed'},indent=2))
