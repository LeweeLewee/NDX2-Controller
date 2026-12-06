# Whole-body River Stone engineering / shell v5

6 December 2026. The user rejected v4 as too boxy. This is the complete reconstruction documented in [the form review](../whole-form-v5/README.md), supplied as full prototype v3. It is not a new user-reported physical acceptance.

The exported envelope is approximately **228.65 x 160.33 x 98.85 mm**. Oval sections replace the rectangular body; the crown offsets left and the lower sides curve inward. The original River Stone appearance image remains the reference. The final STL, rather than the appearance study alone, was compared from three views after engineering integration.

## Preserved interfaces and revised packaging

- Exact v6 Drift pool Bezier controls, zero-spacer seating and the passed 0.20 mm fit allowance remain. The aperture is tessellated at 0.008 mm / 0.04 rad, with final mesh simplification down to 0.001 mm. It is not the old rounded rectangle.
- Phone and rear keepers move together 16 mm rearward and 14 mm down from v4, at the existing 50-degree angle. The local glass/phone/keeper datums remain 1.2 / 9.52 / 11.1 mm. The two 98 mm keeper bars and four soft 10 x 4 x 2 mm pads remain; no front spacers.
- UGREEN 25683, 147 x 72 x 28 mm, centres at world (0, 28, 22). The cable uses the measured 18 x 8.25 x 5.25 mm plug, clearance around it and the agreed 4 mm cable allowance. The provisional bank-front port reservation is 24 x 30 x 18 mm.
- New underside opening: ellipse 180 x 110 mm centred at Y28. New cover: 179.4 x 109.4 mm, 3 mm thick, with bank risers, straps and ventilation. Four base fasteners are at X +/-82.5, Y16/40. The old cover is incompatible.
- A hidden 4 mm driver-clearance route serves the lower-left keeper. The checked phone-removal route is 8 mm away from the seat, then 35 mm towards the rear with 5 mm lowering, then down. Cover, bank, cable and keeper bars must be removed first. The check samples positions; it does not prove a continuous swept path or hand access.
- The 10 x 1.5 mm microphone route remains independent of front spacers, with a connected mouth into the opening and the locally raised left shore. Optics may remain covered. Acoustic effectiveness still requires the assembled prototype.

## Evidence

`validation.json` records all generated parts as single watertight volumes after STL reload. The complete fitted frame and a 1.2 mm band behind the front pocket have zero volume outside the exterior. The notch-mask check finds only boundary discrepancy, below a 0.025 mm dimensional allowance, rather than any substantive missing cover.

`phone-collision-check.json` passes the community-phone CAD, keeper/tool poses and sampled service route at 0.001 mm3 collision tolerance. `whole-form-check.json` checks the acoustic core and its connection to the screen opening, battery, cover and cable reservations. These are geometry checks, not physical proof.

`print-audit.json` samples 1,024 inward rays. The smallest measured depth is **1.005 mm at the tapered lower service-opening rim**, followed by 1.899 mm; first percentile is 1.996 mm. No sample is below 1 mm. This does not establish a global minimum; the lower lip needs care during support removal.

[Full-prototype v3](../full-prototype-v3/README.md) supplies the actual diagonal slice, microphone support blocker, toolpath checks and print package. No final fused STEP is claimed: the editable source is the generator plus its double-precision analytic envelope, and fabrication uses the checked STL.
