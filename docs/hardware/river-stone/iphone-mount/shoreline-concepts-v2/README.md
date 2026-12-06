> **B refined in [v3](../shoreline-concepts-v3/README.md):** user prefers B but finds its right side too square. v3 keeps B's left sweep and softens the right with a smaller crop. Use v3 for the next B trial; retain these alternatives as history.

# Shoreline revision: preserve the right opening

6 December 2026. **Concepts only; no final CAD or app edits.** This replaces v1 following the user's challenge to its unnecessary right-side crop. The hidden phone does not require equal bezel overlap at both ends. Judge the visible aperture and UI against the stone, not against the phone's concealed centreline.

![Previous and revised B](right-edge-recovery.png)

## Revised boundaries

All three retain the passed **right edge at x = +69.45 mm**, its **R6.5 corners**, and the original top/bottom limits at y = +/-31.85 mm. Shaping is confined to the left shore and its transitions. Nominal phone-edge overlap remains **6 mm on the right**. Zero-spacer fit and the existing frame/shell meshes are unchanged.

| Candidate | Treatment | Retained aperture area | v1 comparison |
|---|---|---:|---:|
| A - Quiet left shore | Smallest intervention around the notch | 96.7% | 89.3% |
| B - Drifting left shore | Longer, asymmetric sweep into the upper-left corner | 95.7% | 86.3% |
| C - Fuller left shore | Broader rounded left end | 94.7% | 81.6% |

These are planar opening areas relative to the passed 138.9 x 63.7 mm R6.5 aperture, not lit-pixel or usable-touch percentages. A is the area-first control; B tests a more organic left transition. None is selected. Left concealment over the provisional central 36 mm notch band is about 4.0-4.2 mm beyond the old opening edge; confirm the real notch with paper rather than treating that band as measured hardware.

[Three concepts on the passed frame](printed-frame-comparison.png), [on the unchanged shell](concept-comparison.png), and [B at an angle](drift-pool-on-current-shell.png) retain the current app scale. The right corners are no longer sacrificed to echo the left. The whole phone/window has not been shifted to manufacture a centred result.

The resulting area centroids lie right of the phone centre: A +2.28 mm, B +2.93 mm, C +3.63 mm. This is expected. Use the visible opening as an optical reference and arrange the UI within its usable region. At final design stage the aperture's placement within the stone can be judged separately; moving the phone would require renewed internal-clearance checks. No such move is made here.

## Screen checks

- **NOW:** the right progress-line end and right-side control clearance recover their original space. Only the left sweep adds occlusion; B/C may still shorten the left end of the progress line. The central display does not need a matching right margin merely because the notch is on the left.
- **Library:** the right outside cards and Back recover the passed opening. A retains most room at the left; B/C still require checking the leftmost header/card corners. The correct response is local positioning or a curve-aware viewport, not mirrored margins or automatic whole-app shrinkage.
- **Quiet water:** fill the full opening. B provides the asymmetric shoreline effect with much more water visible than v1. A cue can reference the visible aperture centre; it need not be centred on the hidden phone.

These are visual fixture checks, not physical touch passes. The synthetic screenshots remain those reviewed at app commit 4ab7f1e: NOW and water use full-panel captures; Library's content fixture is placed at the current KioskHost scale with its background edges extended illustratively. Exact runtime safe areas, long titles, scrolling and complete hit rectangles still need app review after selection. The screenshot texture has no physical notch; only the paper trial can demonstrate concealment on this phone.

## Proposed software contract

[boundary-contract.json](boundary-contract.json) contains the exact cubic paths, centroids, safe rectangles and three vertical content bands. [A](a-boundary.svg), [B](b-boundary.svg), [C](c-boundary.svg) are metric SVG outlines. Origin remains the old aperture centre, +X right, +Y down, notch left. The established nominal panel mapping is unchanged: 1792 x 828 pixels / 896 x 414 points, 6.4173228 pt/mm, centred 139.622086 x 64.512883 mm display bounding rectangle. Physical registration remains provisional.

**Withdraw v1's instruction to symmetrise the insets.** Use each edge independently: `max(hardwareInset, actualUIKitSafeAreaInset + 8pt)`. Do not copy the left inset onto the right. Keep background full-bleed and preserve readable text/touch sizes. UIKit may itself report symmetric safe areas; that is a separate system constraint, not a reason to crop the physical screen.

| Candidate | Left | Right | Top | Bottom |
|---|---:|---:|---:|---:|
| A | 54 pt | 19 pt | 31 pt | 31 pt |
| B | 91 pt | 19 pt | 31 pt | 31 pt |
| C | 109 pt | 19 pt | 31 pt | 31 pt |

These are total hardware insets for a conservative **55 mm-high rectangle**, with at least 2 mm clearance from the aperture; they are not added to OS safe areas. Unlike v1, they do not force symmetry or the old canvas aspect. They are a simple fallback, not a mandate to give every row the upper-left shoulder's margin.

The band contract recovers more width. For **B**, upper/middle/lower left insets are **91 / 56 / 65 pt**; right insets are **19 / 16 / 19 pt**. The corresponding full-screen vertical intervals are approximately **30.52-97.91 / 97.91-316.09 / 316.09-383.48 pt**. A control spanning bands must satisfy the union of their constraints over its entire hit rectangle. Exact paths govern any finer layout. Actual OS insets remain a floor. For example, an actual right safe-area value of 44 pt plus the existing 8 pt gives 52 pt, unaffected by the candidate's smaller right hardware margin.

Visible area-centroid references in full-screen points: A **(462.65,207.00)**; B **(466.83,208.10)**; C **(471.27,207.72)**. These are visual references, not instructions to translate every element blindly. Align composition to the visible opening while keeping complete hit rectangles inside the available region. No app implementation is made or authorized by this handover.

## Paper and acoustic checks

Use [the revised three-page PDF](paper-mask-trials.pdf), **Actual size / 100%**, and verify its 50 mm line. It supersedes the v1 masks. The dashed R6.5 outline is the existing opening used for registration; the right side now coincides with it. Match the centre ticks to the original aperture, cut the inner/outer lines, and tape only to the case. The blue split makes the left shore removable. No front spacers or tape over microphone/grille openings.

Compare NOW, Library and quiet water at the normal seated angle. Report preferred left shape, notch/corner exposure and any awkward edge touch. The body fit is already passed and does not need retesting just for this paper comparison.

The user permits covering front optics; voice search is the required front function. The [v1 microphone research and short shaded-channel proposal](../shoreline-concepts-v1/README.md#microphone-and-sensor-checks) remain applicable. Front microphone location is established at the left receiver/sensor assembly, but precise inlet mapping, the app's selected microphone and the assembled acoustic path are not verified. A successful open-left paper test would not prove a closed printed channel. No sensor window is required, but the microphone must still communicate with room air. Serviceability and the passed rear-loaded zero-spacer seating remain requirements.

## Verification

The generator checks simple contours, containment within the passed opening, independent safe rectangles and band rectangles with a 2 mm geometric margin. Right R6.5 arcs use four cubic segments per quarter with less than 0.000001 mm radial approximation error; containment uses a 0.00001 mm numerical tolerance. These are concept representations, not regenerated CAD. Source CAD hashes are recorded in [checks.json](checks.json). The frame/shell exports remain byte-for-byte unchanged. PDF pages are rendered and inspected before delivery; no printer or phone is contacted.

`tools/shoreline_concepts.py` now produces v2. Historical v1 files remain intact apart from their superseded notice; the v1 generator can be recovered from commit 8c23b60. Exact v1 boundary files are retained for the before/after comparison.
