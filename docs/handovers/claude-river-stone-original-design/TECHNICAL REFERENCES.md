# Mechanical references for the original-design rebuild

Resolve the paths below from the Git repo identified in START HERE. The original appearance image remains the design authority. Use this evidence to fit the hardware into a fresh faithful body.

## Proven phone interface

- `docs/hardware/river-stone/iphone-mount/sample-v3r1/snug-frame-0p20-r6p5.step`
- Matching `.stl` in the same folder.
- `sample-v3r1/physical-fit-result.json` under the same mounting directory records the user's "The fit is perfect no spacers required" report. Its final note about reconciling 0.4 mm spacers is historical; later work uses zero spacers.
- Nominal fitted allowance: 0.20 mm. Keep the fit geometry at 1:1. The original aperture trial used a 6 mm overlap and R6.5 corners; the subsequent v6 shoreline is the accepted visible boundary.
- Current phone-local datums: glass Z1.2, phone rear Z9.52, keeper hard stop Z11.1. Rear pads are 10 x 4 x 2 mm over a nominal 1.58 mm gap. These are reusable retention details, not a requirement to retain the existing shell or pose. Rear pads are not front spacers.

Optional community iPhone STEP for numerical collision checking: `C:/Users/lewis/Downloads/iPhone 11.STEP`. The physically passed fit is stronger evidence than a nominal phone box.

## Display boundary and acoustic evidence

Under `docs/hardware/river-stone/iphone-mount/`:

- `shoreline-concepts-v6/boundary-contract.json`, concept B, and `b-boundary.svg`: agreed shoreline controls and software mapping. Preserve right/top/bottom screen exposure and the left notch-concealment sweep. No app change is part of this build.
- `shoreline-concepts-v6/river-stone-appearance-concept.png`: the original image copied into this handover.
- `notch-microphone-review-v1/apple-reference.json`: numeric source record from Apple's iPhone 11 accessory drawing, R10 section 29.3 / page 132. The review README contains the source link and provenance.
- `shoreline-concepts-v6/checks.json` and `acoustic-passage-concept.png`: notch cover and acoustic-route geometry. The earlier notch review describes a v5 failure; v6 corrects it. Old concept-only holds and sample-first instructions in those historical documents are superseded by the user's subsequent approval and full-prototype instruction.

Apple drawing records a 35.96 x 5.15 mm notch cutout with additional blend callouts, and a 7.84 x 1.38 mm front receiver/microphone port. The port is centred 37.86 mm across the portrait body, with its upper edge 5.88 mm from the portrait top. In the established landscape mounting, the notch is LEFT and Lightning RIGHT as viewed from the front.

The approved recess concept is 10 mm wide x 1.5 mm clear, connecting the aperture to the microphone beneath a shaded roof. Plan coordinates in the screen convention are X -70.2 to -63.3, Y +/-5 mm. The CAD fit convention reverses X/Y relative to that screen convention: the implemented duct uses local X 63.3..70.2, Y +/-5, Z -0.3..1.201. Read the mappings before reusing coordinates; transform the passage with the phone. A connected void is geometric evidence, not an acoustic test result. Front optics may be covered; preserve bottom/rear microphone routes too.

## Bank, cable and printing

- Selected bank: UGREEN 25683, nominal envelope 147 x 72 x 28 mm. Use a removable restraint and leave service access.
- `cable-measurements.json`: user-measured plug 18 mm long x 8.25 mm wide x 5.25 mm high. Use the agreed 4 mm cable allowance with a relaxed turn. User authorizes assuming the bank's front USB port; a precise port centre was not measured.
- P1S build area 256 x 256 mm; existing slice checks account for the 18 x 28 mm excluded corner and brim. Diagonal orientation is explicitly allowed. Recheck the actual sliced footprint, not just an axis-aligned body box.
- The latest old pack uses a local microphone support blocker. If retaining that approach, ensure the blocker moves with the actual phone pose and is preserved in the supplied 3MF project. STL alone does not carry it.

## Optional existing implementation and checks

Use only as engineering references; the user finds this body's surround too bulky:

- `docs/hardware/river-stone/iphone-mount/shell-study-v5/`: last complete shell, oval cover, keeper meshes and validation reports.
- `whole-form-v5/` in the same mounting directory: previous body studies and current comparison. Not the appearance target.
- `tools/iphone_whole_form_shell.py` and `tools/iphone_pebble_form.py`: previous procedural method. You may replace this method entirely.
- `tools/check_iphone_river_stone_shell.py`: actual phone / sampled removal / keeper-tool checks. Pose and removal-route arguments must reflect your new assembly.
- `tools/check_iphone_whole_form.py`, `tools/audit_river_stone_print.py`: acoustic and sampled-wall checks. Update version paths and geometry assumptions for the new model.
- `tools/prepare_iphone_full_prototype.py`, `tools/review_iphone_full_prototype.py`, `tools/iphone_mic_support_blocker.py`: offline slicing, registration, bed and air-core checks. Extend for your new revision; do not overwrite old releases.

Important lessons: keep the whole fitted frame inside the exterior, prevent the phone pocket breaking through the crown, use only the agreed shoreline cut, and review the final exported mesh after every internal cut/union. A collision-free mesh can still be a poor visual match. The last shell's 1.005 mm sampled lower-rim depth is a finding about that old geometry, not a target for the new design.

Optional local runtimes, relative to the shared project root:

- `output/river-stone-cad-runtime` — CadQuery / VTK dependencies.
- `output/crescent-mockup-v1/.deps` — trimesh / manifold / Shapely dependencies.
- `output/river-stone-slicer/orca/orca-slicer.exe` — existing offline slicer.
- Python: `C:/Users/lewis/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.

Choose the modelling tools that best reproduce the original. Prior overall dimensions, assembly placement, base shape and fastener positions are free to change with fresh engineering checks. Preserve the tested local phone fit rather than scaling the whole assembly to make it look slimmer.
