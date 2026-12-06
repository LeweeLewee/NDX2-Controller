# Still Water: native UI specification

Platform: iPhone 11, selected by D030 on 25 September 2026 (see `iphone-architecture.md`, sections 0 and 0b below). The Waveshare ESP32-S3-Touch-LCD-4.3B is the retained fallback; Appendix A carries its equivalents. The design is platform-neutral: coordinates are design units from the top-left of the visible window, and every physical size is in millimetres, so the screen tables apply to both. Sections 0, 0b, 2.2 implementation notes, 7, 9 and 10 are written for the iPhone; Appendix A carries the Waveshare equivalents. Reference renders in `reference/` were made for the earlier 800 × 480 canvas; sizes carry over, widths do not. Where a value here differs from a render, this document wins.

Revision note, 23 September 2026: sections 0, 0b, 2.2 implementation, 2.4, 7, 9 and 10 were rewritten for the iPhone platform; the Waveshare and LVGL versions moved to Appendix A. Design lock is independent of the platform choice.

## 0. Panel facts this specification is designed against

| Fact | Value | Consequence |
|---|---|---|
| Panel | 6.1" IPS LCD (Liquid Retina), 1792 × 828 px at 2×, 326 ppi, about 139.9 × 64.6 mm landscape | Square pixels, 24-bit colour, no banding. Black is backlit dark grey, not off, so Asleep must be the panel off via auto-lock, never a black frame |
| Window | 118 × 54 mm exposed by the inlay; notch band and corners hidden | The app paints black outside the window; the opaque inlay hides that area, so the backlit black there is never seen. Inside the window, the darkest field tones will show a faint backlight glow in a dark room; this suits the wet-stone reading and no compensation is added |
| Renderer | Core Animation and Metal | All motion in section 9 is cheap; no fallbacks needed for cost, only for the reduced-motion preference |
| Brightness | Full software range | Still and Touched run at a fixed level set by the app (start at 35%; LCD black level rises with brightness, so keep it low and let P3 raise it). D043 adds bounded Presence, then app darkness at the selected deadline; physical panel lock remains controlled by iOS Auto-Lock |
| Touch | Capacitive, tap-to-wake native | First touch after wake is consumed and never acts, as before |
| Microphone | Three built in | Voice capture on device; transcript via on-device speech recognition |
| Seated distance | 600 to 800 mm, unmeasured | Only the title is sofa-readable; everything else is lean-in. P3 decides secondary sizes |

## 0b. Canvas and units

The window is 755 × 346 pt (1510 × 692 px at 2×), inset 70 pt from the long edges and 34 pt from the short edges of the 896 × 414 pt landscape screen. Design units: **1048 × 480**, 1 unit = 0.7206 pt = 1.441 px = 0.1126 mm. The earlier 800 × 480 canvas was 95.5 × 54.4 mm; the window is the same height and 22.5 mm wider, so every physical size in this document is unchanged and every table below still applies with one rule for the extra 248 units of width:

| Anchoring | Rule |
|---|---|
| Left-anchored (x measured from the left edge: covers, titles, lists starting at 48) | Unchanged |
| Right-anchored (amplifier pill, Find, Library, Back to now, remaining time, membership marks at 704, right edge 752) | Add 248 to x; the right margin stays 48 and the right edge is 1000 |
| Centred (Play/Pause ring, Ask ring, transcript, Ask buttons, ripples, results columns) | Add 124 to x |
| Full-width (waterline, hairlines, keyboard, filter rows) | Extend to 1048 |
| Text columns on NOW (start 336 or 368) | Width grows by 248; titles wrap later, which is welcome |
| Up next covers | Seven covers fit instead of six; add size 68 at opacity 24% |
| Results columns (future) | Column width 208 becomes 290 at x 48, 379, 710 |

Convert to points by multiplying by 0.7206. Derive layout constants from the unit values in code, not from hand-converted points, so these tables remain the source of truth.

## 1. Principles

