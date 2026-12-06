# River Stone shell v2 — zero-spacer retention

6 December 2026. Original 01 remains the exterior reference. **Geometry and offline slice study; full shell not released for printing.** The next physical step is the [small rear-retainer trial](../retainer-trial-v1/README.md).

![Actual shell meshes](assembly-preview.png)

## Changes

- Phone glass now seats at local Z 1.2 mm, with **zero front spacers**. The rear keeper stops move forward by 0.4 mm to Z 11.1 mm, maintaining the nominal 1.58 mm pad gap. Two removable bars use four M3 screws/nuts and four soft rear pads.
- The passed 0p20 body outline and R6.5 aperture are retained. Two 0.4 mm deep recesses in the rear of the short-end lip leave 0.8 mm material, providing end air passages without a spacer gap. Broad internal microphone reservations connect to the cavity; the exterior side walls remain closed. Pickup through the assembled stone still needs a physical test.
- A 20 × 10.25 × 7.25 mm cut surrounds the user-measured Lightning plug; a 10 × 16 × 24 mm loose turn reservation accommodates the 4 mm cable assumption. A 24 × 50 × 18 mm bank-front port reservation is provided. These are generous reservations, not a verified continuous cable bend or measured bank connector.
- Width increases by 10 mm to retain exterior material around the plug/turn. Assembled bounds are approximately **221.1 × 145.3 × 105 mm**. The profile and scaled cavity are retained as STEP sources; the final assembly is STL/GLB, **not a fused final STEP or native Fusion document**.
- Double-precision Booleans and 0.002 mm final shell simplification resolve the earlier nonmanifold STL export. The crown cavity is capped at Z 96 mm to remove thin roof regions found by the wall-depth audit.
- Existing underside cover, bank risers and strap routes remain. Allow four approximately 12 mm diameter, **3 mm high adhesive feet** on the cover near X ±65 / Y ±42 mm, clear of vents/strap paths; these are purchased-part reservations, not printed feet or a stability test.

## Executed checks

| Check | Result / practical limit |
|---|---|
| Export round trip | Shell, cover and both keepers reload as closed, consistently wound single volumes |
| Actual community phone | Shell contact approximately 0.000060 mm³, consistent with coincident-surface numerical error; keeper/cover overlap zero |
| Bank, bay, camera and cover | Zero Boolean overlap with shell |
| Plug, cable-turn and bank-port reservations | Zero shell overlap and zero volume outside the outer envelope; local wall checks remain sampled |
| Phone removal | Backward 0–8 mm in 1 mm steps, then down 5–125 mm in 5 mm steps: zero overlap after the seated sample; **not a continuous swept-volume proof** |
| Keeper tool access | Checked L-key working poses clear shell and phone: long end into lower screws, short end into upper screws, long arm towards the underside. Tool insertion/turning sweep and human hand access unproven |
| Rear pad gaps | 36 rays at four pad areas: 1.58–1.93 mm; soft 2 mm pad proposed, actual pressure untested |
| Wall-depth screen | 1,024 deterministic surface rays. Smallest sampled depth 0.80 mm at intentional acoustic floors; 1st percentile 1.20 mm. Not a global minimum-thickness certificate |
| P1S offline slice | Screen facet down, normal automatic supports, 0.20 mm / three walls / provisional PLA. Bounds about 221.1 × 148.8 × 119.0 mm; plate fit passes. **7 h 0 min / 267 g for shell only**, excluding cover/bars |

Reports: [geometry](validation.json), [phone/retention/removal](phone-collision-check.json), [wall/overhang audit](print-audit.json), [slice study](slice-study.json).

The generic PLA slice carries bed-temperature warning `1000C001`. Its invalid first-layer-time metadata is ignored. G-code and shell 3MF remain in ignored local storage; no printer was contacted. Internal support removal, finish quality and final filament/plate settings need review before print release. Body/cover/keeper STL files are engineering outputs, not a request to print the complete shell now.

## Service sequence and outstanding physical work

Remove underside cover and bank, disconnect the phone cable, release keeper screws/bars, then move the phone back and down through the underside opening. Sampled phone clearance and tool poses support this arrangement; do not describe it as physically proven assembly access.

The open retainer fixture tests hardware and pad loading before a full print. Final closed-stone checks still include voice pickup, edge touch, cable installation, ventilation/charging temperature, support removal and table stability. Keep all microphone routes and underside vents clear of pads, adhesive, straps and feet. The bank remains intact and serviceable.

## Reproduction

Run `tools/iphone_river_stone_shell.py --deps <CadQuery runtime>`, then the phone checker with the locally held reference STEP, the wall audit with `--mesh <this directory>/shell.stl --samples 1024`, and `tools/slice_iphone_shell_study.py`. `tools/render_iphone_shell_vtk.py` renders actual meshes offscreen. Local native geometry libraries may require execution outside the restricted sandbox; no network, printer or device access is performed.
