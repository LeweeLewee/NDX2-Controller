# D043 display and presence acceptance

Default sequence from last touch on NOW: controls hide after 8 seconds, water starts
at 45 seconds, app goes dark at 120 seconds. Display settings can change both delays;
water choices are limited to less than the selected dark timeout. When reducing the
dark timeout below the current water delay, the app selects an earlier water delay.
Existing palette, brightness and timeout preferences migrate without a reset.

The revised Presence uses a luminous riverbed artwork and soft asymmetric reflected
light, with a bounded 12 fps Canvas timeline. It retains configured app brightness;
the hidden 25% cap and geometric ripple rings in build 34 are removed. Paused/stopped/stale state is quiet; fresh playing state
uses the selected palette. Reduce Motion freezes a representative composition.
There is no room sensor, microphone capture or new bridge traffic per frame.

The app renders black and sets minimum brightness at the configured deadline even
when iOS Auto-Lock is Never. Physical LCD power-off is not claimed: iOS controls
locking. Choose a duration under iPhone Settings > Display & Brightness > Auto-Lock.
The app releases its idle hold at Dark. Configured brightness returns on wake;
previous system brightness returns when leaving Still Water.

## Phone acceptance after TestFlight installation

1. Keep the existing pairing. Open NOW and touch once, then leave it untouched.
   At about 45 seconds water replaces the player; at two minutes it goes dark.
2. Tap the water once, then repeat from Dark: the interface returns, the same track
   remains selected and no playback/volume action occurs from the waking touch.
3. Pause using the normal control and wait for Presence: quiet water appears.
   Resume and confirm the music continues independently when the display rests.
4. Open Display via the background long press > Display. Select 15 seconds for
   Quiet water and 30 seconds for Go dark. Return to NOW and verify both timings.
   Restore 45 seconds/two minutes and confirm values survive an app restart.
5. Let an album or Library page go dark. Wake once: the same page, scroll context
   and retained artwork return; artwork refresh must not blank the page.
6. Switch away while water is showing and return. Check normal brightness,
   connection and artwork retention. With Reduce Motion enabled in iOS, water
   should be static. Disable it again if animated water is preferred.
7. Brief regression: Pause/Resume, Next/Previous and one bounded volume step;
   Library navigation/prefetch and automatic trust must remain intact.

Physical power draw, battery life and exact system lock delay require phone
measurement; simulator rendering and timed model tests cannot establish them.

## Validation

Source `8f77bc3`, tag `ios-preview-live-2026-12-05-presence`, passed
[workflow 47555435873](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47555435873):
88 native unit/snapshot/UI tests, six additional iOS 26 TLS/trust tests, the unsigned
device archive and signed upload. Apple received **0.1.0 (34.1.0)** at 18:57 UTC on
5 December. Apple processing completed; the existing Naim NDX2 Controller TestFlight group
is assigned and Apple shows **Testing**.

179 Python tests, five Node navigation tests and six silent fixture demo stages
passed locally. New checks cover exact 45/120 boundaries, timer reset only on input,
wake-contact consumption/fresh snapshot, secondary context and artwork retention,
preference migration, quiet/stale state, brightness restoration and no polling while
dark. All 60 captures are covered: 48 pixel-identical to build 33, five changed
captures inspected, and seven new presence/dark captures inspected. No new layout
regression was found; the Artist and Find interaction differences are transient
system chrome/caret capture differences. Existing safe-area geometry remains intact.

Evidence is in ignored `local/ios/review-presence/`: native/baseline archives,
extracted test summaries, named captures and visual-comparison.json. Native artifact
15948361264 SHA-256: `5981462d44e6d113756a5fec1291750a82bf5793a46f1fde2d90ac3d6e7db69b`.
Physical phone acceptance, power draw and battery life are not yet established.

## Phone feedback and organic redesign

The user tested 34.1.0 and confirmed Presence appears, but rejected its excessive
darkness, geometric ripples and aesthetic standard. This establishes the transition,
not acceptance of all timing, wake, physical locking or power checks above.

