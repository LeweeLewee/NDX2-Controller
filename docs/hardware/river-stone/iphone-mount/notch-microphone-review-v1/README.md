# iPhone 11 notch and front-microphone check

6 December 2026. This replaces the illustrative 5.5 x 35 mm notch used in the preceding review. The current v5 shoreline and all CAD remain unchanged.

## Source and dimensions

Apple Inc., *Accessory Design Guidelines for Apple Devices*, Release R10, 2019-09-10, section 29.3, page 132, iPhone 11. [Public archive of the Apple-issued PDF](https://raw.githubusercontent.com/hadess/apple-mfi-fastcharge/master/docs/Accessory-Design-Guidelines.pdf#page=132). The source was downloaded, the drawing rendered and its dimensions inspected. Current R32 Update 1 no longer includes this older drawing; the historic Apple-issued sheet is the primary engineering source, even though this copy is hosted in an archive. Source SHA-256 and numeric data are in apple-reference.json; complete PDF stays in ignored local storage.

- Notch active-area cutout callouts: **35.96 mm width, 5.15 mm depth**, with **R0.90 / R3.90** transition callouts. The upper blends extend outside the width datum; do not replace the whole contour with a 35.96 mm rectangle.
- Product: 150.91 x 75.72 mm. Active display bounding dimensions: 139.78 x 64.58 mm, with top/side active-area offset 5.57 mm. These supersede the previous rounded-ppi physical estimates for this hardware review, not an automatic app-contract change.
- Front receiver/microphone port: **7.84 x 1.38 mm**, centred at 37.86 mm across the portrait body; upper port edge at 5.88 mm from the portrait top. In the mount, this port lies at the left end.

The review uses Apple's vector outline for the cutout curvature, calibrated to the explicit cutout dimensions rather than inventing a rounded rectangle. The sampled polyline is an engineering review trace, not a manufacturing tolerance specification. Registration is nominally body-centred; actual assembled registration is not measured.

## Result

![Current notch exposure](actual-notch-overlay.png)

**The current shoreline does not fully conceal the notch in nominal geometry.** Maximum exposed black width is approximately **0.36 mm**, about **0.27 mm** at the centre, with about **3.82 mm2** exposed total. Red marks that overlap in the figure. A boundary correction must include assembly/print tolerance rather than treating 0.36 mm as an adequate production margin. No correction is implemented in this review.

**The front microphone/receiver port is behind the left shore, not directly exposed.** Its closest planar separation from the visible aperture is approximately **3.1 mm**. This is a geometric distance, not a measured channel length or acoustic result.

![Microphone path status](microphone-path-status.png)

The proposed section is schematic and not to scale: room air enters a shaded inner-lip opening, follows a short recessed path in the cover, and reaches the original receiver/front-mic inlet. This can conceal the notch while retaining an acoustic route without front spacers, but channel dimensions and performance remain unproven. A direct discreet opening is an alternative. Neither is implemented.

The earlier shell generator's front-notch relief is intersected with the interior cavity and explicitly preserves exterior skin. A broad internal void is not proof of a connected route to room air at the mapped inlet. Do not describe the assembled microphone as unobstructed until that route is designed and tested. Preserve bottom/rear microphone routes as well; app input selection is not established by the CAD.

## Verification and next step

The comparison computes polygon intersection between the unchanged v5 outline and the Apple cutout. It checks that the receiver/mic port does not intersect the opening and measures the separation. Numeric evidence and the v5 contract hash are in checks.json. Rendered figures were visually inspected. No actual phone recording, physical registration, final CAD or app implementation occurred.

Next concept work is a small local left-shore adjustment with a tolerance allowance, plus a connected acoustic inlet/recess at the newly established position. Keep the right and top/bottom design unchanged unless the user asks otherwise. Send this failure finding to app-build; the v5 boundary is not final.
