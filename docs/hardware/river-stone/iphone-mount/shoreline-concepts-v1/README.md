> **Superseded by [v2: preserve the right opening](../shoreline-concepts-v2/README.md).** The user challenged the mirrored right crop. Do not use the v1 masks, insets or instruction to symmetrise the UI; retained here as design history. Microphone research and the accepted optical-cover permission remain applicable.

# Still Water shoreline concepts

6 December 2026. **Concepts and removable paper masks only. No aperture selected, final CAD changed, or app implementation authorized.** The user reports the visible left notch and visual imbalance after the fit print. The accepted zero-spacer body fit remains valid; this is a new visual boundary study, not a repeat fit test.

**User clarification, same day:** Voice search is the only required front function while docked; front optics may be covered. A separate optical window is therefore not required. This authorizes optical concealment only, not blocking the microphone inlet or accepting an untested acoustic channel. No CAD implementation is requested.

## Three treatments on the current case

![Masks on the passed printed frame](printed-frame-comparison.png)

| Treatment | Character | Retained opening area | Assessment |
|---|---|---:|---|
| A - Quiet shore | Nearly symmetric, softly bowed sides and rounded shoulders | 89.3% | Least intrusive. Best starting point if readable screen area wins. |
| B - Drift pool | A gentle diagonal drift, echoed at the opposite corner | 86.3% | Recommended **paper trial**, not an accepted choice. More water-worn without a local notch-shaped bite. |
| C - Long pool | Continuous, fuller rounded ends | 81.6% | Calm with quiet water, but costs the most useful corner area. Weakest for dense Library browsing. |

Percentages compare the candidate open planar area with the current R6.5 opening, not with actual illuminated pixels or touchable area. All three are centred on the existing aperture: computed area centroid within numerical rounding of (0,0). A and C are symmetric controls; B has restrained diagonal asymmetry with opposing curves that keep its centre balanced. They deliberately trim the right side as well as concealing the left notch. Left trim is at least about 4.36 mm over the provisional central 36 mm notch band. This is a candidate allowance, **not a measured notch envelope**.

[Same treatments on the unchanged full shell v2](concept-comparison.png) and [B at an oblique angle](drift-pool-on-current-shell.png) show the body relationship. These are actual existing mesh renders with a paper-thin concept overlay. Flat facets, stone colour and surface shading are illustrative; the exterior is not being redesigned here. The rendered phone texture does not contain a physical notch, so it cannot prove concealment: check that on the real phone with the paper masks.

## NOW, Library and quiet-water checks

The comparison retains the current app layout to expose its interaction with each boundary. It does not silently reduce or reflow the interface to make a mask pass.

- **NOW:** central artwork/title, transport, voice and volume marks remain visible in these short-title fixtures. The ends of the progress line are clipped increasingly from A to C. Its drawable span should follow the safe visible width rather than the old rectangular canvas. Long titles, status messages and the complete button hit rectangles still need a layout audit. A visible icon alone is not proof of usable edge touch.
- **Library:** A offers the most breathing room. B brings the bottom outer cards/labels closer to the lip; C visibly crowds/crops the lower outside corners. The Back control is near the curved upper-right shoulder. After selection, move navigation and constrain the scrolling viewport to the proposed safe area. Prefer reflow/fewer columns with unchanged type/tap sizes to shrinking every control.
- **Quiet water:** the field can remain full-bleed under every contour. B integrates the diagonal flow most naturally; C feels more like an oval pool. Keep the interaction/note cue referenced to the visible opening, while the water itself fills the physical display. All candidate aperture centres remain at full-screen point (448,207).

The sources are synthetic demo captures from the app-build checkout at `4ab7f1e`, not the older 800 x 480 reference designs. NOW and quiet water are full-panel 1792 x 828 captures after honouring EXIF rotation. Library is a 1510 x 692 content-canvas fixture placed in the current KioskHost layout using assumed landscape safe-area values (44,0,44,21 pt), an extra 8 pt and the existing 1048:480 design aspect. Its peripheral background is illustrative. Actual runtime safe-area values must be read, not hard-coded from this study. No private playback/account capture is included.

## Microphone and sensor checks