The next iteration replaces generated oval geometry with original bundled natural
riverbed artwork, tinted in the selected palette, plus slowly shifting translucent
reflections. The stone bed remains still. Reduce Motion freezes the reflections.
The image is bundled (2.3 MB compressed, about 6.3 MB decoded) and never fetched from
the bridge. There is no per-frame image decode or network operation. Native rendering,
release status and revised phone acceptance will be recorded after verification.

### Native visual correction before distribution

Source `2c0903f`, run 47557825235, passed all 88 native tests, six modern TLS tests
and the device archive. Native captures exposed visible edges on the light ribbons.
Build 35.1.0 is therefore not assigned to testers. Source `8f5b886` adds one soft
blur to the reflected-light layer only, keeping the riverbed crisp; a second native
validation/release is running as 47559076117. No source image editing is involved.

### Focused phone retest for the organic revision

1. Leave NOW untouched until Presence. At the existing app brightness, judge the
   riverbed from the normal seated viewing distance: texture should remain visible.
2. Watch for 15-20 seconds. Reflections should move slowly and softly, with no sharp
   rings, light-band edges, abrupt pulses or movement of the stone bed itself.
3. Tap once to wake. The current track and playback must remain unchanged. Let it
   rest again and confirm the configured dark deadline still produces black.
4. If desired, compare sage/sand/slate while playing; paused/stopped uses neutral sage.
   Reduce Motion should hold the reflections still.

A phone aesthetic pass is required; simulator success does not establish the quality
of motion or readability in the user's room. Battery/power measurements remain open.

### Final corrected candidate

Source `8f5b886`, tag `ios-preview-live-2026-12-05-organic-presence-r2`, passed
[run 47559076117](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47559076117):
88 native tests, six additional iOS 26 trust tests and the unsigned device archive.
All 60 native captures are covered: 52 pixel-identical to the first organic iteration,
five revised presence captures inspected in all palettes/full-phone, and three
interaction captures inspected (transient system chrome only). The visible hard
light-band edges found in the first iteration are removed; there are no circular
wave outlines. Dark, display controls and ordinary app layout remain intact.

Artifact 15949632681 SHA-256:
`07ceb8a691d0a2c4f2b5f4dfe95e4d252bfc2e09562245ea56dd6d31747dff34`.
Evidence: ignored `local/ios/review-organic-presence-r2/`, compared with
`local/ios/review-organic-presence/` and the reviewed build 34 baseline.
Build 36.1.0 uploaded successfully at 19:37 UTC on 5 December 2026; Apple processed
it and the existing Naim NDX2 Controller TestFlight group was assigned. The build
row visibly shows Testing. Build 35.1.0 remains unassigned.
Phone aesthetic acceptance and animation quality in the room are still open.

**6 December build 36.1.0 phone feedback:** quiet-water design is much better;
tap-to-wake and the configured dark-screen timeout PASS. Presence appears static
with iOS Reduce Motion explicitly OFF. Motion acceptance FAIL; the earlier still
captures did not establish motion. Preserve the accepted riverbed, brightness and
wake/timing behaviour. Revised reflections travel further with clearer contrast,
and a periodic 12 fps clock drives them only while active and motion is allowed.
Native validation now includes a six-second foreground frame-difference check and
four timed phases in each palette. Native results, visual review and next TestFlight
assignment are pending. No bridge, pairing, trust, Windows fallback or live commands.
### Motion correction acceptance

Preserve the phone's build 36 wake and dark-timeout passes. For the motion revision,
watch one recognisable stone for 10-15 seconds: the stone stays fixed while soft
light moves across it. There should be no abrupt brightness pulse, sharp light
edge or whole-image pan. Check again after waking and letting NOW idle a second
time. Reduce Motion ON intentionally freezes Presence; OFF permits movement.
The native elapsed-frame test samples only central water, excluding system chrome.
Its numerical threshold establishes changing rendered pixels, not the subjective
quality or visibility of motion at seated distance. Timed palette frames support
visual review; physical motion acceptance remains open until the user reports it.
**6 December approved musical clue:** user selected the first engraved-note
preview with only gentle edge softening, then authorized using it with gentle
water movement and releasing the next TestFlight build. The exact selected PNG
is bundled; heavier weathered alternatives are rejected. Build 37 is motion-only
and is not the requested combined release; keep it unassigned. Candidate motion
source 31f9530 passed 89 native tests and six trust tests, including the live
six-second frame check; final combined native visual and motion evidence pending.

