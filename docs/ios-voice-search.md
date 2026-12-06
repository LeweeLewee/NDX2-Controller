# Native voice-search beta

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

Local project/distribution checks: 11 passed. Native compilation, lifecycle tests,
visual review, signed upload and phone acceptance are pending.
