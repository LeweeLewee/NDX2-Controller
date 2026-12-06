# River Stone whole-form prototype v3 / print and assembly

**6 December 2026.** This replaces the rejected boxy body in folder 03. The complete envelope has been rebuilt with oval sections, an offset crown, rounded shoulders and a curved lower body. The phone cradle is lower and further inside the stone; the passed local fit and exact v6 shoreline remain, with **no front spacers**. A new oval underside cover supports the selected UGREEN bank.

## Open these projects

| Project | Orientation / contents | Estimate including supports |
|---|---|---|
| `01 - Shell project - includes microphone support blocker.3mf` | Complete shell, table base down, rotated 45 degrees | **12 h 52 min / 394 g PLA** |
| `02 - Cover and keepers project.3mf` | Underside cover and two rear keepers | **1 h 28 min / 47 g PLA** |
| Total | Four printed parts | **14 h 20 min / 441 g PLA** |

**Open the shell 3MF as a project, preserving its microphone support blocker.** Select your actual filament and plate, then reslice. Keep the shell upright, at its supplied diagonal placement and at 100% scale. The separate STL files contain the same part geometry, but STL cannot carry the support blocker; importing the shell STL alone with automatic supports loses that exclusion.

Use **Bambu P1S / 0.4 mm nozzle** and the PLA that gave the successful phone fit. The shell is approximately **228.7 x 160.3 x 98.9 mm**. Both plates fit. Print the new oval cover: the old cover does not fit this body. Keeper bar dimensions are unchanged; matching previously printed bars may be reused.

Settings: **0.16 mm layers, 0.20 mm first layer, three walls, 15% infill, 5 mm outer brim**, 80 mm/s outer walls in the reference profile. Shell supports: normal automatic, including internal supports, grid style, 0.20 mm top separation, three interface layers, 0.25 mm interface spacing. Keep `MICROPHONE - keep support out` as a **support blocker**, never a printable part. Cover/keeper supports are OFF.

Upright printing avoids laying the visible curved face into a support bed. Internal and lower-body supports remain necessary. Clear them through the open underside and screen aperture before assembly. The local microphone roof is left unsupported by the blocker; inspect the small recess for strings or sagging while cleaning the full prototype. No separate sample print is required.

See `Actual STL - reference and three views.png`, `Assembly and print orientation.png` and `Support layer review.png`. The shapes in these images come from the exported meshes, not the appearance concept.

The inherited Generic PLA profile warns about a 55 C bed versus its 45 C vitrification setting. Select the correct filament/plate profile rather than changing that material property to suppress the warning. Estimates will vary with your profile. No printer was contacted and no standalone G-code is supplied.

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
7. Check screen operation and charging before closing. Seat the cover without trapping the cable; fasten with its four M3 screws. The cover should sit flush without force. Fit the feet on the oval cover, approximately X +/-55 / Y +/-24 mm from its centre, leaving the vents and strap paths clear.

For service, remove the cover and bank, disconnect the cable, release the keeper bars, then move the phone about 8 mm away from the glass seat, shift it about 35 mm towards the rear of the stone while lowering it about 5 mm, and lower it through the oval opening. Reverse that route for insertion; the bank and cover must be out. This is a sampled CAD clearance route, not a reason to force the phone. Keep the assembly over a soft surface while the phone is unsecured.

## Check this full assembly

Judge the curved form and finish on the coffee table, notch concealment from seated positions, NOW / Library / quiet-water readability, touch and voice search. Confirm charging, relaxed cable routing and straightforward removal of the phone. Observe warmth during the first powered/charging session. Front optics are intentionally covered; set usable brightness before closing.

No front spacers or new phone-fit sample are required. The revised aperture uses the existing v6 software boundary; this hardware revision does not implement app changes.

## What was checked

The final shell STL reloads as one watertight solid. Fresh phone-clearance, sampled removal and keeper-tool poses pass at the documented numerical tolerance. The full fitted frame and front pocket band are contained inside the new envelope. The notch-concealment material remains present within the 0.025 mm boundary-check allowance. The geometric microphone core and its connection to the opening are clear.

A 1,024-ray wall screen found a minimum sampled depth of 1.00 mm at the tapered lower service-opening rim; the next sample is 1.90 mm and the first percentile is 2.00 mm. This is a sampling result, not a global minimum guarantee. Avoid levering supports against that lower lip. The supplied diagonal upright slice has no model or support extrusion in its checked microphone air core, and its toolpaths fit the bed and clear the excluded corner. The project retains its support-blocker modifier.

These are offline checks. Actual print finish, support removal, voice performance and charging warmth remain observations for this full prototype.

Tracked pack: `printing/river-stone-whole-form-prototype-v3`. Matching shared-project copy: `3D Printing/04 - River Stone whole-form prototype`. Old folders 02 and 03 are withdrawn. File hashes are in `file-manifest.json`.