**6 December combined Presence beta released:** source `f6720e4`, tag
`ios-preview-live-2026-12-06-presence-note`, passed [run 47641057676](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47641057676):
89 native tests (83 unit/snapshot and six UI), six additional iOS 26 trust tests,
unsigned device archive and signed upload of **0.1.0 (38.1.0)**. All 73 captures
are covered: 53 pixel-identical to reviewed build 36 and 20 changed/new captures
inspected, including all 12 timed palette phases and the full-phone six-second pair.
The approved note remains readable with gently softened edges; reflected light
moves across stationary stones. The actual foreground test measured mean channel
delta 14.73/255 and 84.40% changed central samples over six seconds. These establish
rendered motion, not physical-phone aesthetic acceptance. Apple processing completed;
build **38.1.0** is assigned to the existing **Naim NDX2 Controller TestFlight**
group and visibly shows **Testing**. Intermediate build 37 remains unassigned.
Pairing, Pi bridge, Windows fallback, wake rules and dark timeout are unchanged.
No live commands or bridge/firmware/route changes. Phone check: watch the note and
surrounding water for 10-15 seconds, then verify wake and the configured dark deadline.

Native artifact 15984626324, SHA-256:
`23217aaec55406a907bdf68a38109206138c8cc5f1b26be6ee56a540ecd6b43e`.
iOS 26 trust artifact 15983833765, SHA-256:
`9f104bb81caa4fb5d605f3091921ab0187336210431935e7f0741d64f2e454b3`.
Ignored evidence: `local/ios/review-presence-note/` (captures, comparison and motion
measurements). Twelve fixed phases span 0/4/8/12 seconds in sage, sand and slate;
adjacent phases differ by 8.34-13.24 mean RGB levels. Full-phone note remains inside
the visible lower-central stone. Artist/Find interaction captures were also reviewed;
no layout defect was observed. Other screens including Dark match build 36 pixels.
Bundled asset is now 2.05 MB compressed, approximately 6.3 MB decoded. Animation
remains bounded at 12 updates/second and stops in Reduce Motion/static review states.
Physical motion quality, seated-distance readability and power usage remain open.

## Coherent refraction candidate — 6 December 2026 (not released)

User feedback after build 41: the approved still's caustics look natural, but the
four moving ribbons and three radial glows suggest additional independent lights.
This candidate removes those overlays. It keeps the approved riverbed PNG exactly
unchanged (SHA-256 `3af9fa8a9ed1ebe86c32c93d0b745a5a9b83b733ac1d5ba451fc73714778a111`).

`PresenceLightMask` derives and caches a 1024 × 469 light-only approximation from
that image: two blurred luminance scales isolate bright caustic crests while
rejecting fine stone grain. A feathered exclusion protects the engraved note's
bevel from being mistaken for illumination. The source texture is never displaced.
`PresenceRefraction.metal` subtracts that lighting at its original position and
adds the same lighting sampled through a single continuous, directional water
field. Both harmonics belong to that field; there are no moving light origins,
new projected patterns, camera drift or stone transforms. Displacement is bounded
by 7.8 mask pixels and the motion repeats continuously every 24 seconds at 12 fps.
This is an image-based approximation of refraction, not a recovered 3D scene or
ray-traced physical simulation.

Palette treatment, tap-to-wake, timeout, idle state transitions and the aperture
are unchanged. Reduce Motion uses the unanimated approved lighting (phase zero).
Failure to build the mask falls back to the still. The derived mask is cached for
the process and never re-extracted per animation frame. The shader performs two
filtered light-texture samples per pixel; native resource measurements remain due.

Review artifacts in the candidate worktree's ignored folder:
`local/presence-refraction-review/`:

