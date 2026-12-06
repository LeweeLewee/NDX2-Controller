> **Superseded, 6 December 2026:** The user has skipped this separate trial. Use the full River Stone prototype pack in `3D Printing/02 - Full River Stone prototype`. The following sample instructions are preserved as history and are not a prerequisite.

# Approved shoreline / combined physical trial

6 December 2026. The user approved the original 01 River Stone appearance concept and instructed proceeding on that basis. The v6 Drift pool boundary is now the design baseline. This trial implements its left bank and acoustic recess, preserving the v5 right/top/bottom curves and zero-spacer seating. Appearance approval is not a physical acoustic or retention pass.

![Actual CAD geometry, with plain glass proxy](cad-review.png)

## Print this trial next

**Easy-to-find print pack:** open the shared project folder `3D Printing/01 - Shoreline and retainer trial/START HERE.md`. The same pack is tracked at [printing/shoreline-trial-v1](../../../../../printing/shoreline-trial-v1/START%20HERE.md), with clearly named complete-plate/frame-only options and matching file hashes.

Use [the combined plate STL](shoreline-trial-plate.stl), containing one frame and two identical keeper bars. It replaces the older rear-retainer trial for the next print. If the bars are already printed, reuse them and print only [the frame STL](shoreline-frame-print.stl). Do not print the full shell yet.

- Bambu P1S, 0.4 mm nozzle; use the same PLA as the passed fit sample.
- 100% scale, 0.10 mm layers, 0.20 mm first layer, three walls, inherited 15% infill. The fine layers resolve the shallow rise and 1.5 mm passage.
- Keep the supplied face-down orientation. The frame STL is already translated to bed height. The raised bank touches the bed; the flat exterior rim needs support underneath it.
- Normal automatic support, **build plate only**, 0.20 mm top gap, three interface layers, 0.25 mm interface spacing; 3 mm outer brim. Keep support out of the acoustic recess. Review the sliced preview before printing.
- The combined plate fits on the P1S: estimated **1 h 47 min / 30.28 g**, including both bars and support. Actual time/material depend on the selected filament profile.

[Reference 3MF](shoreline-trial.3mf) and [process settings](process.json) are supplied for inspection. The inherited Generic PLA profile carries the same `1000C001` bed-temperature warning as the prior trial (55 C bed versus its 45 C vitrification setting). Select your actual filament/plate profile and reslice; do not send the inherited G-code unchanged. No printer was contacted. The individual unposed CAD STL and local lip STL are engineering assets, not the recommended print files.

## Fit and retention

Remove all support and brim with the phone absent. Check the glass-contact lip and body locators for burrs. The microphone recess must be open and free of strings; do not fill it with tape, foam or adhesive. Its clear design section is 10 mm wide by 1.5 mm high, with a 1.2 mm roof and a 1.5 mm local rise. Do not sand the phone-contact ledge to alter the accepted seating.

Use the same four M3 x 10 mm button-head screws, four ordinary M3 nuts and four soft **10 x 4 x 2 mm rear pads** as the [retainer instructions](../retainer-trial-v1/README.md#assemble-and-check). Pad positions, keeper hard stops and screw pockets are unchanged. These are rear pads, not front spacers. Dry-fit the hardware without the phone first. Seat the phone from behind with notch LEFT / Lightning RIGHT and **no front spacers**. Bring both bars gently to their printed stops. If pad pressure prevents that, stop rather than tightening harder. Check removal again over a soft surface.

## Checks to report

1. **Notch and appearance:** with a bright/full-screen field, check straight on, at your normal seated angle and from both sides. The notch must remain hidden. Judge the softly blended rise and the small shaded inlet. Do not mistake the plain rectangular glass proxy in the CAD preview for an actual screen/notch simulation.
2. **NOW, Library and quiet water:** inspect each current app screen. Check readable content and taps near every edge, including scrolling and voice-search access. The app has not been changed in this CAD work: report any clipped control or text rather than changing the physical aperture to suit the old layout.
3. **Voice search:** compare the bare phone and fitted trial at the same table position, distance and normal speaking level. Repeat the same five searches in each condition and note missed words, extra attempts or needing to speak louder. Do not tape over other microphone inlets to try to isolate one.
4. **Additional audio comparison:** record a short video using each camera, speaking toward the phone's top/notch end, then compare the audio bare versus fitted. This adapts [Apple's microphone check](https://support.apple.com/en-ie/101600); the covered front-camera image is irrelevant. It does not establish which microphone the controller app selects.
5. **Retention/service:** confirm both bars reach their stops without force, remain straight, and hold the phone without rocking. Check Lightning access, button clearance and easy removal. Rear retention has not yet been physically passed.

Return notch visibility, rise/inlet appearance, edge touch, voice comparison and keeper fit. This open fixture cannot prove final closed-shell acoustics or thermal behaviour; those remain later assembled-shell checks. No new measurements or spacer comparison are requested.

## Engineering checks

[Validation](validation.json) records watertight, single-component frame/shell exports and the exact v6 source contract. The source sample and v2 assets remain unchanged. New geometry is confined ahead of the glass plane; seating and retention datums are unchanged. A 0.001 mm mesh simplification is needed for stable STL exports: its tiny distributed shell-volume differences are recorded, not hidden or treated as intentional seating changes. Separate [community-phone collision and sampled service checks](../shell-study-v3/phone-collision-check.json) pass at the existing 0.001 mm3 contact tolerance.

The Boolean checks show no material in the passage and an intact roof. [Toolpath checks](toolpath-check.json) find no model/support extrusion in the interior air core across its layers. Registration is independently recovered from both keeper rectangles because Orca's actual G-code origin is (128,126), whereas its saved 3MF build transform says (128,128). No rotation or scale change was inferred.

![Roof first, open pocket later](acoustic-toolpaths.png)

The mathematical Bezier boundary is unchanged from approved v6, with 0.008 mm tessellation tolerance; the smooth raised surface uses a 0.25 mm grid. The nominal notch clearance remains 0.8446 mm in plan. No physical off-axis concealment or acoustic success is claimed from CAD or toolpaths.

The accepted [boundary contract](boundary-contract.json) retains the v6 software mapping: conservative L93/R60/T43/B43 pt total insets, independent edge/band limits, full-bleed backgrounds and the exact contour. The app-build chat is being informed of acceptance and the pending physical trial; this hardware work does not modify the app.

Generators: `tools/iphone_shoreline_trial.py`, `tools/slice_iphone_shoreline_trial.py`, `tools/review_iphone_shoreline_toolpaths.py`, `tools/render_iphone_shoreline_trial.py`. Exact Bezier cutter: [aperture-tool.step](aperture-tool.step). Historical v6 concept files are retained unchanged.
