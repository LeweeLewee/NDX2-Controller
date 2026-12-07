# TestFlight 45 — saved status, voice answers and quiet water

7 December 2026. User authorized implementation and release to the existing internal
TestFlight group. Build 45.1.0 is released and shows Testing in App Store Connect.
What to Test is saved; the existing Naim NDX2 Controller TestFlight internal group
has one tester. Build ID: `27b69ab6-fef7-404b-84a1-783c8967eebc`.
All validation and visual review are complete. Follow-up phone acceptance: quiet
water and voice presentation passed; on build 47 the user confirmed the saved-status
error gone and search navigation/animation passed. General voice quality remains
provisional. Unreported accessibility, mounted acoustic and sustained power/thermal
checks are not inferred from those passes. See [current status](../current-software.md).

## Changes

- Read-only collection status reuses recent positive observations without scanning
  the collection or extending expiry. Unknown is never treated as unsaved. The UI
  shows known saved/following state and directs unsupported collection changes to TIDAL.
- Answer/Refine retains the original request, latest assistant reply and bounded
  preferences. New search clears context. One-tap speech submission is unchanged.
- Quiet water uses the exact approved silent Higgsfield clip from media-only commit
  `333b83a`, with native looping, palette tint, Reduce Motion still fallback and
  decoder release on background, dark screen and removal. No audio-session changes.

## Evidence

App source: `e13759a2d336ded3b0f75ab535bccf270b5bf226`.
Release tag: `ios-preview-live-2026-12-07-followup-water-r1`.
[Release workflow](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47789976861)
passed 127 native tests, six additional iOS 26 TLS tests, archive validation and upload.
Offline bridge suite: 230 tests passed; updated project and affected tests: 37 passed.

Native artifact `16047726952`, SHA256
`be903acbb6d94b5de78e68974af5dd53b802c0b743e604bc931999d56c1627f0`.
TLS artifact `16047001020`, SHA256
`040150f1b7e074ce9af26f2b42f94faea250075357e4b92b8d0b3ca74fcb8bb7`.
Downloaded checksums matched. Reviewed all four read-only detail types, unknown
membership, clarification/Answer and recommendations with separate New search.

The initial full-phone motion comparison included the loading still. Test-only
commit `b65e62ea2a66c91bc1e48c43f218b4d4ec694204` waits for decoder warmup before
capturing two frames. Its
[verification workflow](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47793087437)
passed 127 native tests, six iOS 26 TLS tests and archive validation. Its three-line
UI-test-only diff does not change build 45's application sources or bundled media.
Two post-startup full-phone frames were inspected: both are video frames with
different travelling highlights. Mean channel delta8.05/255, changed fraction63.7%.
Native artifact16048336764 checksum matched
`b1a45af73dabd0d0346db628d5002b715804774c26d800d3354aabc384c333e9`.

The Pi correction is deployed. Strict-TLS real snapshot and first-page status checks
for Albums, Tracks, Artists and Playlists passed, each reporting a known item saved
and collection_writable=false. Source hashes matched the reviewed files. Bridge is
started/protected/watchdog enabled; TLS identity and device records are unchanged.
Private rollback is retained. No playback, volume, queue or collection writes were
issued. Windows fallback remains unchanged.

## Phone acceptance after assignment

1. Open a known saved album, track, artist and playlist; check the status presentation.
2. Answer an AI clarification, then use New search for an unrelated request.
3. Watch quiet water for several 12-second loops; check brightness and motion from
   normal viewing distance, then tap to wake, timeout and background/return.
4. Check Reduce Motion still behavior and sustained device warmth during normal use.

All 289 source-video frames decoded. Full-sequence samples and loop boundary were
reviewed, but simulator tests do not establish mounted-phone comfort, power use,
perfect geometric rigidity or seamless motion velocity. Apple accepted the upload
with a future SDK notice: iOS 27 SDK is required from April 2027.
