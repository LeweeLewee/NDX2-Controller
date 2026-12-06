# Quiet-water shoreline preview — main app handover

6 December 2026. The user requested this Higgsfield preview be saved and handed
back to the main app chat. This package contains media and provenance only;
no app integration, deployment, or TestFlight release was performed here.

## Files

- `higgsfield-lapping-water.mp4`: generated silent H.264 preview, 1420 × 652,
  24 fps, 12.042 seconds, 3,426,283 bytes.
- `reference.jpg`: 1152-pixel-wide JPEG derived from the existing approved
  PresenceRiverbed PNG, used for both the first and last reference frames.
- `generation.json`: exact generation brief, settings, checksums and review notes.
  Private service URLs and account identifiers are omitted.

Video SHA-256:
`e1a336509946e88aa473a02a1eaf0d8c350f8c05905f383799b1f77fe00c8e11`.

## Direction and review

User rejected spatial warping of the rocks and riverbed, then found fixed-ridge
illumination alone too subtle. The new direction is visible, gentle shoreline
waves washing in and out over the rocks, readable on iPhone 11 from 2–3 metres.
The camera, rock composition and engraved music note should remain fixed, with
one coherent sunlight direction. This generation used Higgsfield's default
Seedance 2.5 model and the user-authorized free allowance.

Sampled frames at 0/2/4/6/8/10 seconds retain a recognizable rock layout and note.
Water highlights visibly vary, with several glints brighter than the reference.
First/last frames are close: mean absolute RGB difference approximately
1.989/1.770/1.891 levels out of 255. This does not prove seamless motion velocity,
absence of intermediate geometry drift, or physical-device visual acceptance.
Full playback and mounted-phone review remain the integration team's checks.

## Integration boundary

Transfer only this package/its asset commit. **Do not merge the entire
`codex/presence-coherent-refraction` branch:** it contains rejected native spatial
refraction code and superseded preview experiments. The approved still source
PNG remains untouched. The latest user instruction is save and handover; this
branch does not make implementation or release decisions for the main chat.

Before adopting the video, inspect brightness/glints, loop continuity and the
engraved note throughout playback; evaluate video decode energy/memory on iPhone
11. Preserve existing palette treatment, Reduce Motion/static fallback,
tap-to-wake, timeout, foreground/background handling, and full-bleed layout.
No hardware shoreline boundary, bridge, trust, pairing, playback or Windows
fallback changes are part of this media handover.
