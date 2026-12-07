# Native voice-search beta

> **7 December 2026 status:** Current behaviour is one-tap voice with automatic silence submission, explicit Answer/Refine versus New search, and retained-result navigation, accepted in builds44–47. Read [current-software.md](current-software.md). Earlier diagnostic/pending-release entries below are historical.

## Current one-tap release — 6 December 2026

The user confirmed build 43 voice search quality and requested fewer interactions.
Build **0.1.0 (44.1.0)** replaces the older Ready/Stop/Search flow described below:

- Tap NOW's microphone once to enter Find already listening (after first-use permissions).
- Words appear progressively. Recognition completion or two seconds of quiet sends
  the text to the existing AI discovery service. When room audio continues, four
  seconds without transcript changes completes the request. New words reset that timer.
- Tap the microphone to search immediately. Empty input stays in Find with a retry
  message; it never starts an empty search. A recording remains bounded to 30 seconds.
- The keyboard icon cancels recording and keeps the words for editing. Back and
  leaving the foreground cancel without submitting. Late callbacks cannot submit twice.
- Refine starts listening with the previous brief; typing remains available.
- Search returns suggestions only. Playback still requires an explicit selection/action.

Transcripts are bounded to the same 1,000 UTF-8 bytes as typed AI requests. Audio
stays on-device. This replaces the old Stop on silence setting with the
requested automatic completion flow; there is no always-listening mode. First-use
permission setup still requires a fresh tap once permission sheets finish.

Native validation passed 117 tests, six additional iOS26 TLS tests and the device
archive at `671423d` (run47704044949). After explicit user release approval,
run47707688487 repeated those checks successfully and signed/uploaded the same
source. Apple build `c5eed2d0-a51d-48ea-af7d-96a0c2d5a872` now shows **Testing**,
assigned to the existing Naim NDX2 Controller TestFlight group (one tester), with
What to Test saved. Existing pairing, Pi bridge and Windows fallback are unchanged.
Phone acceptance should cover one-tap search,
finishing manually, pauses in a longer request, music playing in the room, keyboard
correction, cancellation/back/background and one-tap contextual refinement. Actual
room acoustics and recognition cadence cannot be established by synthetic tests.

## Earlier implementation and evidence

D044 enables on-device voice search in the live iPhone build. Preview and fixture
runs never request audio or speech permission. The existing Find UI is retained.

On first microphone tap, allow Speech Recognition and Microphone when iOS asks.
After setup the screen says the microphone is ready; tap again to record. This
avoids starting capture from a permission callback while the scene is inactive.
Subsequent taps start immediately. Partial words replace the example text. Stop
or two seconds of silence after speech produces Ready; the 30-second limit also
stops. Search explicitly submits the displayed words to the existing catalogue
search. It does not play a result. Restart discards the previous transcript.

The recognizer follows the phone's current locale and requires on-device support.
Unsupported locale/model availability, permission denial or recording interruption
shows a recovery message with typing still available. Audio is never written to a
file or sent to the bridge. Search text goes to the existing bridge/catalogue only
when submitted. No speech text or raw system error is logged.

A synthetic speech driver covers permission setup/inactivity, background cancellation,
permission denial, progressive/final results, explicit search with no playback,
old callbacks after restart/stop, navigation/typing cancellation, interruptions,
on-device unavailability and UTF-8 query bounds. Existing controller tests cover
silence, timeout and fresh-state cancellation; new permission/recovery screenshots
join the native review matrix. Tests never capture real audio or contact a speech
service. Physical microphone quality and recognition accuracy remain unproven.

Phone acceptance after TestFlight release:
1. Open Find: no recording until a microphone tap. Complete first-use permissions,
   tap again and say an artist/album name; words should appear while speaking.
2. Stop speaking (Stop on silence enabled): Ready appears without a search or
   playback. Submit and verify relevant results; select playback separately.
3. Repeat/restart, switch to typing, Back, and switch away during recording: no
   continued microphone use or late transcript on return.
4. Try with music playing and from normal seated distance; report transcription
   quality and whether room music prevents silence stop. Manual Stop remains.
5. Check typed search, existing playback controls, artwork retention and Presence.