1. **The music is the room.** The whole screen is a colour field derived from the current artwork. There is no panel, bar, card or chrome behind the music.
2. **Controls surface on touch, then sink.** The at-rest view (Still) shows artwork, title, artist, album and a waterline. Nothing else. The first touch reveals controls and never acts.
3. **One fixed mark: the waterline.** Progress is a full-width hairline at the foot of the glass, present in every music state.
4. **Serif for music, sans for the machine.** Titles, album names and spoken phrases are set in Instrument Serif. Labels, numbers, status and settings are set in Geist.
5. **Honest states, quiet delivery.** Offline, pending, unknown and unavailable states remain explicit, but they are typeset as part of the composition, not as alerts.
6. **No new claims.** Nothing here changes power, sleep, wake, recovery or command semantics.

## 2. Tokens

### 2.1 Ink and opacity (used over the derived field)

| Role | Value | Use |
|---|---|---|
| Ink | `#F1EBDF` | All text and icons |
| Ink primary | ink @ 100% | Track title, active labels, active icons |
| Ink secondary | ink @ 70% | Album line, artist row on secondary screens, offline metadata. Raised from 62% after the contrast gate measured 4.2:1 over the sage field |
| Ink caps | ink @ 55% | Small-caps labels (artist above title, section labels) |
| Ink tertiary | ink @ 35% | Disabled controls, hints |
| Hairline | ink @ 18% | Waterline track, dividers, unfilled rings |
| Played | ink @ 75% | Waterline played portion |
| Accent | `#F1C98D` | Ask (microphone) ring and glyph, listening state only. Nowhere else |
| Primary button | fill ink, text `#141614` | Stop & search only |

No red, green or amber status colours. Offline and errors are ink at secondary opacity with words.

### 2.2 Field (background)

The field is built from three colours extracted from the current artwork (section 6): `c1` mid tone, `c2` dark tone, `c3` light tone.

Layers, bottom to top:

1. Vertical gradient, full window: top `shade(c1, 0.62)` to 60% `shade(c2, 0.55)` to bottom `#070808`. `shade(c, f)` multiplies each RGB channel by `f`.
2. Glow A: radial gradient, centre (180, 220), radius 380, colour `c3` at 22% to transparent.
3. Glow B: radial gradient, centre (680, 48), radius 420, colour `c1` at 55% to transparent.

Outside the window: pure black, always. Implement the layers as `LinearGradient` and `RadialGradient` in SwiftUI or `CAGradientLayer` with `.radial`. No image assets.

Dimmed field (Up next, Ask, results): multiply layer opacities by 0.6, 0.28 and 0.35 respectively.

Fallback field when no artwork is available: `c1 #5A6360`, `c2 #141A19`, `c3 #CFD3C4`. The existing palette preference (sage/sand/slate) selects between three fallback sets; keep the preference field and its persistence, change only its meaning:

| Preference | c1 | c2 | c3 |
|---|---|---|---|
| Sage | `#5A6360` | `#141A19` | `#CFD3C4` |
| Sand | `#7A6858` | `#231A16` | `#E2CFAF` |
| Slate | `#4E5B66` | `#161C21` | `#C8D2D8` |

Contrast rule: after shading, the field luminance behind primary text must be at most 0.12 (sRGB relative luminance) so ink @ 100% reaches 7:1. If the extracted `c1` is too light, reduce the shade factor in layer 1 until it passes. Compute once per artwork change and cache with the artwork reference.

### 2.3 Type

| Token | Family | Size | Style | Use |
|---|---|---|---|---|
| serif-56 | Instrument Serif | 56 | regular | Track title (Still and Touched), spoken phrase |
| serif-32 | Instrument Serif | 32 | regular | Screen titles (Up next, Find, Library, Settings), list item titles on detail, queue selection |
| serif-26 | Instrument Serif | 26 | regular and italic | Album line, list row titles, search query text, result titles |
| sans-22 | Geist | 22 | regular | Body, settings values, buttons |
| sans-18 | Geist | 18 | regular | List subtitles, secondary text, times |
| caps-15 | Geist | 15 | medium, +0.18 em tracking, uppercase | Artist above title, section labels, small labels |

Physical sizes at 0.1126 mm per unit (multiply units by 0.7206 for points): serif-56 cap height about 4.8 mm; serif-32 about 2.7 mm; serif-26 about 2.2 mm; sans-22 about 1.8 mm; sans-18 about 1.5 mm; caps-15 about 1.2 mm (uppercase, tracked). The prototype renders used 24/20/16/13; the app uses the sizes in this table. Nothing below caps-15 is permitted anywhere. Text renders at 2× on the LCD, about 1.5 times the pixel density of the earlier panel, and will look crisper than the renders; do not shrink sizes because they look large on a Mac. If the P3 seated trial finds sans-18 unreadable, the next step is sans-20 with row heights increased by 8 px, not a smaller font elsewhere.

