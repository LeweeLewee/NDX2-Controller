> **WITHDRAWN - exterior rejected:** The user rejected the broad flat front as inconsistent with the approved organic River Stone design. Do not print this v1 pack. Use [organic prototype v2](../organic-river-stone-prototype-v2/START%20HERE.md).

# Full River Stone prototype / print and assembly

**Historical pack — withdrawn on 6 December 2026.** Print the full prototype directly. The separate shoreline/retainer trial has been skipped at your direction. This uses the approved Drift pool opening, 1.5 mm blended rise, clear microphone passage and physically accepted zero-spacer phone seating.

## Print these two plates

| File | Contents | Estimate including support/brim |
|---|---|---|
| `01 - Full River Stone shell.stl` | Complete shell, already oriented screen face down | **9 h 24 min / 285 g PLA** |
| `02 - Underside cover and two keepers.stl` | Cover and two rear keeper bars | **1 h 48 min / 63 g PLA** |
| Total | Four printed parts | **11 h 12 min / 348 g PLA** |

Use the **Bambu P1S / 0.4 mm nozzle** and the same PLA that gave the successful phone fit. Both plates fit the bed. Keep 100% scale and the supplied orientations; do not automatically stand the shell on its table base. The assembled body is approximately 221 x 145 x 105 mm; its supplied print orientation is approximately 221 x 149 x 120.5 mm.

Settings for both plates: **0.16 mm layers, 0.20 mm first layer, three walls, 15% infill, 5 mm outer brim**. The reference uses 80 mm/s outer walls. Estimates depend on your actual filament profile.

**Shell:** normal automatic supports, including internal supports (build-plate-only OFF), grid style, 0.20 mm top separation, three top interface layers and 0.25 mm interface spacing. The microphone roof prints first and the recess remains open above it. Supports under the exterior face and inside the body are intentional. Review `Assembly and print orientation.png` and `Support layer review.png`.

**Cover/keepers:** supports OFF, as supplied. Keep the cover's flat outer side down and bank risers up.

The two `REFERENCE ... .3mf` files contain the inspected layouts/settings. **Select your actual filament/plate profile and reslice before sending to the printer.** The inherited Generic PLA profile carries a bed-temperature warning (55 C bed versus its 45 C vitrification setting). The warning has not been hidden by changing the material properties. No printer has been contacted, and no raw G-code file is supplied for direct execution.

## Hardware and existing components

- iPhone 11, UGREEN Nexode **25683** 20,000 mAh bank, and your measured Lightning cable.
- **Eight M3 x 10 mm button-head screws and eight ordinary M3 nuts:** four for the phone keepers and four for the underside cover. Use ordinary approximately 5.5 mm across-flats nuts, not thick locknuts. A long 2 mm Allen key suits conventional M3 button heads; use the key matching your actual screws.
- Four soft **10 x 4 x 2 mm rear phone pads**, thickness including adhesive. These go behind the phone; **no front spacers**.
- Four thin pads approximately **12 x 10 x 0.5 mm** on the bank-support risers, plus **two 10 mm-wide adjustable straps** to retain the intact bank through the cover slots. Fit the straps around the bank without squeezing its casing.
- Four adhesive feet approximately **12 mm diameter x 3 mm high**, clear of the underside vents, screws and strap paths.

## Clean and assemble

1. Let both plates cool. Remove brim and supports **before inserting the phone or bank**. Work through the broad underside opening and screen aperture. Break supports into small pieces instead of levering against the thin screen lip or keeper posts. Clear the nut pockets, screw holes, cable bay, microphone recess and underside vents. Inspect with a light from both openings. Remove exterior burrs; preserve the glass-contact ledge and locating walls.
2. Dry-fit all eight nuts and screws with the electronics absent. Check that both keeper bars reach their post tops and that the underside cover seats flush. Remove the bars and cover again. If a screw jams or a nut cannot seat, clear loose print material rather than forcing it.
3. Put two foam pads on the underside of each keeper bar. Pad centres are **15 mm from each end** of the 98 mm bar. The 10 mm pad dimension runs across the 12 mm bar width; the 4 mm dimension runs along its length.
4. Insert the phone through the underside and seat it behind the opening, **notch LEFT / Lightning RIGHT when viewing the screen**, with no front spacers. Fit the padded bars from behind. Start all screws loosely, then bring the bars gently onto their printed stops. Stop if substantial resistance develops before the stops; additional tightening must not be used to compress the phone. Keep the bars straight.
5. Fit the Lightning cable and route it loosely through the right-hand cable bay. Keep the bend relaxed and the cable away from keeper screws, microphone passage and cover edges. The cable channel uses the agreed 4 mm allowance.
6. Put the thin bank pads on the four cover risers. Thread the two straps through their slots and position the bank on the pads with its **USB ports toward the phone's Lightning end**. Connect the cable to the selected front USB port. Secure the bank gently, preserving access to its ports/button during assembly and keeping straps clear of vents and screws.
7. Check screen operation and charging before closing. Seat the cover without trapping the cable; fasten with its four M3 screws. The cover should sit flush without force. Fit the feet near the cover corners, approximately X +/-65 / Y +/-42 mm from its centre, leaving the vents and strap paths clear.

For service, remove the cover and bank, disconnect the cable, release the keeper bars, then move the phone backward and down through the underside. Keep the assembly over a soft surface while the phone is unsecured.

## Use the assembled prototype

This is the full prototype on which to check the remaining real-world behaviour. There is no preliminary sample print to complete.

- Judge the stone on the coffee table: shape, rise/inlet appearance, notch hiding from seated positions and support-mark cleanup.
- Check NOW, Library and quiet-water readability and touch access, and try voice search at normal seating distance. The physical aperture is approved; the app's current layout may still need the handed-over software insets.
- Confirm secure seating, relaxed cable routing, charging, stable feet and straightforward disassembly. Check warmth during the first powered/charging session before leaving the closed assembly running unattended. Stop the session if the phone shows a temperature warning or charging stops due to heat.

Report any issue found on this full assembly; no repeat body-fit measurements or separate microphone-position trial is requested. Front optics are intentionally covered; set usable screen brightness before closing.

## Provenance

This is shell-study-v3 geometry, unchanged by print preparation. The v6 boundary, zero-spacer fit, cover and keepers are preserved. Exports are watertight; phone-clearance and sampled service checks pass. A new 1,024-ray wall screen and both shell-orientation slices were reviewed. The supplied shell slice has no part/support path in the checked microphone air core, and all printing paths clear the P1S bed limits/excluded corner. These are offline checks, not a claimed completed print or acoustic/thermal pass.

The STL shell remains an engineering prototype: support contact can leave visible marks, and the earlier appearance image is not a guarantee of an as-printed surface finish. The supplied actual-geometry images show the model being printed.

Tracked source: `printing/full-river-stone-prototype-v1` in NDX2-Controller. Matching convenience copy: `3D Printing/02 - Full River Stone prototype` at the top of the shared project. Hashes are in `file-manifest.json`; engineering evidence is under `docs/hardware/river-stone/iphone-mount/full-prototype-v1`.