Implementation references checked 6 December 2026:
- [Apple on-device requirement](https://developer.apple.com/documentation/speech/sfspeechrecognitionrequest/requiresondevicerecognition)
- [Apple permission timing](https://developer.apple.com/documentation/speech/asking-permission-to-use-speech-recognition)
- [Audio application permission](https://developer.apple.com/documentation/avfaudio/avaudioapplication)
- [Audio interruption notification](https://developer.apple.com/documentation/avfaudio/avaudiosession/interruptionnotification)

Validation on 6 December 2026, source `4ab7f1e`, tag
`ios-preview-live-2026-12-06-voice-search-r3`:
- 11 local project/distribution checks passed.
- [Run 47645689742](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47645689742)
  passed 100 native tests (94 unit/snapshot and six UI), six additional iOS 26
  trust tests and the unsigned device archive.
- All 75 captures covered: 69 pixel-identical to reviewed build 38, four changed
  and two new captures inspected. Permission, ready and recovery messages fit;
  existing Find composition and safe-area anchors remain. The full-phone Presence
  pair also confirms rendered motion (mean channel delta 14.71/255 over six seconds).
- Native artifact `15986482736`, SHA-256
  `0a8d5c619e327ef7d9e434ffad2c6b993d15b8e76de2a304d44b9ea315870830`.

Candidate 39 stopped at a Swift binding compile error; candidate 40 passed the
11 voice tests but was blocked by a test incorrectly expecting speech disabled
in a live unit-test host. Both were corrected before this successful run; neither
candidate was uploaded. The final mode test checks the actual launched build mode.

Signed upload of **0.1.0 (41.1.0)** succeeded. Apple processing completed and the
existing **Naim NDX2 Controller TestFlight** group is assigned; App Store Connect
visibly shows **Testing** (Apple build `2f4c2101-abf4-4ad7-90d7-79cde12b24d7`).
Physical voice acceptance remains pending. Install over the existing app; keep
the existing pairing. No bridge, firmware, route or Windows fallback changes.
Build 38 Presence phone acceptance is still open; simulator evidence does not
establish real microphone accuracy, acoustic performance or phone aesthetic approval.


**6 December physical voice failure under investigation:** user granted microphone
permissions in build 41.1.0; a Stop button appears briefly, followed almost
immediately by the generic capture error. No successful transcription is confirmed.
This is a startup failure observation, not evidence of a microphone/hardware cause.
Phone Dictation availability is being checked. Staged audio-start diagnostics and
allowlisted Speech error-code guidance are prepared, with no raw system errors or
transcripts logged. No automatic retries, cloud recognition or bridge changes.
Eleven local project/distribution checks pass; native validation remains pending.

Diagnostics distinguish microphone setup, activation, invalid input and engine
startup from speech recognition failures. Recognizer errors preserve only an
allowlisted family (L: local recognizer, A: assistant service, S: other) and numeric
code. Apple documents L102 as missing assets, L201 as Siri/Dictation disabled,
A1100 as busy, A1101/1107 as service disconnection, A1110 as no recognised speech,
and A1700 as not authorised. Unknown domains cannot borrow a known domain's
explanation. There is no assumption that A1101 means missing language files.
Four synthetic tests cover classification, raw-error privacy, startup failures
and actionable recognition failure without retries or playback. Two review states
cover Dictation and service-error messages. These diagnostics are not proof of a
fix for the physical-device failure.
Reference: [Apple speech task errors](https://developer.apple.com/documentation/speech/sfspeechrecognitiontask/error).


**Physical follow-up, 6 December:** after the phone Dictation check was requested,
the user reports “Fixed microphone working” on the existing build 41.1.0. Exact
setting changed and Speech error code were not captured; do not claim a confirmed
root cause. Progressive transcription, explicit search/results, cancellation and
room/case acoustic checks remain separate acceptance items. Clearer diagnostics
are staged in `45af8af` for the next build; no replacement beta is needed solely
for this reported recovery. Eleven local checks passed; native CI pending.


**Diagnostic validation complete, 6 December:** source `45af8af` passed
[run 47649201865](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47649201865):
104 native tests (98 unit/snapshot + six UI), six additional iOS 26 trust tests,
and the unsigned device archive. Eleven local project/distribution checks passed.
All 77 captures covered: 71 pixel-identical to build 41, four changed and two new
visually inspected. Recovery messages fit the existing Find layout; remaining
live-capture differences were reviewed, with no layout change observed.
Native artifact `15987806957`, SHA-256
`03bede41ea4eaf9a3822e181ecf206c812113dcd698bc9f685f6ac8c977108d0`.
Diagnostics are ready for the next beta; no new TestFlight build was uploaded.
User already confirms microphone working in existing 41.1.0; full voice-search
acceptance remains separate. Pairing, Pi bridge and Windows fallback unchanged.