Line height 1.02 for serif titles, 1.3 for everything else. Numbers use tabular figures where the font provides them; otherwise right-align.

Long text: track titles longer than 18 characters step down one size (serif-56 → 44 on Still, 50 → 40 on Touched), then wrap to a maximum of two lines and truncate with an ellipsis. Without the step-down a 384-unit column holds about 12 characters a line and the title is lost. List rows use one line with ellipsis. Never clip glyphs.

### 2.4 Spacing and geometry

- Outer margin: 48 px left and right, 56 px top for content on NOW, 30 px for screen titles on secondary screens.
- Grid: 8 px. Column split on NOW: artwork column 48 to 296 (248 px cover in Touched) or 48 to 320 (272 px cover in Still); text column starts at 336 (Touched) or 368 (Still).
- Touch targets: 72 × 64 minimum for transport, list rows, icon buttons and amplifier halves; pills and filter words at least 96 × 56; 80 × 80 for Play/Pause and 72 × 72 for Ask. Gaps at least 8. The existing native gate that checks transport targets must keep passing.
- Radii: covers 3, pills full height, rings circular.
- Cover shadow: 0 18 40 rgba(0,0,0,.45).

### 2.5 Icons

Keep the 24-unit outline icon language from `ui_visual.h`, redrawn as SwiftUI `Path`s or a small bundled SVG set. Changes:

- Stroke 1.6 at 30 px for transport and navigation, 2.2 for the pause and play marks inside the primary ring.
- Remove the tonal disc behind Play/Pause; replace with the ring described in 4.3.
- Remove all icons from the foot of NOW except the microphone. Navigation words replace navigation icons.
- Keep disc, question, heart, plus, check for lists and detail.

## 3. Rest states (D043, 5 December2026)

The ladder uses monotonic time since the last user contact and authenticated
transport state. No presence sensor is involved. Display settings expose **Quiet
water after** (15/30/45/60/90/180 seconds, limited to less than the dark delay) and
**Go dark after** (30/60/120/300 seconds). Defaults are45 and120 seconds, measured
from the same last contact; polling and artwork refresh do not reset either timer.

| State | Enter when | Shows | Leaves when |
|---|---|---|---|
| Touched | contact on NOW | existing controls and artwork | 8 seconds without contact → Still |
| Still | controls settle | existing artwork and metadata | presence delay → Presence |
| Presence | NOW idle for configured delay | luminous riverbed, soft moving reflections; no text or controls | first touch → Waking; dark deadline → Dark |
| Dark | configured dark deadline on any page | black at minimum brightness; iOS idle timer released | first touch → Waking, or system wake after lock |
| Waking | consumed first contact or foreground resume | existing field reveal; no command from wake contact | reveal controls after0.4s for an in-app NOW wake; restore secondary context |

Presence uses an original bundled riverbed artwork with irregular natural stone
forms and open, soft moving reflections; no geometric ripple rings. Movement must
be perceptible over several seconds at normal viewing distance, not only detectable
in isolated still-frame differences. Native review includes timed motion captures. It retains the
configured app brightness (no additional dimming). It uses the selected app palette
while fresh state reports playing; paused,
stopped or stale state uses the quiet neutral reference. It runs at at most12fps,
with no image decoding or network work per frame; Reduce Motion uses a static frame.
Artwork and navigation remain retained. Dark stops new scheduled reads; wake
requests a fresh snapshot before commands. No playback is changed by this ladder.

The app guarantees its dark appearance at the selected deadline, **not physical
panel-off**. iOS Auto-Lock owns locking; choose a duration in iPhone Settings rather
than Never for actual lock. Brightness is restored on waking/leaving the app.
Secondary pages do not enter Presence or auto-return to NOW; they retain their
context beneath Dark. Touch/scroll/typing refresh the inactivity timer.

Transport not playing:

- Paused: Still and Touched keep the same layout. The artist caps line reads `PAUSED · <artist>`. Waterline played portion drops to ink @ 40%. The primary ring shows the play mark.
- Stopped or nothing loaded: title area shows `Nothing playing` in serif-32 at secondary opacity, artist caps line shows the source, cover space shows the fallback field with no placeholder box. Waterline hidden.

Offline: retain last-known metadata at secondary opacity (70%), cover at 62%. Artist caps line reads `RECONNECTING`. All mutation controls at tertiary opacity and disabled. No spinner. Existing stale/fresh rules decide when metadata is shown at all.

## 4. Screen: NOW

### 4.1 Still

| Element | x | y | w | h | Style |
|---|---|---|---|---|---|
| Cover | 48 | 72 | 272 | 272 | radius 3, shadow |
| Artist caps | 368 | vertically centred block | 384 | 16 | caps-15 @ 55% |
| Title | 368 | | 384 | up to 2 lines | serif-56 @ 100% |
| Album | 368 | | 384 | 26 | serif-26 italic @ 62% |
| Waterline | 0 | 472 | 800 | 1 (2 for played) | hairline / played |

The three text lines form one block with 14 px gaps, vertically centred on the cover (y 72 to 344). Do not top-align.

Missing artwork: no placeholder box. The cover area shows a 272 px square filled with `shade(c2, 0.8)` at radius 3 with the caption `Artwork unavailable` in sans-18 @ 35% centred inside. The field uses the fallback palette.

### 4.2 Touched

| Element | x | y | w | h | Style |
|---|---|---|---|---|---|
| Cover | 48 | 56 | 248 | 248 | as above |
| Text block | 336 | 56 | 416 | 190 | caps-15, serif-56, serif-26 italic; top-aligned within the block with 14 px gaps |
| Previous | 336 | 282 | 72 | 64 | icon @ 85% |
| Play/Pause ring | 428 | 274 | 80 | 80 | ring: border 1.5 px ink @ 70%, fill ink @ 12%; mark stroke 2.2 |
| Next | 516 | 282 | 72 | 64 | icon @ 85% |
| Volume down | 632 | 282 | 72 | 64 | icon @ 85%; bare glyph, no pill (user decision, 26 September) |
| Volume up | 704 | 282 | 72 | 64 | icon @ 85% |
| Up next | 48 | 388 | 260 | 56 | caps-15 `UP NEXT` @ 50% at y 388; next track title serif-26 at y 410, one line ellipsis; whole area is the target; opens QUEUE |
| Ask ring | 364 | 376 | 72 | 72 | ring border 1.5 px accent @ 80%, mic glyph accent; opens FIND already listening |
| Find | 632 | 384 | 72 | 64 | search icon @ 85%, same column as Volume down; opens FIND idle |
| Library | 704 | 384 | 72 | 64 | library icon @ 85%, same column as Volume up; opens COLLECTION |
| Waterline | 0 | 472 | 800 | | as Still |

Settings: long-press (700 ms) anywhere on Touched that is not a control opens SETTINGS. No gear. No times anywhere on NOW: the waterline is the clock (user decision, 26 September).

Amplifier busy (D011 in flight): both volume icons at tertiary opacity, no spinner. Unknown outcome after timeout: a dashed hairline outline around the two volume icons (144 × 64, radius 32) with `Volume outcome unknown` in sans-18 @ 62% right-aligned beneath, until reconciliation.

Save/heart: membership lives on Detail. It is not on NOW. The right-hand cluster is two columns (x 632 and 704) shared by the volume row and the Find/Library row so the four icons align.

Controls fade in over 250 ms with a 6 unit upward drift; fade out over 400 ms.

### 4.3 Waking

Field, cover and text render immediately at full values behind a full-screen black overlay whose bottom edge clips upward from y 480 to y 0 over 400 ms (ease-out). The waterline is visible from the first frame. The contact that woke the panel is consumed as today. Skip the animation when the existing wake rules require an immediate authoritative refresh first; show Still directly.

## 5. Secondary screens

Root secondary screens (Find, Library, Up next) share: dimmed field (2.2), screen title in serif-32 at (48, 30), a `Back to now` pill at the right (56 high, at least 96 wide, right edge 752, y 26; border hairline, sans-18 @ 75%). Detail screens (Album, Artist) have no screen title; the kind caps line carries it, and Back is the chevron glyph plus `Back` in sans-22 @ 85%, right-aligned to 752 in a 112 × 56 target at y 24 (user simplification, 26 September). No top status bar. No bottom navigation bar. Connection status appears only where it changes what the user can do (section 8).