- `coherent-water-prototype.mp4`: 24-second, 800 × 366 algorithm preview; 604 KB.
- `index.html`: self-contained interactive WebGL preview, original-light hold
  comparison, timeline and all three palettes.
- `phase-contact-sheet.jpg`: inspected phases 0, 4, 8, 12, 18 and 23.9 seconds.
- `derived-light-mask.png`: inspection of the extracted existing light crests.
- `coherent-water-prototype.gif`: same loop, much larger; prefer the MP4.

Reproduce using `python tools/preview_presence_refraction.py --gif` (Pillow).
The preview uses Pillow filtering / browser colour handling, whereas native uses
Core Image / SwiftUI / Metal. Video palette treatment is approximate. These are
**prototype artifacts, not native captures**. Browser opening of the local HTML
was denied by browser URL policy, so interactive browser operation was not tested.
Representative rendered frames were inspected directly. The 6-second prototype
mean RGB delta is approximately 0.86/255; the guarded note centre is unchanged,
and the final-frame-to-first-frame mean difference is 0.03/255.

Validation completed: generated Xcode project consistency, all 11 offline iOS
project/distribution tests, unchanged approved asset digest, and `git diff --check`.
The build generator now includes `.metal` files in the Sources phase. Native
shader compilation, texture alignment/colour-space comparison, all-palette native
captures, first-use mask timing, GPU/energy use and iPhone aesthetic acceptance
are **pending**. The existing whole-region UI motion assertion was not weakened;
its >1/255 mean threshold may reject this deliberately local movement. Inspect
native captures and use meaningful caustic-region/stationary-note evidence before
changing that assertion. No TestFlight release or remote branch push was made.

