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
checks that Back exits without reopening the microphone. Cloud results and visual
review are pending.

Phone acceptance remains separate: judge animation visibility and character at the
normal viewing distance, try Answer followed by Back, and return from a selected
album to results and Now.