### 5.1 QUEUE (Up next)

Read-only, as today.

- Baseline hairline at y 300, full width.
- Covers sit on the baseline, left to right from x 48 with 22 px gaps: sizes 200, 150, 124, 104, 90, 78 for positions 0 to 5; opacities 100, 92, 78, 62, 48, 34%. Position 0 is the current track. Only six are drawn; further items are reachable by horizontal scroll of the row.
- Reflection below the baseline: each cover mirrored, 40% of its height, opacity 22% of the cover's opacity, masked to transparent at the bottom. Drop reflections if they cost more than one extra image draw per cover.
- Selected cover (default position 1): 1.5 px ink @ 80% outline, 4 px outset.
- Below, at (48, 392): caps-15 `PLAYS IN n MIN` or `PLAYING NOW`; at (48, 412): serif-32 title, followed on the same baseline by artist in sans-18 @ 60%.
- Tap a cover to select it. No other actions.

### 5.2 FIND (say or type)

One screen for voice and typed search, three states. Revised 26 September after the first on-phone review.

**Idle** (from the Find icon on Touched): title `Find` at (48, 30), `Back to now` pill. Prompt `Say an artist, an album or the kind of music you want` in serif-32 italic @ 62%, centred, width 680, balanced wrap, at y 124. The accent mic ring at (364, 232), 72 × 72, with no caption: the prompt is the instruction. The query field at the foot: (48, 380), 704 × 64, placeholder `Or type here` serif-26 italic @ 60%, search glyph at its right end, hairline beneath at y 443. Tapping the field opens the keyboard. There is no `Type instead` button; the field is the typing.

**Listening** (from the mic ring on Touched, or the idle ring): recording starts immediately. `LISTENING · m:ss OF 0:30` caps-15 accent @ 60% centred at y 40. Transcript as it forms, serif-44 italic, centred, width 640, from y 120, in typographic quotes; until the first words arrive the line is empty. The ring at (364, 300), 72 × 72, fill accent @ 12%, now showing a **square** (stop); three ripples centred on the ring, radius 45 to 260, 3.6 s each, 1.2 s stagger, passing under the transcript. No caption under the ring: the square is the label. Tapping the ring, 2 s of silence after speech (setting, default on), or the 30 s limit all end Listening and go to Ready. Nothing is searched by any of them.

**Ready**: ripples stop. `STOPPED · m:ss` at y 40. Transcript stays. The ring now shows an **up arrow** (submit), with no caption. A reset glyph in a 56-unit hairline ring sits to the left of the main ring, target 72 × 64 at (252, 304): it discards the transcript and returns to Listening. Tapping the arrow searches the transcript. Back (chevron + `Back`, 112 × 56 at the right, y 24) discards in every phase. No other buttons. An empty transcript in Ready shows `NOTHING HEARD` in the status caps in place of `STOPPED` and the arrow at 35%, disabled. The status caps at the top are the only words in Listening and Ready besides the transcript.

The ring is therefore one control with three faces: mic (start), square (stop), arrow (search). User decision, 26 September.

**Results**: the query in the field at (48, 88), 536 × 64, serif-26; hairline beneath at y 152; search glyph target (600, 88) 72 × 64; mic target (680, 88) 72 × 64 in accent, which returns to Listening. Filters at y 160: `Albums  Tracks  Artists  Playlists` in sans-18, each 120 × 56 from x 48 with 8 gaps; selected word @ 100% with a 24-unit underline; others @ 55%. Rows from y 220, 72 high, x 48 to 752: title serif-26 @ 100%, subtitle sans-18 @ 55% built only from the parts that exist (never a leading `/`), hairline separator; membership marks at x 704, 40 × 40 @ 70%. Empty and loading: `Looking…` or `Nothing found for “query”` serif-26 italic @ 62% at (48, 232). Keyboard: the iOS system keyboard in dark appearance over the lower band; results return on dismiss.

### 5.3 DETAILS: Album

Field tinted from the album cover at 50%.

