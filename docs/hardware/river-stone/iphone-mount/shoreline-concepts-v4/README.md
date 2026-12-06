> Superseded by [v5 flowing top/bottom refinement](../shoreline-concepts-v5/README.md). Historical right-end translation preserved.

# B Drift pool: translate the right end intact

6 December 2026. The user specifies **B Drift pool** and asks to move the entire right-hand profile to the dotted perimeter without changing either end shape. This revision uses the original named B from `shoreline-concepts-v1`, not the redesigned ends in v2/v3. Concept only: no final CAD or app implementation.

![Original B and the same curve moved outward](right-end-translation.png)

## Exact change

- The original left-hand profile is unchanged.
- The entire original right-hand profile is translated **4.359589 mm right**, with no rotation, scaling, radius change or reshaping.
- Only the two adjoining top/bottom spans lengthen. Their endpoint handles move with the right profile, preserving tangent continuity.
- The right curve's outermost point now reaches **x = +69.45 mm**, the dotted boundary of the already-passed 138.9 x 63.7 mm R6.5 aperture. The dotted line is not a new measurement of the actual illuminated-pixel perimeter.
- The curved shoulders naturally remain inward of that line. Making every point coincide with the dotted perimeter would change the curve, contrary to the user's instruction.

The visible opening now retains **89.3%** of the passed aperture area, compared with **86.3% for the same original B**. This is not an area comparison against v2/v3, which used different end shapes. The intended improvement is reclaiming the unnecessary right-side offset while preserving B's chosen geometry, not silently redesigning its shoulders again.

[NOW, Library and quiet-water comparisons](printed-frame-comparison.png) keep the current app layout unchanged. [The same concept on the current shell](translated-b-on-current-shell.png) uses the existing shell mesh. No phone, retainer or shell geometry is moved. The initial body fit and zero-spacer decision remain valid; there is no new physical pass.

## App boundary handover

Use [boundary-contract.json](boundary-contract.json) and [b-boundary.svg](b-boundary.svg). Original B has twelve cubic segments: left end 8-11 is identical; right end 2-5 receives the same translation at every control point; only joining spans 1 and 6 are lengthened. Spans 0 and 7 are also unchanged. These invariants are asserted in the generator.

The nominal screen mapping remains 896 x 414 pt / 1792 x 828 px, aperture-centred mm, +X right and +Y down, 6.4173228 pt/mm. The visible area centroid is approximately **(461.95,207.03) pt**; it is a composition reference, not a command to blindly translate the entire UI.

Retaining original B's safe vertical span, the conservative total hardware insets become **L88 / R60 / T43 / B43 pt**, versus the original B's symmetric L88/R88. Thus the simple safe rectangle gains **28 pt of width on the right**. Do not reintroduce symmetric margins. Apply `max(hardwareInset, actualUIKitSafeAreaInset + 8pt)` independently to each edge, with full-bleed backgrounds.

For local layout, the upper/middle/lower band limits are L/R **88/52**, **62/34**, **80/60 pt**, over full-screen Y **43-97.91**, **97.91-316.09**, **316.09-371 pt**. These incorporate a 2 mm geometric margin; a complete hit rectangle spanning bands must meet all applicable bounds. Curve-aware layout can use the exact contour rather than shrinking the whole application. Existing short-title NOW content, Library right-hand cards/Back and quiet-water fixtures are reviewed visually; long titles, scrolling and physical edge touch are still checks for the chosen boundary.

This handover replaces v3's reshaped-right proposal. It is a concept revision, not authorization to implement the app or final CAD. Sources and fixture-registration limitations remain as recorded in the earlier packages; the rendered texture does not contain a physical notch.

## Revised paper trial

Use the [single-page B mask](paper-mask-trials.pdf), printed at **100% / Actual size**. Verify the **50 mm calibration line**. The original R6.5 boundary is dashed for registration and the moved right-hand profile reaches it. Match the centre ticks to the existing opening; cut the inner/outer lines and tape only to the case. The left section remains removable at the blue split. No front spacers or tape across microphone/grille openings.

Front optics may be covered by the user's explicit decision; voice search still requires an effective acoustic route. The [existing inlet research and proposed shaded channel](../shoreline-concepts-v1/README.md#microphone-and-sensor-checks) remain unverified on the assembled enclosure. This translation does not establish acoustic performance, exact notch concealment or finger clearance.

## Verification

Checks assert the exact original left profile, rigidly translated original right profile, tangent continuity, containment within the passed opening, and safe content rectangles/bands. Rightmost X is calculated from the cubic derivative extrema, not just mesh samples. [checks.json](checks.json) records these invariants and unchanged source CAD hashes. The calibrated PDF is rendered and inspected before delivery. Historical packages remain available, but v4 is the active B proposal.
