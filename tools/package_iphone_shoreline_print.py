"""Publish the current physical trial to a tracked pack and easy-to-find workspace folder."""
from pathlib import Path
import hashlib,json,shutil

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'docs/hardware/river-stone/iphone-mount/shoreline-trial-v1'
PACK=ROOT/'printing/shoreline-trial-v1'
DELIVERY=ROOT.parents[1]/'3D Printing/01 - Shoreline and retainer trial'
PACK.mkdir(parents=True,exist_ok=True)
DELIVERY.mkdir(parents=True,exist_ok=True)
files={
    'shoreline-trial-plate.stl':'01 - Complete trial plate.stl',
    'shoreline-frame-print.stl':'02 - Frame only.stl',
    'keeper-bar.stl':'03 - Keeper bar - print two if needed.stl',
    'shoreline-trial.3mf':'REFERENCE - select your filament and reslice.3mf',
    'cad-review.png':'Design and microphone detail.png',
}
manifest={'purpose':'Current approved shoreline physical trial; not a full-shell print release',
          'source_directory':str(SOURCE.relative_to(ROOT)).replace('\\','/'),'files':{}}
for source,name in files.items():
    shutil.copy2(SOURCE/source,PACK/name)
    manifest['files'][name]={'source':source,'sha256':hashlib.sha256((PACK/name).read_bytes()).hexdigest()}
(PACK/'file-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
for path in PACK.iterdir():
    if path.is_file():
        shutil.copy2(path,DELIVERY/path.name)
        assert hashlib.sha256(path.read_bytes()).digest()==hashlib.sha256((DELIVERY/path.name).read_bytes()).digest()
print(DELIVERY)