| Element | x | y | w | h | Style |
|---|---|---|---|---|---|
| Cover | 48 | 56 | 248 | 248 | radius 3, shadow; the Touched size, so Now and Album feel like one family |
| Artist caps | 336 | 60 | 416 | 16 | caps-15 @ 55% |
| Title | 336 | 84 | 416 | up to 2 lines | serif-32 |
| Facts | 336 | 168 | 416 | 22 | sans-18 @ 55%: `Album · 2024 · 4 tracks · 19 min`; show only the parts the metadata provides, joined by ` · ` |
| Play | 336 | 212 | 140 | 56 | filled pill; the only filled control |
| Add to library | 488 | 212 | 190 | 56 | hairline pill; label states the action; `In your library` with the check glyph when saved; `Library ?` when unknown; `Saving…` while pending |
| Track rows | 48 | 328 onwards | 704 | 64 each | number sans-18 @ 45% at x 0 (tabular), title serif-26 at x 40 one line ellipsis, duration sans-18 @ 55% right-aligned at 704; hairline separators at 14%; list scrolls in a container clipped at 480 with a 40-unit fade at the foot |
| Back | right edge 752 | 24 | 112 | 56 | chevron + `Back` |

No separate `Not in your library` line: the pill label carries the state. Tapping a track row plays that track through the native path (existing behaviour).

### 5.3b DETAILS: Artist

The screen that has to carry an artist with no cover art. Field tinted from the artist portrait when one exists, else from the current album.

| Element | x | y | w | h | Style |
|---|---|---|---|---|---|
| Portrait plate | 0 | 0 | 300 | 480 | the artist picture, cover-fitted, with a 140-unit fade into the field on its right edge (x 220 to 360) and a 140-unit fade at its foot (y 340 to 480) |
| Kind caps | 336 | 60 | 400 | 16 | caps-15 @ 55%: `ARTIST · TIDAL` |
| Name | 336 | 84 | 400 | up to 2 lines | serif-44 |
| Bio | 336 | 148 | 416 | 4 lines | sans-18 @ 70%, line height 1.4, clamped to 4 lines with an ellipsis; tapping the bio expands it in place to the full text, scrolling under Back |
| Follow | 336 | 262 | 150 | 56 | hairline pill; `Following` with the check glyph when saved; `Follow ?` when unknown; `Saving…` while pending |
| Albums caps | 48 | 352 | | | caps-15 @ 50%: `ALBUMS` |
| Album covers | 48 | 376 | 96 each, 16 gaps | 96 | the artist's native children as covers, horizontally scrollable; tap opens Album |
| Back | right edge 752 | 24 | 112 | 56 | chevron + `Back` |

Degradation, in order: no portrait → no plate; the name moves to serif-56 at x 48 and the bio and Follow follow at x 48, covers row unchanged. No bio → nothing in its place; Follow moves up to y 148. No albums → the caps and row are omitted. Never a placeholder image or placeholder text.

Data: the portrait and the bio come from the bridge through the existing authenticated artwork registration path (portrait) and one new bounded text read (bio, plain text, 2,000 characters maximum, sanitised). Both are catalogue metadata, not playback, and never gate a native action.

### 5.4 COLLECTION (Library)

Revised 26 September: the Library is browsed by eye, so Albums and Playlists are shelves of covers, not lists.

- Title `Library` at (48, 30), `Back to now` pill. Filter words at y 88: `Albums  Tracks  Artists  Playlists`, same style as Find.
- **Albums**: a grid of covers from y 156, six across at 104 × 104 with 16 gaps (x 48, 168, 288, 408, 528, 648), rows 156 apart, title beneath each cover in sans-15 @ 70%, one line with ellipsis. The grid scrolls vertically in a container clipped at 480 with a 40-unit fade at the foot. Each cover is the target (104 × 104). Tap opens Album.
- **Playlists**: as Albums, with a second cover edge offset 6 units up and right behind each cover at 50% to read as several.
- **Artists**: round portraits at 104 on the same grid, name beneath. No picture: a hairline circle with the initial in serif-32 @ 62%.
- **Tracks**: rows from y 150, 72 high, x 48 to 752: cover thumbnail 56 × 56 at the left (radius 3, no shadow), title serif-26 at x 72, subtitle sans-18 @ 55% at x 72 built as `artist · duration`, saved mark at x 704. Same row component as Find results.
- Field tinted from the first cover in view (extraction per section 6) rather than the fallback palette, so the screen changes with the collection. Recompute on scroll settle, not per frame.
- Disconnected account: serif-26 italic @ 62% `Connect your collection on the bridge computer` at (48, 152), and nothing else.

