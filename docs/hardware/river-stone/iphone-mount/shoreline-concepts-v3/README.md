> **Superseded by [v4: translate original B intact](../shoreline-concepts-v4/README.md).** The user wants the original B Drift pool end shapes preserved, with the right end moved to the dotted aperture limit. v3 reshaped the right end unnecessarily.

# B refinement: a lighter right shoreline

6 December 2026. User prefers B but finds v2's right side too square. This revision keeps **B's left sweep exactly unchanged** and restores a gentle organic curve on the right without mirroring the left concealment. **Concept only: B is the preferred direction, but this exact refinement is not yet accepted for final CAD or app implementation.**

![Before and after](right-shore-refinement.png)

## Visible boundary

The right edge bows gently, with unequal upper and lower shoulders flowing into shallow top/bottom curves. All curve joins have matching tangent directions. The new contour remains inside the passed 138.9 x 63.7 mm R6.5 opening; the existing frame and shell CAD are unchanged.

- Left notch concealment is the same as v2 B: at least about 3.97 mm beyond the old aperture edge over the provisional central 36 mm band.
- Right concealment at mid-height adds only **0.43 mm** beyond the passed edge, equivalent to about **6.43 mm total overlap from the phone exterior** at that height. The corners curve farther inward, rather than cutting the entire end back equally.
- Retained planar opening area is **93.2%**, compared with v2 B's 95.7% and the original mirrored B's 86.3%. These percentages refer to aperture area, not actual illuminated pixels or accessible touch area.
- The contour is not translated to force centring on the hidden phone. Its visible area centroid is approximately **(458.59,208.71) pt** in the nominal 896 x 414 pt viewport. Use this as a composition reference, not a blind UI translation.

[NOW, Library and quiet-water comparison](printed-frame-comparison.png) shows the same current app scale against old/new B. [Refined B on the unchanged shell](refined-b-on-current-shell.png) shows its body relationship. These are actual mesh renders with a concept mask overlay, not final CAD revisions. Synthetic screen fixtures and nominal panel registration have the same provenance/limits as [v2](../shoreline-concepts-v2/README.md).

## Screen checks

**NOW:** central content remains visible in the fixture. The right shoulder adds some corner shaping without the original large uniform right crop. The right progress-line end remains visible; check its left end and complete edge-control hit rectangles after selection.

**Library:** the upper-right Back region and the lower-right card now need the rounded-boundary check, but the middle right edge remains close to the passed position. Local edge constraints are preferable to mirroring the left margin or shrinking the whole UI. Long names, all categories and scrolling remain untested physically.

**Quiet water:** the small bow and unequal shoulders remove the square-ended impression while leaving the stronger concealment sweep on the left. Field rendering stays full-bleed.

## Proposed app boundary

[boundary-contract.json](boundary-contract.json) and [b-boundary.svg](b-boundary.svg) replace the v2 B boundary for review. The origin/nominal physical-to-pixel mapping is unchanged: aperture centre, +X right, +Y down, notch left; 6.4173228 points/mm in a 896 x 414 pt full-screen viewport. Exact contour coordinates govern layout; do not symmetrise the margins.

With a 2 mm geometric margin, a conservative 55 mm-high rectangle has **total** hardware insets `(L,R,T,B) = (91,61,31,31) pt`. This is a fallback rectangle, not a demand to give all rows the corner margin. The band limits are:

| Band | Full-screen Y interval | Left inset | Right inset |
|---|---:|---:|---:|
| Upper | 30.52-97.91 pt | 91 pt | 61 pt |
| Middle | 97.91-316.09 pt | 56 pt | 22 pt |
| Lower | 316.09-383.48 pt | 65 pt | 57 pt |

Combine each edge independently using `max(hardwareInset, actualUIKitSafeAreaInset + 8pt)`. A complete hit rectangle spanning bands must satisfy all relevant boundaries. Full-bleed background is independent of these content constraints. Preserve type and touch sizes; no app code is changed here.

## Paper trial and remaining physical checks

The [single-page revised B mask](paper-mask-trials.pdf) supersedes the earlier B paper trial. Print **Actual size / 100%**, check the **50 mm calibration line**, and align to the original aperture's centre ticks/dashed outline. Cut the inner/outer lines; tape only to the case. The left shore remains removable at the blue split. No front spacers, tape over inlet/grilles, or new 3D print is needed for this comparison.

User permission to cover front optics remains. Voice search still requires an effective acoustic path; [the microphone research and shaded-channel proposal](../shoreline-concepts-v1/README.md#microphone-and-sensor-checks) remain provisional. This contour revision does not establish actual notch concealment, inlet coordinates, selected microphone, closed-channel performance or finger access. Preserve rear service access and the passed zero-spacer body fit.

## Verification

The generator checks contour validity, containment within the passed opening, matching tangent directions at every join, and conservative rectangle/band clearance. [checks.json](checks.json) records unchanged source CAD hashes. The PDF was rendered and visually inspected. No printer, live phone, app source, final frame or shell CAD was changed. The generator now produces v3; earlier output packages remain historical.
