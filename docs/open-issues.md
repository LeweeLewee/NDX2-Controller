# Open work — Still Water

Current at chat closeout, 7 December 2026. Start with [the handover](continuation-prompt.md).
This is the current list; dated roadmap entries are historical observations.

| ID | Priority / state | Work and acceptance |
| --- | --- | --- |
| UX-01 | Low, open; explicitly deferred | Optically centre the NOW play triangle. Mic and play/pause rings are already on the same x524 canvas centreline. The outlined triangle has about two rendered pixels of leftward visual weight. Consider only the glyph, preserve ring centres and hit areas; review play and pause on the phone. No change requested during the current soak. |
| QA-01 | Normal, user-led ordinary use | User will use build47 for the next couple of days and report issues. Include idle/wake, app switching and temporary Wi-Fi loss. No automated trial, reminder or new build started. |
| AI-01 | Normal, ongoing quality evaluation | Voice/music search is provisionally accepted. Capture concrete poorly matched requests, context, results and stage timings before changing policy. Subjective mood/energy/vocals are not audio-verified. Contextual requests can still take roughly12s in the measured sample. Preserve catalogue identity/date verification. Use the versioned20-case matrix for meaningful policy changes. |
| HW-01 | Normal, pending assembled enclosure | Check mounted voice pickup with music playing, edge touches/readability, glare and warmth/power during sustained use. Software acceptance is not proof of the printed acoustic channel or battery runtime. Current hardware work is separate; do not apply old aperture insets without checking its latest contract. |
| OPS-01 | Maintenance, ongoing | TestFlight builds expire90days after upload; this is not a permanent distribution channel. Current Apple upload warning requires iOS27 SDK from April2027. Pi active leaf expires5December2027, CA5December2031. Automatic phone trust delivery does not automatically issue/install future server certificates. Follow the renewal runbook before expiry. |

## Closed by user acceptance

- Build47: finding-music animation and search return navigation PASS.
- Saved status unavailable: user confirms gone on build47.
- Quiet-water Higgsfield motion/presentation PASS; prior tap-to-wake/dark timeout PASS.
- One-tap voice search PASS; overall search quality remains provisional as above.
- Prior live playback, Pause/Resume, Next/Previous, volume, Library layout and
  artwork retention/prefetch checks passed in the recorded trials.
- Pi trial and phone operation with Windows off passed; automatic phone trust
  transition with existing pairing passed.

## Deliberate limits, not new defects

- Current Pi collection integration is read-only. Known recent saved/following
  status is shown; unknown never means unsaved. Use TIDAL for unsupported changes.
- Artwork retention is in-process. Force-quit/process eviction can require reload;
  persistent disk artwork is not in the accepted current scope.
- Verified AI recommendations cover artist/album/track; playlist Library and
  literal search exist, but do not invent AI-verified playlist identities.
- App darkening is not physical iOS lock; system Auto-Lock controls locking.
- Do not reopen rejected spatial quiet-water deformation prototypes or merge
  the full refraction experiment branch.
