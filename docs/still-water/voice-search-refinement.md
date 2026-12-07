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

Corrected source is gated through release run 47819240415, tag
ios-preview-live-2026-12-07-voice-pool-r1. Validation/upload are pending; no build 46
availability is claimed yet.

Phone acceptance remains separate: judge animation visibility and character at the
normal viewing distance, try Answer followed by Back, and return from a selected
album to results and Now.