### 5.5 VOICE (Ask)

Merged into FIND, section 5.2, Listening state. The wire action and the controller voice semantics are unchanged: immediate recording, explicit stop, discard on Back, section exit or disconnect, 30 s limit without submission, results are searches, nothing plays automatically.

### 5.6 SETTINGS, DISPLAY, CONNECTION, DEVICE, WIFI, PAIRING

Utility screens. Fallback field (not artwork-derived), same title and Back treatment.

- Rows 80 px high from y 96: title sans-22 @ 100% at row y+16, value or subtitle sans-18 @ 55% at row y+44, chevron sans-18 @ 45% at x 728, hairline separators.
- Display: palette words `Sage  Sand  Slate` as filter-style words; brightness as a hairline slider with a 20 px ink knob; sleep timeout as the existing dropdown restyled with hairline border and no fill.
- Preference feedback line at the foot in sans-18 @ 55%, wording unchanged.
- Wi-Fi and pairing fixtures keep their existing wording; typeset in sans-22 @ 62%.

## 6. Artwork colour extraction

Input: the existing 80 × 80 RGB565 authenticated preview.

1. Convert to RGB888. Ignore pixels within 4 px of the edge (labels and borders).
2. Median cut to 8 boxes, or k-means with k = 4 for at most 6 iterations from fixed seeds. Both are under 1 ms of work on the S3 for 5,776 pixels.
3. From the resulting colours, choose: `c2` = the darkest by luminance with population above 5%; `c3` = the lightest with population above 5%; `c1` = the most populous colour excluding `c2` and `c3`. If fewer than three qualify, fill from the fallback set for the preferred palette.
4. Desaturate `c1` by 20% and `c3` by 10% (blend toward their own grey) so the field is quieter than the sleeve.
5. Apply the contrast rule in 2.2 and cache the result with the artwork reference. Recompute only when the artwork target changes or clears.

No colour is ever extracted from the fixture sleeves in production; fixture mode uses their own known colours through the same function.

## 7. Fonts

Instrument Serif (Regular, Italic) and Geist (Regular, Medium), SIL Open Font License. Bundle the font files in the app target, register them under `UIAppFonts`, keep the licence files in the bundle. Point sizes are the unit sizes in 2.3 multiplied by 0.7206, rounded to the nearest half point: serif-56 → 40.5, serif-32 → 23, serif-26 → 19, sans-22 → 16, sans-18 → 13, caps-15 → 11 with 0.18 em tracking. Do not use Dynamic Type; the object has one viewing distance.

## 8. Status and connection

- No permanent status strip. `Silent demo` is shown as caps-15 @ 35% at (48, 24) on every screen while in fixture mode, and nowhere otherwise.
- Connection loss is shown in the artist caps line on NOW (`RECONNECTING`) and as a serif-26 italic line at the top of list screens (`Reconnecting to the bridge`). Controls that cannot act are at tertiary opacity and disabled.
- Pending mutation: the control that was tapped holds ink @ 100% with a 1 px hairline ring for the pending duration; nothing else animates. Unknown outcome after expiry: ring becomes dashed and the existing wording appears as sans-18 @ 62% beneath the control.
- Battery stays in Device.

## 9. Motion

| Motion | Duration | Where |
|---|---|---|
| Wake rise | 400 ms ease-out, black overlay clipped upward from the waterline | NOW |
| Controls in / out | 250 ms in with a 6 unit drift, 400 ms out | NOW |
| Field change on track change | 600 ms crossfade | NOW |
| Ask ripples | three rings, 3.6 s each, 1.2 s stagger, continuous while recording | VOICE |
| Everything else | none | |

Honour Reduce Motion by cutting instead of animating. No animation may delay input handling or the authoritative refresh after wake.

## 10. Acceptance