**Confirmed by reference:** the front microphone belongs to the receiver/front-sensor assembly at the phone's portrait top, which is the **left short end** in this mount. It must not be confused with the bottom microphones beside the Lightning end, at the **right**, or the rear camera microphone. iFixit's physical disassembly shows the microphone seated in the front panel and identifies ambient-light, proximity and flood-illuminator components in the same assembly. The overview diagram separately labels receiver/microphone, front cameras, rear microphone and bottom microphones. [iFixit repair guide, introduction and steps 28-34](https://www.ifixit.com/Guide/iPhone+11+Earpiece+Speaker+and+Front+Sensor+Assembly+Replacement/128624), [iPhone 11 overview, feature diagram](https://es.ifixit.com/Document/s1SDTF5sGYwkjVoZ/iPhone-11-Overview.pdf).

**Not verified:** precise external inlet coordinates, all optical fields of view, and the acoustic transfer path through the assembled stone. The community STEP has simplified blind grille holes and engraved sensor marks; it is not evidence for a sealed channel. An Apple iPhone 11 dimensional drawing was not obtained. The general location is established, but the final cover cannot be signed off from that alone.

The inspected app uses `AVAudioSession` category `.record`, mode `.measurement`, with no preferred input/data-source selection. That does **not** establish which iPhone 11 microphone is active. Apple documents mode-dependent automatic microphone selection and querying the active route/data source. The app-build handover therefore requests that evidence when a physical device session is available. [Apple audio-session hardware guide](https://developer.apple.com/library/archive/documentation/Audio/Conceptual/AudioSessionProgrammingGuide/OptimizingForDeviceHardware/OptimizingForDeviceHardware.html).

### Acoustic path proposal - not dimensioned or approved

Explore a short, open recess under the left shore, fed from a discreet shaded mouth along the **inner aperture edge**. The route would be:

`room air -> shaded lip opening -> short dedicated recess -> original receiver/front-mic inlet`

The recess must actually meet the original external inlet; a generic cavity elsewhere in the stone is insufficient. No foam, tape, paint, gasket or phone-retention pad may seal it. Preserve a separate open route at the Lightning/bottom-mic end and around the rear-camera microphone. Keep zero-spacer seating: any channel is formed in the cover material, not by lifting the phone. Channel width, depth, roof thickness and any mesh remain unspecified until the inlet is mapped and a representative coupon tested. A paper bridge does not reproduce a printed duct's acoustics.

### Optical access - requirement resolved by the user

After reviewing the trade-off, the user confirms: **voice search is the only required front function; optics can be covered**. Develop the continuous shoreline without a separate camera/sensor window. The earlier alternative of an open recessed sensor bay is no longer required. The removable mask/possible removable final cover remains useful for service.

An opaque shore can block the front/TrueDepth camera, flood illuminator, proximity and ambient-light paths. An air channel does not restore those optical functions. The user accepts that trade-off while docked. Do not rely on the covered ambient-light sensor for automatic brightness; the app-build handover records this dependency without implementing a brightness change. Apple requires an unobstructed TrueDepth camera for Face ID; iPhone 11 also requires portrait orientation for it. [Apple Face ID troubleshooting](https://support.apple.com/en-gb/118243).

The front-microphone inlet must still communicate with room air. Optical permission is not permission to seal the receiver/microphone region. The proposed short shaded channel needs inlet mapping and a representative physical voice test before final CAD adoption.

## Removable paper trials

Use [the three-page A4 PDF](paper-mask-trials.pdf), one page per concept. No 3D print is needed.

1. Print **Actual size / 100%**, with Fit to page off. Check the 50 mm calibration line with a ruler before cutting. Ordinary paper or thin card is sufficient.
2. Cut the outer rectangle and the inner opening. The grey dashed line is the **existing** R6.5 aperture and is not a second cut. Mark its four centre locations on removable tape on the case, then match the template centre ticks to them; do not align to the asymmetric stone exterior.
3. Cut the blue dashed vertical split so the left shore is a separate piece. Tape the pieces only to the printed case, using minimal removable tape. No tape on the phone, receiver/grilles or camera glass; do not wrap the phone ends. Do not add front spacers.
4. Briefly close the left piece for visual assessment. With NOW, Library and quiet water, check the notch has disappeared at normal seating/viewing angles, all corners remain within the lit display, and the exposed display feels centred. B is the suggested first comparison, then A, then C.
5. Check the edge controls, Back, scroll access and readable titles. Do not accept a view solely because the central playback button is visible. A paper trial is more forgiving than a thick printed lip.
6. Lift the left shore completely away for baseline front-audio checks. Baseline voice search with no mask, then with the rest of the mask installed and left shore open, should be compared from the same seated position and speaking level. Record recognition misses as well as perceived sound. Do not claim that this proves the closed-cover channel. Apple also provides separate Voice Memos and front/rear Camera recording checks to distinguish microphone paths. [Apple microphone checks](https://support.apple.com/en-gb/101600).

Return a preferred letter (or A/B blend), any exposed notch/corner at the seated angle, any touch restriction, and whether the open-left mask changes voice search. The user has now confirmed that front optics may be covered. The unresolved functional input is the real microphone route and mounted voice-search result. Retainer pressure, shell acoustics and thermal results are still separate from this visual trial.

## Software boundary handover

The exact candidates are cubic Bezier paths in [boundary-contract.json](boundary-contract.json), also supplied as standalone [A](a-boundary.svg), [B](b-boundary.svg) and [C](c-boundary.svg) SVGs. Coordinates are millimetres about the existing aperture centre, +X right, +Y down, notch left. All three remain inside the passed 138.9 x 63.7 mm R6.5 window.

Using Apple's 1792 x 828 display at 326 ppi gives a **nominal**, centred 139.622 x 64.513 mm panel and 6.4173 UIKit points/mm. The active rounded/notched pixel shape is smaller than that bounding rectangle. The physical registration remains to be checked. [Apple iPhone 11 specifications](https://support.apple.com/en-ie/111865).

Map to full landscape viewport points with `u=(x+69.81104)*6.4173228`, `v=(y+32.25644)*6.4173228`; viewport 896 x 414 pt. Multiply points by 2 for device pixels. Do not use the historical 118 x 54 mm aperture or treat the 1510 x 692 fixture crop as the LCD.

| Candidate | Left / right content inset | Top / bottom content inset | Centred conservative content rectangle |
|---|---:|---:|---:|
| A | 75 pt | 37 pt | 746 x 340 pt |
| B | 88 pt | 43 pt | 720 x 328 pt |
| C | 116 pt | 55 pt | 664 x 304 pt |

These are **total full-screen insets**, not additions to the current safe area. They conservatively inscribe the current 1048:480 canvas aspect with at least a 2 mm physical edge margin, rounding inwards. They are one robust rectangular layout option, not the mathematical minimum inset for every individual control. A curve-aware element audit may recover more useful area without reducing the margin. The printable masks and physical lip still need touch validation.

For each edge use `max(candidateInset, actualUIKitSafeAreaInset + 8pt)`. Then use the larger left/right value on both sides, and the larger top/bottom value on both sides, to centre the conservative content rectangle. Keep background/water full-bleed; content and hit rectangles stay inside the safe region. Preserve readable type and usable touch sizes rather than accepting the current uniform-canvas scaling automatically. Audit NOW long titles, all Library categories/scroll positions, Back, voice states and system overlays; application insets cannot reposition Apple's keyboard/permission UI.

Recommended handover state: **B first paper trial; A area-preserving alternative; no implementation yet.** User selection, actual notch registration, inlet mapping and physical acoustic evidence precede any final CAD/app boundary adoption.

## Checks and reproduction

`tools/shoreline_concepts.py` generates only concept files. The checks establish simple sampled contours, containment within the passed opening, area/centroid and conservative inset calculations. [checks.json](checks.json) records the source CAD hashes; the original shell/frame exports are unchanged. The three PDF pages were rendered with Poppler and visually inspected. No printer, phone microphone, live playback or app source was changed.

Run the script with `--deps` pointing to the existing CAD runtime and `--screens` to the ignored app synthetic capture directory; add `--render` for the unchanged-mesh comparisons. It uses VTK, NumPy, Shapely, Pillow and ReportLab. Screenshots remain in ignored local storage; only the labelled synthetic concept boards are published.
