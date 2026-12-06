# V3r1 — R6.5 aperture correction

The supplied printed 0p20 v3 body fit passed. This separate revision changes only the four aperture corners from R3 to R6.5, keeping 138.9 × 63.7 mm bounds and the exact passed body walls. **User reports the fit is perfect with no spacers on 6 December 2026**, following this revision’s print instructions. Original R3 files remain in sample-v3.

The generator imports the supplied 0p20 STEP and adds only the four 1.2 mm thick corner regions. It verifies no original solid volume is removed, no wall volume above the lip changes, and the R6.5 aperture is clear. See validation.json and mesh-validation.json for executed checks.

[Corrected STEP](snug-frame-0p20-r6p5.step) · [Corrected STL](snug-frame-0p20-r6p5.stl)

The earlier body-fit pass remains recorded. On 24 October the user requested the sample procedure to carry out now; use the corrected R6.5 sample below for this fresh check. The 6 December result selects zero spacers; no further spacer comparison is required. Microphone, retention and thermal checks remain outstanding.

## Current physical result — 6 December 2026

See [physical fit result](physical-fit-result.json). Preserve the tested frame and zero-spacer seating. Nominal recess is the 1.2 mm lip thickness; actual glass depth and any screen protector were not measured. The photo shows the fitted frame, but separate touch, microphone, cable and clamping performance are not inferred. Earlier generated validation JSON and preview describe the pre-print state and remain historical.

## Historical print and fit procedure — 24 October 2026

Completed by the user with **no spacers**. The optional spacer comparison below is superseded; retain these instructions as trial history.

1. Print **one snug-frame-0p20-r6p5.stl** linked above. This has the side-locating walls and corrected corners. Do not use the full shell or the historical R3 frame for this trial. Also print four copies each of [0.4 mm spacers](../sample-v2/spacer-0.4mm.stl) and [0.8 mm spacers](../sample-v2/spacer-0.8mm.stl). Keep the two sets separate; each strip is 12 × 3 mm.
2. P1S / 0.4 mm nozzle: use familiar plain PLA and the matching filament/plate profile, 0.20 mm layers including the first layer, three walls, 15% infill, supports off, 100% scale. Flat front face on the bed, locating walls upwards, as exported. Frame size should be approximately **156 × 81 × 8 mm**. Keep spacers flat: 0.4 mm gives two layers, 0.8 mm four. Inspect the slicer preview for all eight strips. These are starting settings, not a validated sliced plate or time estimate.
3. Let the parts cool. Remove strings and sharp edges, especially from surfaces that could touch glass. Clean the phone and sample. Remove the phone case; leave any fitted screen protector in place and report it with the result. Avoid sanding the locating walls before the first fit check, since that changes the fit being tested.
4. Put four 0.4 mm strips on the inner lip, evenly distributed, two along each long side, entirely under the phone's inactive perimeter. Keep them clear of lit pixels, curved display corners, sensors and microphone openings. Use a bright screen to establish placement. If all four cannot sit safely and flat, omit the spacer comparison and report that rather than forcing contact. Do not stack or mix thicknesses.
5. Load the phone **from the open rear**, screen facing the aperture. Align the wider short-end opening with the Lightning connector and the narrower one with the top/notch; check the side reliefs align with the buttons. Hold both parts throughout: the sample has no rear retention. The phone should settle with gentle finger pressure, without squeezing the frame, pressing buttons or forcing it into place. Lift it out from behind.
6. With a bright full-screen image, inspect all four corners and edges, straight on and at a normal seated viewing angle. Check for exposed inactive black slivers, visibly uneven masking and excess coverage of useful screen content. Test taps and swipes near all four edges in landscape. Compare four 0.8 mm strips if desired: nominal glass setback changes from 1.6 to 2.0 mm including the 1.2 mm lip. Choose whichever provides comfortable access and concealment; this is a preference check, not a requirement to tighten the fit.
7. Plug in the measured lead. Check that it seats fully without pressing the frame or covering the adjacent grille openings. Check buttons are free and the rear camera is untouched. Make the same short voice recording bare and in the hand-supported sample, using the same app, position and distance; listen for an obvious change. This open sample cannot establish final closed-stone microphone performance.

Report: **fit** (tight / comfortable / loose), **four corners** (concealed / exposed, which), **spacer preference** (0.4 / 0.8 / comparison skipped), **edge touch** (easy / obstructed), **cable and buttons** (clear / interference), **voice** (similar / worse / not tested), and whether a screen protector is fitted. A front-on photo with a bright screen and one side view are useful, but no precision measurements are needed unless a particular fault appears.

Reproduction: tools/iphone_mount_sample.py --revision v3r1 --deps <CadQuery directory>. Validation: tools/check_iphone_mount_sample.py --revision v3r1 --deps <trimesh directory>. The dedicated tools/iphone_mount_v3r1.py performs the exact STEP correction; it needs no unavailable outline cache or redistributed phone model.
