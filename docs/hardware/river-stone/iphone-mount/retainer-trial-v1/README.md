# Rear-retainer trial — no front spacers

6 December 2026. **This is the next physical trial.** It adds working rear retention to the accepted front fit. The front aperture remains 138.9 × 63.7 mm / R6.5; body clearance remains 0.20 mm per side. No front spacer is used. Two small hidden recesses at the short ends provide an acoustic route without relying on spacer separation. The visible front outline is unchanged.

![Actual trial meshes, bars raised](assembly-preview.png)

## Print

Use the [combined plate STL](retainer-trial.stl): it already contains **one frame and two identical bars**. Import at 100% scale into your P1S / 0.4 mm nozzle profile. Use the same PLA as the successful fit sample, 0.20 mm layers, three walls, 15% infill, supports off. Frame front face and bars flat on the bed as exported. The frame alone is approximately 156 × 116 × 11.1 mm; each bar is 12 × 98 × 3 mm.

Offline Orca slice: **51 min 49 s / 22.25 g**, including the two bars. Toolpaths at the base, nut pocket, roof and top were inspected; all objects fit on the plate with no supports. This is an estimate, not a completed print.

The [reference 3MF](retainer-trial.3mf) uses inherited Generic PLA settings and carries a bed-temperature warning (`1000C001`, 55 °C bed). Use your actual filament/plate profile and reslice the STL rather than printing those inherited settings unchanged. The slicer's first-layer-time metadata is invalid and is not used. No printer has been contacted.

Individual files: [frame STL](retainer-frame.stl), [bar STL — print two](keeper-bar.stl), [bar STEP](keeper-bar.step). The frame is a mesh fixture, not a fused final STEP.

## Hardware

- Four **M3 × 10 mm button-head machine screws** and four ordinary M3 hex nuts. Screw length is measured under the head. Captive pockets are intended for standard approximately 5.5 mm across-flats, 2.4 mm thick nuts; do not substitute thick locknuts for this trial.
- Four pieces of **soft compressible foam**, each **10 × 4 × 2 mm**, with total thickness including adhesive close to 2 mm. These are rear pads, not front spacers. Do not substitute hard plastic pads.
- The matching Allen key. The full-shell access study uses a long L-key with approximately 16 mm short arm and 110 mm long arm, within a 3 mm diameter tool envelope. The open trial itself has unrestricted screw access.

## Assemble and check

1. Cool and clean the print. **With the phone absent**, slide a nut into each side-entry pocket from the opening facing the phone cavity. Place the two bars across their matching pairs of posts and trial the screws. Each bar must reach the printed post tops without force; check all four screws engage and remove freely. Keep the underside lip and locating walls free of burrs.
2. Remove the bars. Fix two foam pads to the **underside of each bar**. Centre each pad across the 12 mm bar width. Along the 98 mm length, pad centres are **15 mm from each end** (equivalently 34 mm either side of the bar centre). Orient each 10 mm pad dimension across the bar and the 4 mm dimension along its length. Avoid covering screw holes.
3. Seat the iPhone from the rear with **no front spacers**, exactly as in the passed fit. Align the button and Lightning reliefs. Hold the assembly over a soft surface; the open fixture does not retain the phone until the bars are fitted.
4. Refit the bars with the pads facing the rear glass near its side edges. Start every screw loosely. Take up slack evenly by hand. The intended stop is **bar against printed post**, not increased pressure on the phone. If significant resistance develops before the bar reaches the posts, stop and report it; do not tighten harder to crush the pads. No torque or clamp-force value is validated.
5. Check that the phone stays seated during gentle tilting over the soft surface, does not rattle or rock, and can be removed again after releasing the bars. The bars should remain straight and the screen should behave normally. Do not shake or drop-test the assembly. Verify that buttons, camera and Lightning connector remain clear.
6. Check edge touch and compare a short voice recording with the bare phone at the same position and distance. This open fixture can reveal obvious obstruction but cannot prove final closed-shell acoustics.

Report **nut/screw fit**, **whether both bars reached their stops easily**, **any rocking/rattle or visible bar bending**, and **touch/voice/cable behaviour**. A rear photo with the bars installed is useful. No further phone-fit measurements or spacer comparison are requested.

## Evidence and limits

Both exported individual meshes reload as watertight single solids. The frame is based on the passed source STL and adds the four posts, their supports and hidden lip recesses; final mesh simplification is bounded to 0.002 mm. See [validation](validation.json), [slice result](keeper-slice-result.json) and [toolpath views](retainer-toolpaths.png).

Community-phone CAD checks give only numerical-scale frame contact (approximately 0.000024 mm³). Sampled gaps from the keeper plane to the rounded rear glass range from **1.58 to 1.93 mm** across the four pad areas. A 2 mm pad therefore has approximately 0.07–0.42 mm nominal compression in the sampled geometry. Foam stiffness, print tolerance and real contact pressure still require this trial. The full shell remains unreleased pending the trial and later assembled acoustic/thermal checks.
