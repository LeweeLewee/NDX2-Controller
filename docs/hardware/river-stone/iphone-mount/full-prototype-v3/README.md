# River Stone full prototype v3 / complete oval body

This is the current full prototype package after rejection of v2's boxy overall form. Read the [printing and assembly guide](../../../../../printing/river-stone-whole-form-prototype-v3/START%20HERE.md). The matching shared workspace folder is `3D Printing/04 - River Stone whole-form prototype`.

The complete shell is upright and rotated 45 degrees across the P1S bed. Its rotated model footprint is **198.64 x 200.01 mm**; a conservative 5 mm brim allowance gives **208.64 x 210.01 mm**. Actual extrusion paths, including supports and brim, were also checked against the bed and excluded corner. The slicer adds a 180-degree placement rotation, which retains the diagonal orientation.

Open the shell 3MF as a project to retain its microphone support blocker, select the actual filament and plate, and reslice at 100% scale. The reference slice is P1S / 0.4 mm nozzle, 0.16 mm layers, three walls and 15% infill. Generic PLA profile estimates are **12 h 52 min / 394 g** for the shell and **1 h 28 min / 47 g** for the cover/keepers; combined unrounded estimates are **14 h 20 min / 441 g** rounded upwards to whole minutes/grams. The inherited bed-temperature profile warning is explained in the guide.

The final source hash is recorded in `prototype-validation.json` and the printing manifest. `base-down/toolpath-review.json` verifies registration to the actual STL, an unobstructed checked microphone air core, and bed clearance. `prototype-build-guide.png` shows actual meshes and sampled support paths. All four parts are checked, with fresh phone and service-path evidence in shell-study-v5.

This is a full prototype, not a request for another phone-fit or mic-alignment sample. Finish, breakaway support removal, pad pressure, physical serviceability, voice performance and warmth remain observations on that assembly. No printer was contacted. No app implementation or software-inset change was made.
