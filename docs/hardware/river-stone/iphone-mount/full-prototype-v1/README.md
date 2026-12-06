> **WITHDRAWN - exterior rejected:** Use [organic full prototype v2](../full-prototype-v2/README.md). The user rejected this broad flat front; the following v1 report is historical.

# Full River Stone prototype v1

6 December 2026. The user explicitly instructs proceeding to the **full prototype**, skipping separate phone-retention/microphone-alignment sample prints. Verified microphone location and existing phone-fit evidence remain the design basis. This is the current print release for a prototype, not a production or acoustic/thermal certification.

[Print/assembly guide and files](../../../../../printing/full-river-stone-prototype-v1/START%20HERE.md). Convenience copy: shared project `3D Printing/02 - Full River Stone prototype`.

![Actual assembly and print orientation](prototype-build-guide.png)

## Geometry and release scope

No new dimensions or geometry changes: shell-study-v3 and its approved v6 shoreline/raised acoustic lip are carried forward. Zero-spacer phone seating, base cover, rear keepers, bank bay and cable reservations remain intact. Phone and sampled service checks remain applicable because the source hashes are verified, not because old checks were silently applied to a different shell. Print preparation is only a rigid transform into bed coordinates.

The full shell's new wall-depth screen samples 1,024 deterministic surface points: smallest sampled material depth is 0.80 mm, with the first and fifth percentiles both approximately 1.20 mm. Thin samples occur at existing relief/edge features; the exact acoustic roof volume check remains 1.2 mm. This screen cannot prove the global minimum wall thickness. See [wall audit](../shell-study-v3/print-audit.json), [phone/service check](../shell-study-v3/phone-collision-check.json), [lip validation](../shell-study-v3/shoreline-validation.json) and [prototype manifest](prototype-validation.json).

## Orientation comparison

Both shell candidates used P1S/0.4/Generic PLA, 0.16 mm layers, three walls, 15% infill and normal automatic support including internal support.

| Shell orientation | Estimate | PLA | Result |
|---|---|---|---|
| Screen face down | 9 h 23 min 49 s | 285.34 g | Selected: roof prints first; lower support/material burden |
| Table base down | 11 h 34 min 20 s | 381.26 g | Retained as comparison evidence, not the print-pack option |
| Cover + two keepers, separate plate | 1 h 47 min 57 s | 63.02 g | Supports off |

Total selected: **11 h 11 min 46 s / 348.36 g**. Both selected plates fit the P1S bed. The shell is about 221.1 x 148.8 x 120.5 mm in print coordinates; the second plate spans 230 x 119.4 x 7.5 mm. Process settings and source/output hashes are recorded in each `slice-result.json`. Three-MF files are reference projects to reslice with the user's actual filament/plate profile; the inherited bed-temperature warning is retained. Invalid first-layer-time metadata is not used. Raw G-code remains local and no printer was contacted.

## Supports and microphone passage

The screen-face-down orientation prints the opaque microphone roof before its open underside recess. [Toolpath review](toolpath-review.json) registers the actual G-code to the first model layer and the 3MF's Z rotation. Orca auto-arranged this shell by approximately -179.78 degrees and moved its G-code 2 mm in Y relative to the saved build location; accounting for both is essential before checking the air pocket. Registration residual is about 0.00013 mm. No model/support path enters the checked interior air core with a nominal 0.225 mm bead-radius allowance. Boundary-layer/edge roughness is still a physical print property.

![Actual part and nearest support layers](support-and-layer-review.png)

The support cutaway uses actual extrusion paths at sampled heights. The large underside and screen opening provide removal access; breakaway effort and marking are observations for this full prototype. All support is removed before phone/bank installation. The front face receives support contact, so the generated appearance mockup is not a promise of print finish.

## Reproduction and next input

`tools/prepare_iphone_full_prototype.py --orientation front-down`, `--orientation base-down`, and `--orientation parts` prepare/slice the alternatives offline. `tools/review_iphone_full_prototype.py` checks registration, bed bounds and the air core and renders layer evidence. `tools/render_iphone_full_prototype.py --deps <runtime>` renders the actual assembly/support access. `tools/package_iphone_full_prototype.py` validates source/output hashes and publishes matching repo/workspace packs.

Next user input is experience with the **assembled full prototype**: appearance, voice/touch, charging/warmth, cable fit, support cleanup and serviceability. No additional sample, paper mask, spacer decision or microphone-position measurement is a prerequisite.
