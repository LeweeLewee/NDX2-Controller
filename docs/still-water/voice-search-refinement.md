# Voice search presentation and navigation

7 December 2026. User reports build 45 voice search provisionally passing and quiet
water passing. Saved-status phone acceptance has not been reported.

## Refinement

The pending search has its own composition: the spoken request, a musical pebble
in a pool of moving light, a finding-music label and Edit request. Soft, irregular
contours and glints use the selected app palette. The animation is indeterminate;
it does not claim model or catalogue stages, percentages, or play music.

Rendering is native SwiftUI Canvas at up to 24 fps only while foreground and active.
Reduce Motion uses a still composition. There are no media downloads, audio-session
changes, new provider calls or synthetic delays to make the animation visible.

| Action | Return behaviour |
| --- | --- |
| Submit speech/typed request | Recording is removed from Back history |
| Submit Answer/Refine/New search | Superseded search screens in this session are removed |
| Cancel recording before submission | Previous results are retained |
| Explore a suggestion, then Back | AI suggestions are retained |
| Open a catalogue item, then Back | Catalogue results are retained |
| Back from the search root | Original entry screen, such as Now or Library |
| Now shortcut from a deeper search | Direct exit to Now; pending work is cancelled |

Contextual Back labels name Now, Results or Library where appropriate. Leaving a
pending request still invalidates late responses. Explicit Answer/Refine context,
fresh New search, one-tap submission and no automatic playback remain intact.

## Validation

Local generated-project checks: four tests passed. Native navigation regressions
cover repeated refinement, cancelled recording, detail return, direct Now and late
responses. An iPhone UI test captures two moving frames three seconds apart and
checks that Back exits without reopening the microphone.

Initial source 526f026, run 47816549196: all 122 model/snapshot tests and six iOS 26
TLS tests passed. Two UI scenarios exposed entry/return edges: an unscoped review
entry could retain its recording page, and a return from a still presentation
could hide Now controls. Source 7a5d0ec assigns the session before saving history
and reveals controls on explicit return, without bypassing the resting wake gate.
A dedicated regression covers both entry history and the resting gate.

The actual full-phone motion check passed: after three seconds, mean RGB channel
delta was 2.66/255 and 18.2% of the central sample changed. Both native captures
were inspected; the pebble and typography remain fixed while the contours and
glints change. No layout clipping or overlapping controls was observed.
Native artifact 16059128430 SHA256
43574dca4d4949958db265920dd5fdaf7ec303bc17d15ad18f980ef8f7cd8c67 and TLS artifact
16057533892 SHA256 abb0adfe33dcd0a7cf1c9fd1ed62e91a08da59868e43c9ca6e4012b287be02b9
were downloaded with matching checksums.

Run 47819240415 (build 46) was deliberately cancelled before upload after review
found the new Now shortcut overlapped the album artist-link hit rectangle. The
link now ends eight units before Now. Search-to-album and search-to-artist contexts
are included in the geometry/snapshot matrix so the added header controls are
audited alongside the actual detail controls.

Final source a474da7 is gated through release run 47820749938 (build 47), tag
ios-preview-live-2026-12-07-voice-pool-r2. All 133 native tests (123 model/snapshot
and ten UI tests), six iOS 26 trust tests and the device archive passed. The
archive confirms live-beta mode, app 0.1.0 and build 47.1.0. Signed upload succeeded
at 12:49 UTC on 7 December. After the user restored the Apple session, build
427f8e60-4f33-415a-b35e-c6577a7cb97a was confirmed Ready to Test. What to Test was
saved and only the existing Naim NDX2 Controller TestFlight internal group
(c397cecc-a632-4ab6-bc5a-395b4d7bc2fc, one tester) was assigned. The builds list now
shows Testing for 47.1.0. Existing pairing is retained; no reinstall is required.

Final native artifact 16061123398 SHA256
8c14d6ac574845bc6ed0d04dff97b12193b2e0da822b56951fd291b5eb2fd532 and TLS artifact
16061830384 SHA256 7b1d2ad753ea4c1e03a62fd1e0530c8df4e415bacac013199dd68d7f01f9be06
were downloaded with matching checksums. Search-album and search-artist captures
were inspected: Now and Results remain separate and the album artist link clears
the shortcut. The final phone motion check passed with mean channel delta 2.58/255
and 17.8% of the central sample changing across three seconds.

Phone acceptance remains separate: judge animation visibility and character at the
normal viewing distance, try Answer followed by Back, and return from a selected
album to results and Now.

## 7 December 2026 - Build 47 phone acceptance

User installed the update and reports both the finding-music animation and search navigation PASS. This closes the reported presentation/navigation acceptance for 47.1.0. Prior voice quality remains provisionally accepted and quiet water is accepted; do not infer unreported acoustic, accessibility or recovery cases from this feedback.

Next recommended work is acceptance and ordinary use, not another cosmetic release: confirm the saved-status correction on known saved Album/Track/Artist/Playlist items, then use the current beta for 24-48 hours including idle/wake, app switching and a temporary Wi-Fi interruption. Mounted-phone voice pickup, edge touch/readability and warmth remain physical integration checks once the enclosure is assembled. No new trial, scheduled automation, code change or player command was started. AI prompt refinement is already operator-editable on the Pi without an app release.
