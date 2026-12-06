"""Validate and publish the full prototype; preserve but retire the small trial."""
from pathlib import Path
import hashlib,json,shutil,sys
ROOT=Path(__file__).resolve().parents[1];WS=ROOT.parents[1]
sys.path.insert(0,str(WS/'output/crescent-mockup-v1/.deps'))
import trimesh
BASE=ROOT/'docs/hardware/river-stone/iphone-mount'
SOURCE=BASE/'full-prototype-v1';SHELL=BASE/'shell-study-v3'
PACK=ROOT/'printing/full-river-stone-prototype-v1'
DELIVERY=WS/'3D Printing/02 - Full River Stone prototype'
PACK.mkdir(parents=True,exist_ok=True);DELIVERY.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
phone=json.loads((SHELL/'phone-collision-check.json').read_text())
assert phone['checked_positions_pass']
assert all(sha(SHELL/(name+'.stl'))==value for name,value in phone['input_sha256'].items())
wall=json.loads((SHELL/'print-audit.json').read_text());assert wall['sha256']==sha(SHELL/'shell.stl')
review=json.loads((SOURCE/'toolpath-review.json').read_text());assert review['air_core_pass'] and review['printing_paths_within_bed_and_clear_of_excluded_corner']
validation={'status':'Ready for user-authorized full prototype print; no preliminary trial required',
            'geometry_changed':False,'spacers_mm':0,'physical_print_completed':False,
            'phone_and_sampled_service_checks_pass':True,'source_shell_sha256':sha(SHELL/'shell.stl'),
            'microphone_air_core_path_check_pass':True,'selected_slices':{}}
for name in ['front-down','parts']:
    folder=SOURCE/name;r=json.loads((folder/'slice-result.json').read_text())
    assert sha(folder/'plate.stl')==r['plate_sha256']
    assert all(sha(SHELL/f)==h for f,h in r['source_sha256'].items())
    m=trimesh.load_mesh(folder/'plate.stl',process=True)
    assert m.is_volume and len(m.split())==(1 if name=='front-down' else 3)
    assert r['plate_metadata']['outside']=='false'
    assert all(sha(ROOT/f)==h for f,h in r['profile_sha256'].items())
    if name=='front-down':
        assert review['gcode_sha256']==r['gcode_sha256'] and review['plate_sha256']==r['plate_sha256']
        original=trimesh.load_mesh(SHELL/'shell.stl',process=True)
        assert abs(m.volume-original.volume)/original.volume<1e-6
    validation['selected_slices'][name]={'plate_sha256':r['plate_sha256'],'size_mm':r['size_mm'],'summary':r['summary']}
(SOURCE/'prototype-validation.json').write_text(json.dumps(validation,indent=2)+'\n')
files={
    'front-down/plate.stl':'01 - Full River Stone shell.stl',
    'parts/plate.stl':'02 - Underside cover and two keepers.stl',
    'front-down/reference.3mf':'REFERENCE 01 - Shell - select filament and reslice.3mf',
    'parts/reference.3mf':'REFERENCE 02 - Cover and keepers - select filament and reslice.3mf',
    'prototype-build-guide.png':'Assembly and print orientation.png',
    'support-and-layer-review.png':'Support layer review.png',
}
manifest={'purpose':'Full River Stone prototype; separate alignment/retainer trial skipped by user',
          'source_directory':str(SOURCE.relative_to(ROOT)).replace('\\','/'),'source_shell_sha256':sha(SHELL/'shell.stl'),'files':{}}
for source,name in files.items():
    shutil.copy2(SOURCE/source,PACK/name)
    manifest['files'][name]={'source':source,'sha256':sha(PACK/name)}
(PACK/'file-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
for f in PACK.iterdir():
    if f.is_file():
        shutil.copy2(f,DELIVERY/f.name);assert sha(f)==sha(DELIVERY/f.name)
index=WS/'3D Printing/START HERE.md'
index.write_text('# Current print: full River Stone prototype\n\nOpen [02 - Full River Stone prototype / START HERE](02%20-%20Full%20River%20Stone%20prototype/START%20HERE.md). Print its two plates, then assemble.\n\nThe earlier `01 - Shoreline and retainer trial` is superseded and is not required. It is retained as history.\n',encoding='utf-8')
legacy=WS/'3D Printing/01 - Shoreline and retainer trial'
if legacy.exists():
    (legacy/'SUPERSEDED - use full prototype.txt').write_text('This separate sample was skipped by user direction. Use ../02 - Full River Stone prototype/START HERE.md instead.\n',encoding='utf-8')
    old=ROOT/'printing/shoreline-trial-v1/START HERE.md'
    if old.exists():shutil.copy2(old,legacy/old.name)
print(json.dumps({'delivered_to':str(DELIVERY),'files':len(manifest['files']),'checks':'passed'},indent=2))