Apple API references:
[Shader image arguments](https://developer.apple.com/documentation/swiftui/shader/argument/image(_:))
and [colour effects](https://developer.apple.com/documentation/swiftui/view/coloreffect(_:isenabled:)).

### Revised motion preview — 6 December 2026 (preview only)

The user could not perceive movement in the first coherent-water prototype.
Decoded MP4 frames do differ, but the earlier narrow band-pass only moved a small
part of each baked caustic crest. The broad component stayed fixed; the mean
change was approximately 1/255 over six seconds after encoding. Merely claiming
that the timer advances would not resolve that design failure.

`tools/preview_presence_refraction_v2.py` makes a stronger, **preview-only**
proposal. It replaces that narrow extraction with a smoothed morphological
bright-ridge estimate: 2.5-pixel pre-blur, 25-pixel minimum then maximum opening,
and 1.2-pixel smoothing of the extracted light. High-frequency mineral grain
remains in the stationary residual. The same original lighting is reconstructed
at unity gain through one directional field, with harmonics of 6 and 1.8 mask
pixels and an 18-second continuous cycle. There are still no independently moving
light origins, synthetic caustic overlays, image/camera translations or moving
stones. The feathered engraved-note guard remains. This remains an image-based
lighting estimate; some natural surface highlights cannot be definitively
separated from water caustics without a depth/material/light model.

The original/native candidate source is unchanged. **Do not treat this preview
as an approved native implementation or ship it before visual acceptance and
native validation.** No app, project, shader, bridge or release files were changed
for this revision.

Revised review files are in `local/presence-refraction-review-v2/`:

- `coherent-water-revised.gif`: 720 × 394 including external timer/progress bar;
  108 frames, exactly 18 seconds, continuous loop; approximately 4 MB. Fixed
  palette, no dithering. This provides unambiguous playback without covering art.
- `coherent-water-revised.mp4`: 1024 × 534 including the same external cue;
  216 frames, exactly 18 seconds at 12 fps; approximately 3.18 MB. Encoded directly
  from full-resolution RGB frames at CRF 12, not from the quantised GIF.
- `original-versus-revised.mp4`: still original beside revised movement;
  1600 × 430, approximately 2.23 MB.
- `revised-phase-sheet.jpg` and lossless `phase-00.png` through `phase-15.png`:
  inspected crest positions, stationary stone detail and note composition.
- `source-frame-evidence.json`, `encoded-frame-evidence.json`, `gif-evidence.json`:
  timing and artwork-only differences, excluding the external progress cue.

Decoded MP4 mean RGB change is approximately 3.43/255 at six seconds and 3.83/255
at nine seconds. The uncompressed note centre is exactly unchanged; decoded video
shows at most 1/255 difference there from lossy encoding. GIF artwork-only change
at six seconds is approximately 3.39/255. The raw 18-second phase returns to the
starting frame within 1/255 rounding, with mean error approximately 0.0045/255.
Representative source and decoded frames were inspected. User perception of the
moving preview, native Metal/Core Image alignment, palette rendering and device
performance are still separate acceptance steps. Native/offline suites were not
rerun because this revision changes only a standalone preview generator and this
record; native acceptance is not claimed.

### Travelling-water concepts for distance viewing — 6 December 2026

The user rejected v2 as too subtle and clarified the viewing criterion: iPhone 11
landscape, normally seen from 2–3 metres. The natural cause should resemble gentle
waves or flowing river water, not standing water with a small shimmer. This is a
new perceptual requirement; a moving desktop preview alone does not establish it.

`tools/preview_presence_refraction_v3.py` prepares two **preview-only** concepts:

- **A — Gentle river current (recommended direction):** broad, slightly curved,
  directional wave field; 620-pixel wavelength, 34-pixel displacement amplitude
  plus a related harmonic, approximately 80-pixel bounded total light excursion
  at 1024 width; 12-second loop. Broad crests travel and change concentration.
- **B — Broad gentle waves:** more regular, near-vertical travelling wave train;
  420-pixel wavelength, 25-pixel amplitude, approximately 53-pixel excursion;
  10-second loop. A calmer alternative to the directional current.

Both reconstruct a broader portion of the approved existing caustics (3.5-pixel
pre-blur, 55-pixel morphological opening, 2.5-pixel light-mask smoothing). The
stationary source residual retains fine mineral grain. Light concentration and
spreading derive from the *same* travelling field's spatial derivative/Jacobian,
with gentle finite bounds; there is no separate glow, animated light origin,
camera drift or uniform whole-frame brightness multiplier. The engraved note
remains protected. Reflected light padding outside the visible image prevents
black sampling strips at frame edges. These are image-based light-transport
approximations: no depth/material reconstruction or literal fluid solver is
claimed, and some baked surface highlights cannot be perfectly distinguished
from refracted light. No native source, shader, asset or release was changed.

Artifacts are in `local/presence-refraction-review-v3/`:

- `river-current.gif` / `.mp4`: 720-pixel looping GIF with external playback cue
  (7.0 MB), and 1024-pixel high-quality MP4 (4.99 MB), exactly 12 seconds.
- `broad-waves.gif` / `.mp4`: same formats, 5.67 / 4.00 MB, exactly 10 seconds.
- `travelling-water-concepts.jpg`: inspected 0-, 2- and 3-second phases, both ideas.
- `thumbnail-perceptibility-proxy.png`: phases reduced to 160-pixel artwork width.
- `river-current-160px-proxy.gif` / `broad-waves-160px-proxy.gif`: small loops.
- `160px-side-by-side-proxy.gif`: simultaneous small comparison, 60-second common
  loop so each concept retains its own speed and returns continuously.
- `source-evidence.json`, `decoded-evidence.json`, `focusing-evidence.json` and
  `encoded-loop-evidence.json`: measurements excluding captions/timers.

Source and decoded phases were inspected full-size and at the small proxy size.
Broad crest relocation is evident within the first 2–3 seconds in those images.
Decoded mean RGB change at two seconds is approximately 7.43/255 for A and
7.65/255 for B; reducing to 160 pixels retains approximately 7.41 and 7.61.
Uncompressed note-centre change is zero. Decoded video adds at most 2/255 blue
compression variation for A and none for B in that measured patch. Whole-art
mean luminance varies only 0.69/255 (A) and 0.73/255 (B) over the sampled cycle;
quadrants brighten and dim differently, consistent with redistribution rather
than a global brightness pulse. Max-excursion/darkest-phase edges were inspected
without blank sampling bands. GIF end-to-start differences match an ordinary
adjacent-frame step (approximately 1.1–1.2/255), with no abrupt loop seam.

The 160-pixel desktop comparison is only a deliberately small perceptibility
proxy, **not calibrated evidence of an iPhone at 2–3 metres**. User judgement of
these motion concepts and an eventual physical-device distance check are still
required. No implementation selection, native validation, merge, push or beta
release is implied. Native tests were not rerun for this standalone preview work.

### Illumination-only shimmer — 6 December 2026 (supersedes spatial candidates)

The user rejected **both v3 concepts** because they appeared to distort the
riverbed/rocks. Keeping the base raster stationary was insufficient: the moved
photographic light estimate still carried surface features and shape shading.
**All spatial-transport candidates are rejected. In particular, the unmerged
native candidate in commit `0217048` must not be merged or released.** No native
replacement is approved by the following preview work.

`tools/preview_presence_refraction_v4.py` uses a materially different rule: every
source pixel and every mask coordinate remains fixed. Only scalar illumination
changes on a fixed, conservative set of existing bright caustic ridges. There is
no image displacement, mesh deformation, light-mask translation, camera movement
or new glow pattern. A single low-frequency travelling focus field brightens and
dims groups of the fixed crests coherently over an eight-second cycle. Brightening
is stronger than dimming to avoid introducing black troughs. The original source
PNG remains unchanged.

Ridge selection uses smoothed local brightness maxima with a fall on both sides,
along-ridge continuity, and elongated connected components. Compact mineral
speckles are rejected. Additional feathered exclusions protect ambiguous pale
veins in the left stone/foreground core and the engraved note. These exclusions
are deliberately conservative and asset-specific. Some mineral highlights and
water highlights are inherently ambiguous in a single photograph; this is not a
claim of perfect light/reflectance separation or physically recovered lighting.
Mask and difference-image review remain essential.

Review artifacts in `local/presence-refraction-review-v4/`:

- `illumination-only-shimmer.gif`: 720 × 394, 48 frames, exactly eight seconds,
  infinite loop, approximately 0.78 MB, fixed palette and no dithering.
- `illumination-only-shimmer.mp4`: 1024 × 534, 96 frames at 12 fps, eight seconds,
  approximately 0.57 MB; CRF 10 encoding directly from source RGB frames.
- `illumination-only-shimmer-160px-proxy.gif`: small visual proxy, approximately
  76 KB. This is **not actual iPhone acceptance at 2–3 metres**.
- `shimmer-fixed-ridge-mask.png`, `shimmer-proof.jpg`, and
  `shimmer-light-difference-2s-x3.png`: exactly where illumination may change.
- `shimmer-rock-crops-0-1-2s.jpg`: identical crop coordinates across time, showing
  stationary stone boundaries/note and illumination confined to selected crests.
- `shimmer-source-evidence.json`, `shimmer-decoded-evidence.json`, and
  `shimmer-global-luminance.json`: source/encoding checks excluding timer/caption.

Parent and child inspected the early mask/difference/crop proof before animation.
The stronger version excludes remaining ambiguous left-stone speckles. Source
pixels outside the final fixed mask have **exactly zero difference**, as does the
note centre, across the measured phases. Decoded selected-caustic peak changes
are 26, 45 and 56 levels out of 255 after one, two and three seconds; the 160-pixel
proxy retains peaks of 25, 41 and 51. Whole-image averages are intentionally small
because broad stone surfaces and shadows do not animate. Global mean luminance
range across the entire cycle is only 0.55/255. MP4 compression introduces at most
2/255 blue-channel variation in the sampled note patch; the source note does not
change. Playback/decoded frame counts and durations were verified.

The preview must still be judged by eye for natural shimmer and useful viewing
distance. These regional contrast measurements are not a perceptual pass. Only
the standalone preview generator and this evidence record changed; no native
app/shader/project, bridge, pairing, approved raster, release or TestFlight build
was modified. Syntax and whitespace checks pass; native suites do not establish
anything about this unimplemented preview and were not rerun.
