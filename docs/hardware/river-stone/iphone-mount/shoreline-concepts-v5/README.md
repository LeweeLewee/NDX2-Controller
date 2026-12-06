> **Superseded for concept review:** [v6 local left correction and acoustic passage](../shoreline-concepts-v6/README.md). v5 remains the unchanged right/top/bottom reference.

> **Actual-notch check, 6 December 2026:** [Apple dimensioned review](../notch-microphone-review-v1/README.md) supersedes the illustrative notch below. Current v5 leaves about 0.36 mm maximum black-notch exposure; the front-mic port is covered with no verified exterior acoustic route. Do not treat this boundary as complete.

# B Drift pool: flowing top and bottom

6 December 2026. The user rejects unnecessary top/bottom masking and clarifies that these edges should flow naturally rather than become dead straight. This v5 proposal supersedes v4; concept only, no final CAD or app implementation.

![Previous and revised B](flowing-height-comparison.png)

The two top spans and two bottom spans now form shallow cubic bows, reaching y=-31.85/+31.85 mm at their central junctions. Each joins the unchanged shoulder with the same tangent direction. Original B left-end segments 8-11 remain exact; right-end segments 2-5 retain their v4 translation of +4.359589 mm and unchanged shape. There are no straight top/bottom cuts and no new mirrored side crop. The centre gains approximately 1.05 mm per edge versus v4. The aperture retains 90.7% of the passed opening, up from 89.3%.

The limit remains the passed 138.9 x 63.7 mm R6.5 aperture, not an independently measured active-pixel boundary. Zero-spacer seating, shell and retainers remain unchanged. The contour is inside that aperture and tangent-continuous; all seven CAD hashes match v4. No physical fit, touch or acoustic pass is inferred.

[NOW, Library and quiet-water comparisons](printed-frame-comparison.png) retain the existing app layout. [Shell view](flowing-b-on-current-shell.png) uses the current unchanged CAD. Short-title NOW content and quiet water retain more background near the centre. Library edge controls and long titles still require layout against the proposed boundary and physical touch review; these fixtures do not prove usability.

## Paper trial

Print [paper-mask-trials.pdf](paper-mask-trials.pdf) at Actual size / 100%, check the 50 mm scale, cut the white opening and align the dashed passed opening/centre ticks. Tape to the case only. The left shore is removable for comparison. No spacers; do not seal the receiver with paper or tape. Front optics may be covered by user decision; effective voice pickup and an enclosed microphone path remain unverified.

## App-build boundary

Use [boundary-contract.json](boundary-contract.json) and [b-boundary.svg](b-boundary.svg), replacing v4. Full-screen mapping remains 896 x 414 pt, x/y aperture-centred mm. Visible centroid is (461.99,207.00) pt.

The broad safe rectangle remains L88/R60/T43/B43 pt because unchanged shoulders limit its full width. These are not universal visible-screen margins. Full-bleed backgrounds use the complete aperture; local content can use the recovered upper/lower centre bands below. Apply actual UIKit safe-area requirements independently per edge; do not mirror or sum padding. All band rectangles include a provisional 2 mm contour clearance. Preserve hit-target sizes and use the exact contour for controls spanning multiple bands.

| Band | Full-screen Y (pt) | Left inset (pt) | Right inset (pt) |
| --- | --- | --- | --- |
| upper_cap | 27.31-43.00 | 141 | 142 |
| upper | 43.00-97.91 | 88 | 52 |
| middle | 97.91-316.09 | 62 | 34 |
| lower | 316.09-371.00 | 80 | 60 |
| lower_cap | 371.00-386.69 | 170 | 113 |

No final CAD or app implementation yet. Review the physical mask, notch concealment and microphone route before adopting the boundary. Existing microphone research remains in shoreline-concepts-v1.


## Screen boundary / black-area review

[Dimensioned screen overlay](screen-boundary-overlay.png) distinguishes the nominal lit-panel edge (blue dashed), the passed R6.5 aperture (grey dotted), and the unchanged v5 opening (green). Orange is additional masking inside the passed aperture. Top/bottom additional cover is effectively zero centrally, 0.40-0.87 mm at x=+/-30 mm, and 1.58-2.61 mm at x=+/-50 mm. The existing passed aperture itself is about 0.406 mm inside the nominal lit edge along top/bottom; include that when reporting total screen cover. These are contour intersections, not measurements from a rendered image; values are recorded in screen-overlay-measurements.json.

[iPhone black-area schematic](iphone-black-area-review.png) shows inactive hardware separately from drawable safe-area padding. The nominal display is 139.622 x 64.513 mm from [Apple's 1792 x 828 / 326 ppi specification](https://support.apple.com/en-ie/111865); rounded corners use the existing derived R6.47 approximation from the September handover. No inactive top/bottom strip is exposed in this centred model. Actual display registration remains unmeasured.

The physical notch outline is NOT in the CAD or screenshot fixtures. The black-area drawing explicitly uses an illustrative 5.5 mm depth / 35 mm span, not measured geometry: a small black sliver remains for that assumption. The v5 left-centre coverage is about 4.8 mm from the nominal lit-screen edge, so complete notch concealment is not established. Do not turn this illustration into an asserted actual notch dimension or automatically modify the design to match it. The real-phone paper trial remains necessary.

The purple dashed example safe rectangle uses the earlier illustrative landscape insets 44/0/44/21 pt, not a runtime measurement. iOS safe-area padding is drawable screen; backgrounds can extend across it ([Apple documentation](https://developer.apple.com/documentation/swiftui/adding-a-background-to-your-view)). Black app padding is therefore distinct from the physical black bezel/notch. No aperture, CAD, software insets or app implementation changes in this review.