Snapshot tests render every state at the window size on an iPhone 11 simulator (2×) and on the physical phone: Still (fallback sage), Still (extracted colours from a fixture sleeve), Touched, paused, stopped, long title, missing artwork, offline, pending, Waking mid-frame, Up next, Find with rows, Find with keyboard, Detail, Library, Ask recording, Ask stopped, Settings, Display.

Pass criteria:

- Layout matches this specification within 4 units for every element in the tables, after the anchoring rule in 0b.
- No clipped glyphs; long titles show two lines then an ellipsis.
- Contrast: ink @ 100% over the field behind title text at 7:1 or better on every state; ink @ 62% at 4.5:1 or better, measured on the rendered snapshot.
- Every tap target at least 72 × 64 units (52 × 46 pt, about 8 × 7 mm), pills and filter words at least 96 × 56; Play/Pause 80 × 80 and Ask 72 × 72; non-overlapping, 8 units apart.
- No status bar, no home indicator, no bottom navigation bar, nothing drawn outside the window.
- The first touch after wake never issues a command; Cancel, Restart, Stop & search and the 30 s limit behave exactly as the existing controller tests specify; no automatic playback from voice; no replay of any mutation.
- Bridge protocol conformance passes against the existing Python fixture bridge.

Out of this gate: standby power, wake latency on the real LAN, seated readability, touch accuracy on the table, heat in the shell. Those are the measurements in `iphone-architecture.md` section 8.

## Appendix A. Waveshare ESP32-S3-Touch-LCD-4.3B equivalents

Applies only if the Waveshare panel is selected. Canvas 800 × 480 px, 1 px = 1 design unit, no anchoring rule (the tables were written for this canvas). Visible area 95.54 × 54.36 mm.

| Fact | Value | Consequence |
|---|---|---|
| Visible area | 95.54 × 54.36 mm, 800 × 480 | 0.119 mm per px horizontally, 0.113 vertically; pixels about 5% taller than wide. Draw rings 5% wider than tall (Play/Pause 84 × 80, Ask 76 × 72); targets keep stated sizes; covers accept the 5% |
| Colour depth | 16-bit RGB565 on the panel, 32-bit on desktop builds | Lift the gradient floor to `#0C0E0D`, enable `LV_DITHER_GRADIENT` (LVGL 8.4), and require at least one 16-bit capture in the review matrix; a 32-bit desktop capture does not prove the field is band-free |
| Renderer | LVGL 8.4.0 software renderer, no GPU | Field as one vertical gradient plus two recoloured 8-bit alpha-disc images; rebuild only on state or artwork change |
| Framebuffer | RGB panel refreshed from PSRAM, shared with Wi-Fi | Motion partial-region only; measure tearing and drift on HW-001 with Wi-Fi active; use ESP-IDF RGB bounce buffers if drift appears |
| Backlight | CH422G EXIO2, on or off only | No dimming of any kind; brightness preference stays hardware-unbound |
| Flash | 16 MB | Custom partition table with a 3 MB application partition for the fonts |
| Fonts | `lv_font_conv`, 4 bpp, range `0x20-0x7E,0xA0-0xFF,0x2013-0x2014,0x2018-0x201D,0x2026`, sizes 56/32/26/22/18/15 with italic 56 and 26 | Expect 150 to 250 KB in total; Montserrat removed |
| Motion fallbacks | Wake rise → cut; controls → cut in, fade out; field crossfade → cut; Ask ripples → static ring below 10 fps | Measured on HW-001 before keeping any |
| Acceptance | Extend `tools/m2_visual_review.py` to the section 10 matrix; existing native transport target gate (five targets, at least 72 × 64, non-overlapping) must pass; no Montserrat glyphs; no text below caps-15; rings 5% wider than tall in captures | Physical readability, touch, frame timing and power remain HP-01, P3, P4, P5 |

The earlier LVGL brief is in `codex-prompt.md` history only if Codex committed it; otherwise it is reconstructed from this appendix.


### 24 October implementation correction (D040)
Artist album shelves retain the aligned text column and 96-unit covers, with tabs at y280 and covers at y344. Album captions use sans-15 at 70% opacity, one line with ellipsis, below each cover with an 8-unit gap; the shelf ends at y468 inside the 480-unit content area. Playing is an ink outline status at full text contrast, disabled for interaction without dimming its text. Live-beta controls outside the approved trial are disabled.
