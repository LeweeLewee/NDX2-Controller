# B Drift pool v6: concealed notch and a connected acoustic passage

6 December 2026. User requests a local left-shore correction with sensible tolerance and a clear microphone path, preserving the right/top/bottom and showing the concept before CAD. This is the new concept proposal; final CAD and app implementation remain unchanged.

![Revised opening](revised-concept.png)

## Left sweep and tolerance

Move the middle of the v5 left sweep inward by **1.2 mm**. Segments 9/10 translate rigidly; adjacent left shoulder spans 8/11 blend back into their original endpoints and tangent handles. All control points in segments 0-7, comprising the top, right and bottom, are exactly identical to v5. Every join remains tangent-continuous. The change covers 65.93 mm2 more screen, about 0.75% of the passed aperture area.

The Apple R10 iPhone 11 notch reference is now wholly behind the opening, with **0.8446 mm minimum in-plane clearance** and zero overlap. The target was at least 0.8 mm. As a design budget, reserving 0.2 mm registration movement plus 0.2 mm print-edge error leaves approximately 0.44 mm clearance. Those allowances are assumptions, not measured printer or assembly error. This is a nominal plan-view concealment check; glass setback and viewing angle still require a seated physical check. Source and dimensions are in [the Apple reference review](../notch-microphone-review-v1/README.md).

## Acoustic passage

![Plan and section](acoustic-passage-concept.png)

Propose an open underside recess with a shaded mouth on the **inner vertical face of the left lip**, rather than an additional hole in the front silhouette. Room air passes beneath the opaque roof directly to the original receiver/front-mic opening.

- Clear width **10 mm**, clear height **1.5 mm**, giving **15 mm2** inlet area compared with about **10.41 mm2** for the original rounded receiver port. Area alone does not prove acoustic performance.
- Plan footprint x=-70.2 to -63.3 mm, y=-5 to +5 mm. It covers the complete Apple port and intersects open air inside the aperture. The closest port-to-mouth distance is approximately **4.3 mm**; full recess extent is 6.9 mm.
- Solid roof **1.2 mm**. Total local bank height is **2.7 mm above glass**, requiring a **1.5 mm local rise** over the existing 1.2 mm lip. This buildup must blend softly into the surrounding left bank; the square section is schematic, not the proposed exterior styling. No change to zero-spacer phone seating.
- Keep the passage free of retention pads, adhesive, foam, paint and membrane. Preserve separate bottom/rear microphone routes. Do not assume the app always chooses this microphone.

This is a defined connected concept volume, not CAD implementation or a voice-search pass. For the home P1S, the open underside pocket avoids an inaccessible enclosed support cavity; the roof's short span still needs orientation/slicing verification. A representative local print should check the passage, roof, seated-angle notch hiding and front-audio/app voice performance before incorporating it in the full shell.

## Paper trial and app handover

[Print the visual mask](paper-mask-trial.pdf) at **Actual size / 100%**, verify the 50 mm scale and align the centre marks to the passed opening. It has no acoustic recess: remove it for voice use. Check notch concealment straight on and from normal seated angles, plus edge touch. Do not press/tape it onto glass or receiver.

[boundary-contract.json](boundary-contract.json) and [b-boundary.svg](b-boundary.svg) replace v5 for concept review. The nominal software mapping stays 896 x 414 pt for continuity; do not silently remap the app using the slightly different Apple engineering panel dimensions. Conservative total content insets are now **L93/R60/T43/B43 pt**. Full-bleed backgrounds remain full screen. Combine UIKit requirements independently; never mirror left onto right. The exact contour and full hit rectangles govern placements.

| Band | Full-screen Y (pt) | Left inset | Right inset |
| --- | --- | --- | --- |
| upper_cap | 27.31-43.00 | 141 | 142 |
| upper | 43.00-97.91 | 93 | 52 |
| middle | 97.91-316.09 | 69 | 34 |
| lower | 316.09-371.00 | 85 | 60 |
| lower_cap | 371.00-386.69 | 170 | 113 |

All band rectangles include the same trial 2 mm edge clearance as v5. No app changes are authorized by this handover.

## Checks

The generator asserts exact top/right/bottom equality, fixed left shoulder endpoints/tangents, tangent continuity, containment inside v5, zero notch overlap and >=0.8 mm notch clearance. It checks that the acoustic footprint covers the port and intersects the aperture; voice performance is explicitly unverified. Seven shell/fit STL hashes match v5. PNGs and the rendered one-page PDF were inspected. All results are in [checks.json](checks.json).


## Appearance on original 01 River Stone

![Seated view and left-lip close-ups](river-stone-appearance-concept.png)

6 December 2026. User requests judging the rise/inlet on the actual River Stone design before CAD. This built-in imagegen appearance mockup uses original-01.png for the authoritative exterior/material/room, v6 boundary and acoustic diagrams for the local feature, and the current shell render for screen/body scale. It shows a seated view, a softly blended raised left bank and a close view of the shaded inner-side inlet. It is a visual concept, not an actual product photograph or a dimensionally exact CAD render. The 1.5 mm rise and 10 x 1.5 mm opening remain the engineering proposal in boundary-contract.json; their exact rendering and visibility are not validated by this image. No approval, print or acoustic performance is inferred.

Generation used the built-in image_gen tool. [Full prompt and reference roles](appearance-concept-prompt.txt). Saved locally in this repo; the original generated file is retained in the Codex image directory. All seven source CAD hashes were rechecked unchanged. No geometry, software boundary or phone seating changes were made for the appearance review.
