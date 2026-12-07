# Evidence ledger

> **7 December 2026 status:** For the current accepted build and evidence scope, start with [current-software.md](current-software.md). This is a chronological record: do not treat an old pending observation as a current blocker.

## D033 voice-first Find and icon review — 25 September 2026

Final source `1fddc6ac877e36c8e072acf2acba311bebd17459`, tag `ios-preview-2026-09-25-5`, [run 36186308393](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36186308393): **25 native tests passed, zero failed/skipped**, and unsigned device archive passed. Nine local project/distribution checks and generated-project consistency passed. No bridge/firmware changes or live NDX/speech tests occurred.

Find now opens idle voice input; recording requires a microphone tap. Type instead opens a text entry mode; Use voice returns idle. Explicit typed or spoken submissions share Results, filters, row membership, details and bounded Back history. Mode changes and Back cancel recording; invalid/oversized input does not search. Model/UI tests verify these transitions and no playback mutations. NOW uses a 48-unit palette-coloured heart (outline/filled), 40-unit Find/Library icons with accessible labels, and no duplicate microphone entry. Resting artwork grows 272 to 296 units with its vertical centre retained; metadata shifts right by 24 units and preserves the right edge.

The first run at `34ca2e4` passed 24/25 tests: XCTest failed to terminate the prior app instance before the existing phone-layout test could launch. New model, snapshot, voice and keyboard tests passed. A fresh final runner passed the complete suite without weakening that test.

Artifact `10886282209` SHA-256 `fb18c46f4ec50deb52420aafece4bee722e4025275017e338594c2ae13bbe032` was downloaded and verified. `local/ios/review-find/review.html` retains 36 original native captures. Reviewed the ivory filled heart, resting artwork, long title, idle Find, typing and recording screens. The system-keyboard capture includes the iOS typing tutorial; the text field, mode switch and search remain above it, and the typed-submit tests passed. OS keyboard UI and physical mounted-phone acceptance remain separate from fixture validation. Signed upload succeeded at 2026-09-25T20:41:52Z. Apple processed **0.1.0 (4.1.0)** and the build was assigned to the existing internal group; **Testing** was visibly verified. No new tester/invitation or public release was created.


## D032 safe-area layout validation — 25 September 2026

Source `6f0b9afa49da5e6953c17664bdc5987e312a9524`, tag `ios-preview-2026-09-25-4`, [run 36178335036](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36178335036): **23 native tests passed, zero failed/skipped**, and unsigned device archive passed. Nine local iOS project/distribution tests and generated-project consistency passed. Bridge and firmware were unchanged; no live tests ran.

The locked landscape host now retains the system safe area and an extra 8 pt inset. A noninteractive music field extends under the notch/home area and across the entire screen, replacing the black frame. Like is compact and borderless beside the album, whose text target is bounded to leave a gap. Secondary headers expose a single plain Back action with previous-screen history. Other proposed layout rearrangements were not adopted.

The first run compiled and passed model/snapshot checks, but Previous/Next measured 71.8168 pt against the 72 pt UI minimum. Their invisible hit widths increased from 96 to 98 design units with icon centres unchanged; the minimum was retained and the final run passed. Play/Pause has a 76 pt minimum inside the smaller safe content area; physical readability remains a user gate.

Artifact `10883422826`, SHA-256 `783ff2f5e738b45a046c367f0b66d603c826a35674b10446114b1ed5859ad121`, downloaded and verified. The local gallery `local/ios/review-safe-area/review.html` retains 31 native captures. Final full-phone NOW/album and Find/Settings captures were inspected. This proves simulator layout and fixture behavior, not physical mounted-phone acceptance. Signed internal upload succeeded at 2026-09-25T19:24:42Z. Apple processed build **0.1.0 (3.1.0)** and it was assigned to the existing internal group; the visible status is **Testing**. No new testers or invitations were created.


## D032 native remediation validation — 25 September 2026

The user reported unused screen space, small type/transport targets and lost navigation/collection actions in the first TestFlight preview. Source inspection confirmed the fixed 755 × 346 pt host and missing NOW links. D032 authorizes remediation rather than treating the earlier snapshot pass as user acceptance.

[Final run 36174233828](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36174233828), source `dbd5c379c0c57e58bdab6a360a01e214f80d65bd`, passed **23 native tests**, with zero failures/skips, under Xcode 26.3 / iOS 26.2 SDK and iPhone 11 / iOS 18.6 simulator. It also passed the unsigned iOS device archive, distribution signing, code-sign verification and internal-only upload as **0.1.0 (2.1.0)**. Apple processing completed and the build was added to the existing **Naim NDX2 Controller TestFlight** internal group; Apple shows **Testing**. No additional tester or invitation was created. The native interaction test verifies actual phone target sizes and NOW artist/album navigation, Like/Unlike, Follow/Unfollow and album Add/Remove. Model tests cover per-reference isolation, row identity and browse-state preservation, Library addition/removal, unavailable membership and uncertain-write retention. Existing wake, keyboard, contrast, layout, lifecycle and no-replay checks remain enabled.

The first remediation run compiled and passed interaction/model tests but failed the eight-unit row-gap gate after typography enlargement. Row pitch increased to 88 units with a 72-unit text target; the same gap test then passed in run 36173653048 and again in the final run. No gate was weakened. The full offline suite passed 146 Python tests after one unchanged rerun of the already recorded Windows origin-test socket-abort; five JavaScript tests, six silent TLS demo stages and project generation checks passed.

Final artifact **10882550286**, `still-water-ios-2`, SHA-256 `f1b5b573b640afa31bf1edcbe5b70918d8ead2dabed282f680a151bbc3ef9146`, was downloaded and its digest verified; expiry 2 October 2026. The full ZIP and **31 original native captures** are retained under ignored `local/ios/`, with gallery `local/ios/review-remediation/review.html`. Full-phone NOW and album captures and the new artist/track membership states were inspected. Changed captures were reviewed; unchanged captures match the earlier inspected pixels. A brief disabled membership state after navigation reflects awaiting the next authoritative read, not a guessed saved state. System keyboard/home indicator remain OS-controlled.

Managed iOS files were copied back only after verifying the original versions matched the pre-remediation source; unrelated original-checkout work, bridge routes, firmware and retained design references were preserved. No live NDX, playback, volume or speech occurred. Signed distribution does not prove physical readability, mounted interaction, battery runtime or user acceptance.

## First signed internal TestFlight build — 25 September 2026

**Internal TestFlight ready — 25 September 2026:** version **0.1.0 (1.2.0)** was signed and uploaded from `eb72f22fe764f91687e16bff5f4a74714ba56102` in [run 36166397352, attempt 2](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36166397352). All 19 native tests passed. Apple processed the build and reports **Ready to Test**. The user-created internal group **Naim NDX2 Controller TestFlight** contains this build and only the explicitly approved tester, whose status is **Invited**. Build distribution is **Manual for Xcode Builds**. Phone installation and hands-on acceptance remain unverified. This is the compile-time silent fixture preview; live bridge, playback and speech remain disabled. This checkpoint supersedes older pending-signing/upload statements below.

The first upload attempt stopped during keychain setup before upload. Repackaging the same certificate/key into a macOS-compatible PKCS12 container resolved the failure; no app/workflow change or new certificate was needed. The compatible local package is additionally protected with current-user Windows DPAPI; GitHub transfer used environment-public-key encryption. Only the certificate-package secret changed. The retry retained the successful validation job and completed archive, code-sign verification and internal-only export/upload. Private receipt/logs are retained under ignored `local/ios/`. Validation artifact 10878875181 has SHA-256 `fa063adaa3a66f52595bd8a624a40fae6b3e78c6b4b8bfd1c9e3fd1af2ad8105`; exact validation JSON is retained under `local/ios/testflight-validation/`. This is distribution evidence, not physical runtime or design acceptance.

Last updated: 21 September 2026.

## Detailed-design entry audit — 20 September 2026

Repository inspection confirmed `software-feasibility-v1` resolves to commit `aa070fc0af4a616f769a7c0f15790831c90c112c`, matching HEAD at phase entry. No code or tag was changed. The user confirmed Waveshare was not purchased and reopened the display choice to include an old Android phone (D016). Model/version and hardware inventory remain unknown. New phase, deployment, interaction and candidate experiment documents are plans only: no board current, touch wake, microphone, Pi deployment or enclosure fit was tested in this audit. Existing untracked packaging work was left untouched. The album-save browser discrepancy is recorded as deferred B01 with unknown cause.

| Claim | Status | Evidence / limitation |
| --- | --- | --- |
| NDX 2 local API reachable | Observed | HTTP 15081; API 1.4.0, firmware 3.11.0.5662 |
| Native TIDAL enabled | Observed | Native input returned; supportsTidalMax=1 is capability metadata, not a playback-quality test |
| TIDAL favourites available | Observed | Native favourites include playlists, artists, albums and tracks |
| Native content browsing | Observed | Playlist returned 50 tracks; artist returned albums; albums returned tracks |
| Native single-track launch | Observed | Returned track reference plus cmd=play caused native queue and advancing playback |
| Native source identification | Observed | sourceDetail=tidal and queue class object.track.tidal |
| Audio carried by our test process | None | Process made JSON requests only; no audio fetch, decode or relay |
| Audible output | User confirmed | Music was audible during the volume trial; packet-level cloud route not independently checked |
| Playback quality | Observed at 24-bit/44.1 kHz | User corrected Naim app setting from High to Max; API changed lossless to losslessHd. Same native track command then returned FLAC 24-bit/44.1 kHz, playing state, error=0 |
| Stop behaviour | Observed, asynchronous | Immediate read stale; subsequent state=1, position=0, no longer active playback |
| Digital levels/room trial | Failed audible test; superseded by System Automation | Readback accepted 13 → 5 → 13, but user confirmed no audible volume change. This endpoint does not establish working amplifier control in the current setup |
| Existing wired System Automation | User confirmed | Both the NDX remote and Naim app control amplifier volume. The native command is now identified and tested; see [targeted capture investigation](research/system-automation.md) |
| System Automation command discovery | Static app evidence; both directions audibly confirmed | Android AutomationAPI and LeoAutomation specify GET automation?cmd=irVolumeDown/irVolumeUp with boolean repeat. Single taps were inconclusive. A press plus four held frames produced user-confirmed volume decrease and increase; player error remained 0 |
| Selective PAC recorder on phone | Failed; app access restored | NDX disappeared from app; no phone request reached the recorder. Recorder stopped and user confirmed visibility restored with proxy Off. Computer forwarding checks did not establish phone compatibility; retire this route |
| Full catalogue search | Unresolved | Exploratory GET query/path variants returned 400; correct syntax unknown. This does not prove search unavailable |
| Separate TIDAL metadata search adapter | Live search and pagination passed | Own app authenticated; artists, tracks, albums and playlists returned results and a distinct next page. Search-to-native-track playback has now passed through the UI |
| Collection pagination | Observed | favourites/albums with offset=0 and 2, limit=2 returned distinct successive pages and totalCount |
| Artwork retrieval and cache | Observed | Returned resources.tidal.com JPEG fetched (41,661 bytes), visually checked; second lookup reused cache. Host restriction, byte cap and eviction covered offline |
| Prototype Now Playing cover art | Observed | Player-supplied image loaded at 640 × 640 in the browser and was visually verified; albumName also displayed. No playback commands issued during this check |
| Album/playlist launch | Observed | cmd=play populated native queues of 11 and 50 tracks and started first tracks |
| Queue append/insert/remove/reorder | Observed | playLast appended; playNext inserted after current; DELETE removed returned queue reference; move placed item before destination |
| Next/previous, pause/resume | Observed | Titles and current queue references changed; pause state=3 held position, resume state=2 advanced |
| Automatic track transition | Observed | Seek near end followed by automatic next album track, native source retained, error=0 |
| Audible gaplessness | Not verified | Two-second state polling cannot measure an audible gap |
| Controller reconnect | Narrow test passed | New client read current track and advancing position during playback; no network or device outage induced |
| Long-term reliability and app coexistence | Not fully tested | Native app comparison pending; no concurrent command stress or authentication renewal test |
| Home Assistant reachable | Observed | Recognized page, HTTP 200; no login/configuration changes |
| ESP32 implementation | Not built | Computer-side HTTP prototype only |
| Battery and display performance | Not measured | Waveshare ESP32-S3-Touch-LCD-4.3B is the preferred candidate; final selection and physical validation pending |
| Hardware design and BOM | Planning record only | Manufacturer references and user preferences recorded in docs/hardware; no purchase, touch-wake or runtime evidence |

## Test conditions

The native playback trial began with no current music and an empty queue. It selected Eternity by Alex Warren from a previously returned album listing. The NDX reported error 0, playing state 2 and advancing position. A stop was sent after approximately nine seconds of polling; the later state showed the transition had completed. The test left one item queued and made no volume adjustment.

Filtered live JSON reports are retained locally under ignored `local/evidence/`. They are intentionally not committed because they contain personal listening metadata. The committed record summarizes the evidence without account data. The original one-off scripts remain outside this repository; only the reusable read-only probe has been imported.

## Expanded live tests — 20 September 2026

The user explicitly authorized replacing sessions and using the NDX freely. Tests began with existing playback and a previous test queue. No amplifier volume, power, network or account setting was changed. Albums and playlists replaced the queue; queue edits were checked by subsequent listing rather than HTTP status alone. All returned queue entries remained object.track.tidal. The final automated transition test confirmed state=1 and position=0 after stop, leaving the test album queued.

Observed transport values on this firmware are 1=stopped, 2=playing, 3=paused. Seek positions and now-playing duration are milliseconds; browse-track duration is seconds. Queue limit was ignored, unlike collection pagination. Controller reconnection means recreating the client only, not recovery from an actual Wi-Fi outage. Whole-playlist loading was checked for one 50-track playlist, not a large multi-page playlist.

The reusable native client and explicit transition test now live in tools/. Twelve offline tests passed, covering native references, rejection of URL/parameter injection, response bounds, request methods, page bounds and transport values. Filtered trial and transition reports remain in ignored local/evidence/.

The quality discrepancy was resolved: the user corrected an earlier report and confirmed that the Naim app was set to High, then changed it to Max. API bitrate changed from lossless to losslessHd. Replaying the same native track reference with the unchanged cmd=play request returned 24-bit/44.1 kHz FLAC and error=0. The final quality test paused at position 2136 ms, state=3. Higher sample rates such as 96/192 kHz have not been demonstrated. No separate audio transport or controller-supplied stream URL was introduced.

An additional album remained 16-bit/44.1 kHz with Max enabled; Max does not imply every recording is high-resolution. Fifteen offline tests now pass including the bounded artwork cache. A temporary user-configured HTTP proxy captured Naim app reads and encrypted connections to api.tidal.com. HTTPS was not decrypted; no credentials or response bodies were recorded. No amplifier-volume command appeared. This is a lead for separate cloud metadata search, not proof that the NDX lacks a search endpoint. The proxy was stopped after the user finished.

Queue selection with PUT current also passed: the returned second-track reference became current and started playback. Final device state after that test was stopped (state=1, position=0), with the 17-track test album queued. Max was retained; no amplifier-volume command was sent by our scripts.

## Audible volume trial

The user authorized an audible volume comparison. With output mode unchanged, a native TIDAL track played while PUT /levels/room changed the reported setting from 13 to 11 and back to 13. Subsequent reads confirmed those values and advancing playback. Cleanup confirmed volume=13, mute=0, stopped state=1, position=0 and error=0. The user confirmed audible music but said the change was unclear. This result is inconclusive for amplifier control; it is not a pass or proof of no effect.

A second trial used a larger reduction, 13 → 5 → 13, without exceeding the starting setting. Readback confirmed each level; final state again showed stopped, position=0, volume=13, mute=0 and error=0. The user confirmed no audible volume change. This is a failed audible-control test for /levels/room in the current setup, not a failure of native playback or proof that System Automation is unavailable. Neither trial changed the fixed/variable output mode. Keep volume out of the implemented control client until the actual amplifier command is identified and verified.

### Capture-only recorder limitation

A follow-up recorder restricted to one phone and allowlisted status reads prevented the Naim app from showing the NDX. Its log showed blocked device-description requests on a separate advertised port, plus startup reads and paginated input/favourite queries outside the allowlist. This capture cannot establish amplifier command behaviour. The recorder was stopped immediately after the user reported the problem. Direct system, power and now-playing requests all returned HTTP 200; the streamer remained on and stopped with error=0. The user turned the phone proxy Off, reopened Naim and confirmed that the NDX was visible again. App access is restored. Do not repeat this restricted proxy workflow as a working capture procedure.

## Away-from-home development

The next service-discovery attempt timed out. The user confirmed the computer is away from the home network; this is not evidence of an NDX failure. No live mutations were attempted in that session. Independent development added a public TIDAL metadata adapter, bringing the passing offline suite to 22 tests. Live catalogue search remains unverified.

## Live public TIDAL catalogue — 20 September 2026

With explicit user approval, created the project's own NDX2-Controller developer application and used its client credentials for metadata requests. Searching for Massive Attack in GB returned 20 included resources for each of artists, tracks, albums and playlists. Each relationship endpoint returned 20 results and a distinct 20-result next page using the returned cursor. The report is kept in ignored local/evidence/tidal-live-catalog.json; credentials and access tokens were not written to project files.

Live results exposed that included-object ordering differs from result ordering. The CLI now resolves metadata against relationship data order. A repeat live check with this helper returned Massive Attack first among artists, Teardrop among tracks, Mezzanine among albums and Massive Attack Essentials among playlists. The offline suite now contains 23 passing tests, including shuffled metadata and missing metadata coverage.

These were catalogue-only requests: no audio manifest, audio transfer or NDX command was requested. The computer remains away from home, so candidate IDs have not been resolved or played on Naim. Personalized cloud resources, user OAuth and full TIDAL feature coverage remain unverified. The temporary loopback test service was stopped and the app secret left hidden in the portal.

## How to update this ledger

### Computer UI prototype — 20 September 2026

Published the revised design concept using the user's selected Waveshare ESP32-S3-Touch-LCD-4.3B without case. The hardware/BOM work remains separately maintained. Implemented the first 800 × 480 browser prototype and a loopback-only Python bridge. Browser inspection verified the now-playing layout, search/type filtering, album/track detail, demo play, next, pause, queue listing/addition and Back navigation. These checks used silent demo fixtures, not the NDX.

All 28 offline tests passed, including native-reference resolution before play and HTTP origin/host restrictions. The loopback test required local-socket permissions; it initially failed under the restricted network sandbox and passed with those permissions. No NDX commands were issued. Live UI integration, actual artwork display, queue-edit controls, embedded keyboard, physical touch usability and power measurements remain unverified or unimplemented as described in [prototype documentation](prototype-ui.md).

Record date, firmware, initial state, exact operation, observed result and final state. Distinguish API acknowledgement from actual state change. Link sanitized fixtures or local report filenames as appropriate. Never mark a capability complete solely because an endpoint exists or returned HTTP 200.

## Home-network UI and AI discovery — 20 September 2026

The user confirmed the computer was back home. Initial NDX status was stopped, native TIDAL source, error=0. Public TIDAL search in the browser returned Teardrop, which resolved through native browse. Browse descriptors are object.tidalTrack, object.tidalAlbum and object.tidalPlaylist, distinct from queue class object.track.tidal. The validator now requires an exact matching browse class and reference.

After announcing the test, Play now in our UI started Teardrop. Device samples showed playing state=2, positions 18111 → 21083 → 24055 ms, source=inputs/playqueue, sourceDetail=tidal, 16-bit/44.1 kHz, error=0. The queue contained one object.track.tidal. Cleanup confirmed stopped state=1, position=0, error=0. No volume command was sent. Filtered evidence: ignored local/evidence/ui-native-search-play.json.

The OpenAI project key was created securely and saved to the approved ignored destination. Live AI requests and refinements passed. Explore on a Tycho recommendation returned live TIDAL artists; selecting Tycho opened native Naim albums without playing music. 34 offline tests pass. The user tested Speak with the Bonobo request and confirmed: “Transcript appears correctly.” This verifies microphone capture and live transcription in that browser session, not future ESP32 hardware.

## System Automation UI verification

After user confirmation of both volume directions, Now Playing gained amplifier minus/plus controls. Browser inspection verified layout, disabled controls during each live request, re-enabled controls afterwards and a successful up-request acknowledgement. A down then up pair was exercised through the UI; playback continued. Exact physical starting-level restoration is not claimed. All 42 offline tests passed, including disabled-automation rejection, fixed burst length, stop-on-timeout without retry and rejection of numeric/extra volume parameters.

## TIDAL collection and Back navigation — 20 September 2026

The project's developer application now allows collection.read and collection.write with a loopback callback. The user completed music-account sign-in. OAuth PKCE and account collection reads worked. Initial full album and artist scans hit HTTP 429 after several pages; adding paced reads and a bounded Retry-After wait resolved the live checks. Null optional catalogue metadata is also handled defensively, but was not established as the cause of the live failure.

Real save → read-back saved → remove → read-back unsaved round trips passed for an initially unsaved album, track, artist and playlist. The album was Blue Lines, track Teardrop, artist Massive Attack and playlist Massive Attack Essentials. Mezzanine was already saved and was left unchanged. All test-added items were restored to unsaved. The ignored report is local/evidence/tidal-library-live.json. These requests did not send transport or amplifier commands; playback remained native TIDAL. Synchronization timing in the Naim app has not been observed.

Browser checks confirmed Back in AI discovery and album detail, restored search results after Back, and the real track heart changing from unsaved to saved and back to unsaved after UI clicks. Navigation tests cover query/type/cursor/scroll restoration and failed-browse recovery. The suite passes 49 Python tests and three JavaScript tests. This is computer-side proof; physical touchscreen and persistent sign-in deployment remain open.

## Now Playing album and artist shortcuts — 20 September 2026

Added exact TIDAL album/artist relationships from track IDs, including multiple-artist selection, plus clickable album and artist names on Now Playing. Live browser testing during Rhye playback opened Woman from its album name, then Rhye from the album detail link; both exposed the existing save/follow control and Back. No playback, volume or library mutation was needed for this check. Tests reject mismatched item IDs and unrelated included metadata, preserve multiple artists and keep metadata links separate from native playback authorization. All 52 Python tests and three JavaScript tests pass.

## Album search-result hearts — 20 September 2026

Album results now show separate saved-state heart buttons without nesting controls inside the album-opening button. Live UI checks saved Blue Lines (2012 Mix/Master), observed its filled heart while staying in search results, then removed it and observed the empty heart. The initial unsaved state was restored. Mezzanine remained saved. Search context and scroll position are retained; unknown state is not represented as unsaved. Five JavaScript tests pass, including distinct row identities and mutation targeting independent of the current detail selection. No backend or playback path changed.

## River Stone mechanical reference and packaging - 20 September 2026

Manufacturer 4.3B drawing visually inspected: lens 112.4 x 75.1 mm, VA 95.54 x 54.36 mm, maximum depth 17.4 +/-0.3 mm. The physical visible-area ratio must not be inferred from 800 x 480 pixels. [Source archive](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4.3B/ESP32-S3-Touch-LCD-4in3B_Drawing.zip).

The reproducible [River Stone layout generator](../tools/river_stone_layout.py) checks three rectangular installation reservations against an inset elliptical footprint, each other and the rear plane of a 50-degree screen with 17.7 mm depth allowance. Checks pass; smallest normal clearance is 3.01 mm at the charger. This is partial analytical packaging evidence, not full shell fit, printed fit, component compatibility, stability, electrical validation or measured battery life. See [results](hardware/river-stone/clearance-checks.json).

## Display selection update — 21 September 2026

The user ruled out repurposed phones for the visual-design reasons recorded in D015 and selected Waveshare ESP32-S3-Touch-LCD-4.3B without case (D017). This is a design decision, not hardware evidence; no phone test failure is claimed. No purchase or new bench measurement is recorded; HP-01 is the next experiment.

## Repository reconciliation — 21 September 2026

Reconciled the detailed-design drafts with published commit `4e487da`. Preserved D015's dedicated-display rationale and assigned the draft bridge partition D018, updating its references. The River Stone layout was already tracked in `ef2576c`; corrected the phase plan's stale untracked-work description. The frozen `software-feasibility-v1` reference is unchanged. This is documentation reconciliation, not new firmware, deployment or hardware evidence.

Validation: 52 Python tests and five JavaScript navigation tests passed on the development computer. Documentation local-file links resolved and decision IDs were unique. Python 3.14 emitted a non-failing ResourceWarning while cleaning up a synthetic HTTPError fixture; no production code was changed. No live device commands were run.

## 21 September 2026 — M2 software fixtures (no live hardware)

Development-host synthetic tests and `python tools/m2_demo.py` pass a real localhost TLS/pairing slice: authoritative Now Playing, paginated search, album native-resolution simulation, one play request, refreshed player/queue state, Back context, three collection states, voice review/cancel/search and wake with no command replay. Protected Windows DPAPI restart/rotation, single-flight renewal, replacement failure, revocation, wrong server trust, durable duplicate/uncertain-command handling and stale-state gating are covered by offline tests. No real Naim or provider command was sent.

Official Waveshare archive downloaded privately and checksum-pinned; preparation generated an ESP-IDF 5.2.0/LVGL 8.4.0 fixture tree. Follow-up tooling installation enabled successful ESP32 firmware and Windows SDL/LVGL compilation, with two passing native C tests. The compiled UI passed a paired localhost TLS fixture flow, including Back, one silent native-play request, refreshed state and voice review/cancel; six framebuffer captures remain in ignored local storage. The album-detail capture was inspected for long-title readability. The final Python rerun passed 69 tests after one prior Windows 10053 failure in an existing HTTP test; JavaScript passed five tests. These are desktop and compilation results only. No flashing, Pi inventory, physical screen/touch/sleep/battery/microphone, power or P3/P4/P5 evidence was added. See [implementation limits](m2-software.md) and [vendor review/build instructions](../firmware/README.md).

Final M2 validation: 69 Python tests, five JavaScript tests and all five silent HTTPS demo stages passed; Python compileall and Git whitespace checks passed. The reference tag remains unchanged.

## 22 September 2026 — UI design approval and chat closeout

The user explicitly approved the final browser review after icon-only Search. [Approval](ui-review/approval.md) records the SHA-256 of the unchanged source; [closeout](m2-closeout.md) consolidates implementation and prior validation. This is desktop design acceptance, not native LVGL parity, new live observations or hardware evidence. Closeout edits documentation only; no new full-suite run, audible test, flash or physical trial was performed. Superseded review notes are retained as history.


## Shared approved UI implementation — 22 September 2026

The approved direction is now implemented as native C/LVGL slices: Playing layout and controls, filtered search, nested details and membership, collection/queue reads, immediate-record voice search and Settings. See the [parity inventory and actual evidence](m2-ui-parity.md) for implemented behavior and remaining integration gaps. Desktop evidence: 72 Python tests, five JavaScript tests, two CTests, five-stage TLS demo and expanded native LVGL/TLS smoke passed. HP-01 and physical P3/P4/P5 remain open; the hardware-arrival checklist is unchanged.


Final firmware validation, 22 September 2026: `python tools/build_m2.py esp32` **passed** with the final shared sources, pinned ESP-IDF v5.2 and LVGL 8.4.0. Application image `0x925b0` bytes fits the `0x100000` partition with 43% free. No flashing or efuse operation was run. This is compiler/linker evidence only; the default-disabled protected network path and physical behavior remain unvalidated.

## River Stone shell geometry - 21 September 2026

Created shell/cover STEP solids and STL meshes around the selected Waveshare (D017). The manufacturer STEP imported with 694 solids; the fit calculation uses a conservative 112.6 x 75.3 x 17.7 mm module envelope. A real cavity exposed collisions not captured by the previous plan-view approximation. Revised power reservations and cover-fastener positions now clear the shell and display. A continuous 120 mm vertical insertion sweep through the empty shell passes after hidden internal clearance relief. See [CAD study and exact checks](hardware/river-stone/shell-v1/README.md).

The delivered shell uses a separate inner loft after the constant-offset approach failed downstream solid operations; normal wall thickness is not certified. Shell, cover and module-envelope STL meshes are watertight, consistently wound, positive-volume single components within 256 mm bounds. No slicing, physical fit, retention-load, electrical, antenna or thermal test was performed. The exterior facet/crown, screen retention, ports, microphone space and print support requirements remain unresolved; these are study files rather than a build release.

## River Stone retention and print audit - 21 September 2026

[v2 study](hardware/river-stone/shell-v2/README.md) adds two internal retainers, four bosses and two small fastener-fit coupons. All seven exported meshes pass watertightness, winding, positive-volume and single-component checks. Retainers clear glass/PCB proxies and reserved power volumes; the continuous insertion sweep clears fixed bosses with retainers removed. Actual supplier-detail contact and glass loads remain unverified.

A proposed front-edge fillet produced open STL meshes despite passing CAD validity and was removed. The delivered exterior retains the v1 surface. A 2,048-ray audit found minimum sampled directional depth 0.764 mm at the lower rim and a 0.938 mm crown sample. This does not certify global minimum thickness. Overhang area above a 45-degree criterion is approximately 14,874 mm2 underside-down and 3,950 mm2 screen-facet-down; these are not slicer support estimates. Wall refinement, actual slicing and physical fit remain required before full-shell printing. No physical, electrical or live-device tests were performed.

## River Stone reinforced shell - 21 September 2026

[v3 CAD study](hardware/river-stone/shell-v3/README.md) reinforces the lower rim, lowers the upper cavity to add crown material, extends the cover bosses through the ledge, and adds a 2 mm screen-facet bevel. The matching cover is smaller to clear the reinforced rim. The bevel passes both CAD and mesh validation, unlike the earlier broad fillet. Seven meshes are valid closed single components; all applicable envelope clearances and continuous display insertion checks pass.

The final seeded 10,000-ray audit reports minimum sampled normal depth approximately 1.000 mm at the screen lip, with zero samples below 1 mm at 0.0001 mm numerical tolerance. First/fifth percentiles are 2.065/3.000 mm. An intermediate 0.746 mm screw-hole/ledge junction was reinforced before this final check. The audit and mesh reports identify the same final STL hash. Discrete sampling does not establish a global minimum or strength. Overhang screening remains substantial: 13,795 mm2 underside-down and 5,328 mm2 facet-down. No slicing, physical fit, glass-load or powered testing occurred; full build release remains pending.

## River Stone offline P1S slicing - 21 September 2026

[OrcaSlicer 2.4.2 study](hardware/river-stone/slice-v1/README.md) uses the bundled P1S 0.4 mm machine profile, compatible 0.20 mm process and provisional Generic PLA/textured-PEI settings, with three walls and 15% infill. Coupon slice exits successfully, reports inside-bed placement and no supports, and estimates 15m49s / 2.73 g. The committed 3MF contains the same G-code hash as its result report. Selected toolpath layers were rendered and inspected; nut-pocket/screw geometry remains present. No physical fit has been proven.

Normal automatic-support baseline estimates: underside-down 7h43m59s / 289.08 g; facet-down 6h18m02s / 224.85 g. Feature-tagged extrusion sums give 74.44 and 21.84 cm3 of commanded support respectively, excluding Custom startup/purge. Facet-down trades lower estimates for contact between the textured bed and visible front. No final orientation or finish was selected. All slices retain warning 1000C001 (bed temperature versus filament) with the inherited 55 C PLA plate setting; this has not been suppressed or physically resolved. Full-shell printing remains unreleased. No printer commands or physical tests were performed.

## 22 September 2026 — Larger battery source review

Reference evidence only, no physical test: [larger battery review](hardware/larger-battery-review.md) records visually inspected PKCELL drawings. BAT0014 maximum 69.5 x 57 x 20.5 mm body is dimensionally contained by the current 80 x 64 x 26 mm reserved battery box; cradle/cable fit remains unverified. BAT0015 maximum 75 x 69.5 x 20.5 mm body exceeds its short dimension. Live Pimoroni variant data reports BAT0014 £25 and available. Adafruit BQ24074 published Eagle schematic blob a97e12c1628a74e95eb0af333206ff6f3706126c connects TMR to GND; TI states this disables safety timers. This resolves the source timer question, not actual delivered board revision or charging behaviour.

## M2 authenticated artwork checkpoint - 22 September 2026

Authenticated bounded artwork renders in shared LVGL Playing/detail screens using silent local JPEG fixtures. Voice Restart now cancels pending transcripts. Fresh validation: 77 Python tests, five JavaScript tests, three CTests, both TLS demos, desktop and ESP32 builds passed (`0x92c00`, 43% free). Native artwork/changed-cover pixels were inspected and asserted. See [limits and detailed evidence](m2-artwork.md). Live artwork/quality, deployment-host resource profiling, provisioning/preferences and physical HP-01/P3/P4/P5 remain open. No audio or hardware operation occurred.

## M2 local preferences - 22 September 2026

Local palette, brightness intent and timeout persist across separate native desktop launches. Bounds/checksum, atomic replacement, writer locking, corrupted storage, coalescing and save failures have native tests. Restored Settings pixels were inspected. Fresh evidence: 77 Python tests, five JavaScript tests, four CTests, both TLS demos, preference restart smoke and both builds passed. The ESP32 NVS adapter is compiled only; hardware brightness/sleep and physical durability remain open. See [details and limitations](m2-preferences.md). No live Naim or hardware operation occurred.

## M2 offline recovery - 22 September 2026

Desktop startup outages, late pipe replies and helper recovery are fixed without retrying commands. Shared LVGL detects bridge restarts, rejects expired snapshots, bounds pending state, clears stale artwork/membership and preserves browsing while consuming old gestures. Silent fault injection proves one play and one volume request despite lost replies. Fresh evidence: 80 Python tests, five JavaScript tests, four CTests, TLS/native/preference/recovery demos and both builds passed (`0x971f0`, 41% free on ESP32). The screenshot harness now flushes current LVGL pixels before capture. See [recovery scope and evidence](m2-recovery.md). No live Naim or hardware operation occurred; physical gates remain open.

## M2 enrollment and revocation foundation - 22 September 2026

The [offline provisioning slice](m2-provisioning.md) adds protected enrollment intent, origin/trust-bound controller records, durable uncertain/revoked states, local ID inventory and setup-code cancellation. The desktop helper enforces new record bindings while preserving legacy fixtures. Fresh evidence: 93 Python tests, read-only TLS enrollment/revocation/re-pairing demo, native UI/artwork smoke and outage-recovery demo passed. No C/ESP32 or UI changes; prior build evidence was not rerun. Production setup UI, physical installation and HP-01/P3/P4/P5 remain open.

## Host setup console - 22 September 2026

The [operator setup flow](m2-setup.md) adds local status, hidden-code pairing, explicit read-only verification and confirmed local forgetting. It rejects piped secret input and echo fallback, retains durable unknown outcomes and supports local recovery without a trust file. Fresh evidence: 107 Python tests, setup/TLS fixture demo and enrollment regression demo passed; zero live commands or real credential changes. Native UI/firmware are unchanged. Physical terminal echo and deployment/hardware gates remain separate.

## Certificate renewal and trust recovery - 22 September 2026

The [trust lifecycle slice](m2-trust.md) proves same-CA leaf renewal retains pairing and expired/wrong-host/unexpected certificates fail. An explicit same-origin `trust-update` verifies a snapshot before atomically replacing the saved binding; status reports the saved digest for interrupted recovery. Fresh evidence: 118 Python tests plus trust/setup/provisioning TLS demos passed, with no live commands or real certificate changes. Native UI/firmware and physical gates are unchanged. Production certificate installation and ESP32 rotation remain separate.

## Portable desktop package - 22 September 2026

The [desktop package](m2-package.md) bundles the validated native executable, SDL and isolated Python runtime with a launcher and setup entry point. Explicit client dependencies exclude bridge/provider adapters. Launch/setup enforce external pairing/trust/configuration; preferences remain per-user or explicitly external. Fresh evidence: 126 Python tests and extracted native/TLS package acceptance passed; a second clean installation retained byte-identical pairing/preferences without command replay. This is a portable development build and upgrade-layout rehearsal on the current Windows host, not a signed release, clean-OS certification or physical deployment.

## User trial: Play/Pause and visual finish - 22 September 2026

The packaged standalone fixture revealed a real gap: transport commands were acknowledged but snapshot state always said playing, so Pause never changed to Play. Both shared C and Python TLS fixtures now update paused/resumed state; starting a new track restores playing. The UI remains driven by the refreshed snapshot rather than optimistically changing the icon. Actual native pointer taps and icon pixels pass Pause -> Play -> Pause in standalone and TLS modes, with one pause and one resume only. 127 Python tests and five desktop CTests pass.

The user also identified that the native port is less polished than the approved reference. The approved design remains the target, but the functional native port is not yet a final visual match. Generic LVGL glyphs/type, spacing/control styling, the diagnostic status strip and fixture-only missing artwork need a focused visual-parity pass. Do not restart the design or change the approved baseline. Earlier functional parity/packaging evidence does not establish finished visual polish. No live Naim control or physical acceptance is claimed.

Play/Pause correction build evidence: desktop and five CTests passed; ESP32 compiled at `0x97260` bytes, 41% free. Standalone and TLS native pointer/pixel regressions passed. No flashing or live transport command occurred. Newer hardware-order records were preserved.

## User trial: visible Next/Previous feedback

Next/Previous had the same silent-fixture gap: commands were logged without changing track data. Both fixtures now use a three-track sequence with distinct titles/references, wrapping in either direction and resetting position to zero. Queue/current-item/detail identity stays consistent. Skipping preserves paused state; explicit Play starts the selected fixture playback state. The icons for Next/Previous intentionally stay fixed; changed metadata is their feedback. Native pointer smoke now covers pause/resume, next, previous and wrapping with one request per tap. Live Naim adapters and D011 are unchanged; this is silent simulation, not live transport validation.

Fresh transport follow-up validation: 128 Python tests, five desktop CTests, standalone/TLS native pointer and pixel checks, and the native artwork smoke passed. Both builds passed; ESP32 image is `0x97420` bytes with 41% application partition free. The Next capture visibly shows Silent track 2 at 0:00. No real audio, live device command or flashing occurred.

## Native visual polish - 23 September 2026

[Visual-polish scope, screenshots and validation](m2-visual-polish.md) records a shared LVGL refinement of D020: consistent outline icons, clearer typography, quieter status, cohesive palettes/navigation, structured lists/settings and rounded artwork. Approved layout, hit areas and playback/recovery constraints remain. Five CTests, both builds, native TLS screen/artwork smoke, transport checks, preferences restart and recovery fault checks passed; an intermittent library-state smoke timeout passed on unchanged rerun and remains recorded. ESP32 image: `0x98210`, 41% free. Native photographic artwork quality and physical acceptance remain open.

## Object-led native design - 23 September 2026

The user clarified that the approved screens were rough prototypes and authorized expert iteration for the coffee-table ornament outcome (D027). [Design gate and evidence](m2-object-design.md) records three native iterations: 280 px artwork, quieter chrome/navigation, stronger Play/Pause emphasis, bounded long titles and larger browse text. The 13-state desktop composition gate passes; photographic artwork resolution, physical readability/touch/power and user acceptance remain separate. Six CTests, 128 Python tests, native TLS/transport/preferences/recovery checks and both builds passed; ESP32 `0x98810`, 40% free. Original demo sleeves are fixture-only and never conceal missing real covers.

Desktop design delivery follow-up: an extracted-package missed-tap timeout exposed an event-to-LVGL contact handoff gap. Immediate contact registration now precedes desktop UI timers without command retries. Rebuild/six CTests and the full native TLS smoke pass; details and limits are in [the design record](m2-object-design.md).

Final object-design package gate: corrected smoke readiness/press duration and redundant desktop frame presentation. Full extracted-package UI/artwork, isolated runtime, retained external state and standalone/TLS transport checks pass; no repeated commands were added. See [the complete iteration record](m2-object-design.md).

## Chat closeout and design pause - 23 September 2026

The user retained the working prototype but rejected the visual direction and paused design work (D028). The prior designer gate must not be described as user acceptance. [Closeout](chat-closeout-2026-09-23.md) records implementation b36098d, prior tests, final package identity, local artifacts, untracked revised-design materials and continuing constraints. This is documentation-only; no application tests, live actions or physical checks were rerun. Git/diff and documentation integrity checks are the closeout validation.


## Still Water Brief A — offline bridge evidence, 23 September 2026

136 Python tests, five JavaScript navigation tests and the six-stage silent TLS `tools/m2_demo.py` passed. Eight new tests cover complete 320 × 320 reassembly against independently normalized fixture pixels, digest mismatch on changed source, partial chunks, legacy 80 response, cache payload/entry bounds, registration/expiry/corruption, strict report validation, charge thresholds, exact one-hour expiry, replacement/restart, single-flight rejection and TLS unauthenticated/revoked refusal. GET paths for root/artwork/charge remain unsupported. No new route exists.

The first restricted targeted run hit Windows access denial creating protected temporary TLS files. Normal host execution retained ACL/trust checks. One new test import bug was then corrected; the final full suite passed. This is synthetic contract and localhost TLS evidence, not deployment-host memory profiling, live artwork/NDX operation, hardware charging, physical power or UI validation. Firmware and all UI/reference material were unchanged. See D029 and the contract extension for precise behavior and remaining client obligations.


### Brief A.1 — charge reasons, 23 September 2026

Fresh requested validation passed: `python -m unittest discover -s tests -v` (137 tests), `node --test tests/test_navigation.cjs` (five tests), and `python tools/m2_demo.py` (six stages). The existing fixture exercises the same contract as the bridge and now asserts window for fresh yes/no, none before any report and stale after advancing only its injected clock by one hour. Tests additionally cover exact expiry of both yes and no decisions, invalid-report rejection without freshness renewal, fresh replacement and reset to none after restart. The TLS test verifies the fresh reason field under authentication and retains revoked/unauthenticated refusal. Protected temporary vault and TLS checks ran outside the Windows sandbox with no security checks weakened. No live NDX, UI, firmware or new HTTP-route behavior is claimed.

## iPhone hardware direction and parked Waveshare fallback — 25 September 2026

User explicitly selected iPhone 11 plus UGREEN Nexode 20000mAh PD 20W QC Power Bank and asked to park the Waveshare base. D030 records selection and physical-design scope; selection is not a test result. Fast-forwarded the clean CAD checkout through the 25 newer shared commits before editing; preserved newer bridge/Still Water work and prior hardware purchase records. Waveshare geometry, slices and reports remain unchanged, now marked fallback.

The supplied “04 Tide pool” image was read after correcting the Windows path and retained as an interface reference. Published a rear-loaded cradle/masking proposal and schematic, not new fit CAD. Apple's nominal iPhone body dimensions inform the envelope; Still Water's 118 × 54 mm aperture remains unverified. UGREEN SKU 25683 dimensions are conditional manufacturer reference only, pending exact selected variant. No new physical fit, sensor, voice, charging, runtime, slicing, UI or live-device validation occurred.

## River Stone reference clarification — 25 September 2026

User clarified original 01 River Stone is the design basis; it now governs both the body and screen/stone interface. Tide pool is retained solely as superseded history. The user also requires that mounting not obstruct the iPhone microphones. Updated the mounting proposal, D030 and continuation records. These are requirements, not evidence of physical fit or acoustic performance; no CAD, printing or device tests occurred.

## iPhone mounting layout — 25 September 2026

User authorized proceeding and repeated the selected UGREEN Nexode 20000mAh PD 20W QC Power Bank name. Used the matching manufacturer 25683 dimensions (147 × 72 × 28 mm) provisionally, without claiming an exact physical-unit match. Generated front/section/underside layout and numerical record: 50-degree phone, 151 × 76 × 32 mm bank bay, and 6 mm rear allowance beyond nominal phone depth give 15.08 mm minimum vertical separation between the bay and the infinite rear allowance plane. No curved shell, insertion, connector or microphone-passage solids were checked. Original 01 River Stone remains the only visual reference.

Created a 118 × 54 mm paper aperture registration template with a 50 mm scale. Reserved separate front/notch, rear-camera and Lightning-end acoustic zones, with interrupted gasket and open passage proposals; exact microphone locations and acoustic behaviour remain unverified. Phone service currently assumes removing the bank first. No physical sample, voice recording, power trial or new slice was performed.

## Still Water Brief B — cloud simulator proof, 25 September 2026

Under the explicit Brief B and subsequent Windows cloud-build authorization, [GitHub run 36130364216](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36130364216) built `5c211f7e2dbe36f1e36d6156d73b23f105098597` unsigned in Xcode 16.4 and passed all 17 tests on iPhone 11 / iOS 18.6. Eight lifecycle/controller tests, five protocol/artwork tests, two snapshot/palette tests and two UI tests passed with none skipped. The 23-state native matrix and three full-screen interaction captures are retained in a Windows gallery; every state has been inspected. UI evidence covers consumed first contact, subsequent navigation, the full Search touch rectangle, actual keyboard and dismissal by icon and Return.

[The implementation report](ios-still-water.md#passing-cloud-run-and-retained-evidence) records original failures, fixes, exact artifact/hash, contrast methodology and known native-control/OS-chrome differences. The unchanged full rerun of 141 Python tests, five JavaScript tests, six silent TLS demo stages and generated project/vector checks passed. All 63 task-start firmware/reference files were preserved by hash, including pre-existing local edits; the cloud branch also retains newer mounting work through b976842. No new route, live NDX/playback/volume, signing, real-phone or power validation occurred. Simulator success is not user design acceptance.

## Internal TestFlight preview preparation — 25 September 2026

[Run 36134704504](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36134704504), commit `768ebece4120dae58ae8ad783f5b4bce60f18608`, passed all 19 native tests in Xcode 26.3 on iPhone 11 / iOS 18.6, then built and checked the unsigned Release archive against the iOS 26.2 SDK. Preview mode, icon, privacy declarations, version and source/binary identity were verified. The changed Pairing, queue and after-search captures were inspected; all other captures match prior inspected native pixels. [Exact artifacts, hashes and remaining gates](ios-testflight.md#validation-checkpoint) distinguish unsigned archive proof from signing/distribution.

146 Python tests, five JavaScript tests and six silent TLS stages passed; project/vector generation checks passed. All 63 task-start firmware/reference hashes remain unchanged. No signing secret was requested in chat or committed; no Apple certificate, profile, app record, upload or tester invitation was created. Protected signing inputs and team/app identifiers remain required. There was no live NDX, volume/playback, physical speech or firmware operation.

## App registration and build identity - 25 September 2026

Verified the signed-in Apple team and successful explicit App ID registration, then created the NDX2 Controller iOS App Store Connect record after the user resolved the agreement blocker. Apple rejected the initial Still Water account-record name as already used. The source and unsigned archive check now use `com.ndx2.controller`, with distinct test bundle identifiers and a matching battery-task identifier. Nine offline iOS project/distribution tests passed. [Run 36152860230](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36152860230) passed all 19 native tests, none skipped, and the unsigned iOS-device archive at `ba2d18f95778d1856ab052b4aa3d394c68ff4825`. Xcode 26.3, iOS 26.2 SDK and iPhone 11 / iOS 18.6 simulator match the previous toolchain. Archive metadata confirms `com.ndx2.controller`, preview mode, version `0.1.0` / build `8.1.0`, signed false and uploaded false. Original JSON is retained at `local/ios/registered-identity-validation/`; the artifact ZIP is retained byte-for-byte. This configuration change does not establish new physical or user design acceptance. No signing material, upload, tester invitation or banking change was made. Private account/record identifiers remain under ignored local/.

## D034 native amendment validation — 25 September 2026

Source `10313a8e417b29274112af09548c5d7546707182`, tag `ios-preview-2026-09-25-6`, [run 36191105906](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36191105906): all **26 native tests passed**, none failed or skipped; the unsigned device archive also passed. This includes progressive fixture transcript/reset and artist tab/history checks, every native snapshot's geometry/fonts/contrast, full iPhone safe-area and collection controls, keyboard submission and the normal wake-to-Find voice journey. Nine offline project/distribution checks and the generated-project check passed separately.

The first run at `056392b` passed 25/26 tests, including all compilation/layout/model checks. Its voice UI test incorrectly used frozen screenshot mode, preventing timer-driven transcript progress. The corrected test launches the normal silent fixture and navigates through wake and Find; the release gate was not weakened. The final source also preserves track-detail hearts and artist album pagination.

Native evidence artifact `10888885107`, SHA-256 `e18edfbd349061c007546c42db3a4f9cdd7857e19dea4a41b542a4ebf08c1768`, is retained privately under `local/ios/`. Signing/upload and Apple processing are recorded separately. The preview remains silent; no live playback, volume, NDX, speech, firmware or bridge-route validation occurred. Physical/user acceptance remains open. Presence was explicitly excluded from this sprint and queue.


## D035 B1 native validation — 26 September 2026

Source `85628f204f953453f38f0a8a159ae0f215f4ee27`, [run 36229392996](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36229392996), passed all 28 native tests and the unsigned device archive. The 46-capture gallery retains original native pixels: every changed capture was visually reviewed, while unchanged states match the earlier reviewed matrix byte-for-byte. Full-phone tests cover safe-area control spacing, settings background hold, typed keyboard submission, explicit voice stop/submit, simulated silence stop and history. Bounded biography decoding and artwork re-registration are tested. [The B1 report](ios-b1.md) records exact toolchain, artifact hash, source reconciliation and limits.

Fresh local validation passed 150 Python tests, five JavaScript tests, six silent authenticated TLS demo stages and project/fixture generation checks. Biography sanitation, exact artist identity/relationship selection, allowlisted portrait registration, 320 chunks, expiry and re-registration use fixtures; this does not prove live catalogue access. Native silence detection is implemented but actual microphone/noise calibration has not been trialled. TestFlight remains a compile-time silent fixture. No live NDX, playback, volume, speech, firmware or new route was exercised; Presence remains excluded. Signed upload and Apple group availability are tracked separately.


D035 distribution: [signed run 36230634817](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36230634817), tag `ios-preview-2026-09-26-b1`, repeated all 28 native tests and unsigned archive checks, then signed and uploaded version **0.1.0 (6.1.0)**. Apple processing completed; the existing internal group was assigned and Apple visibly reports **Testing**. No new tester was added. Release artifact `10902269009` was downloaded and verified against SHA-256 `56a5f119a42daddbeb8de4e5245bfab431c51ed5bf65d9cbc2637fdb8aa6062a`; original validation and upload logs are retained privately. This demonstrates availability, not installation or B1 user acceptance.

## Visual correction follow-up — 26 September 2026

The user rejected the prior visual result. Functional success at `85628f2` remains valid for that source, but does not establish design acceptance. Corrections are implemented on the isolated B1 branch and remain unverified natively. Fresh local checks passed 150 Python tests, five navigation tests, six silent authenticated TLS demo stages, project generation and fixture generation. Subsequent changes are Swift layout/test adjustments only.

[Run 36232443600](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36232443600), source `a73fe4e`, was cancelled by the replacement push during native tests. Its tiny export artifact is not validation evidence. [Run 36232563391](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36232563391), source `3a0312a`, failed before any runner or steps started. Check annotation: “The job was not started because recent account payments have failed or your spending limit needs to be increased. Please check the 'Billing & plans' section in your settings”. This is an external build blocker, not a compilation result. No billing settings were changed.

Native compilation, geometry tests, fresh screenshot comparison and an updated internal release remain pending. TestFlight 0.1.0 (6.1.0) remains unchanged. See [visual audit](ios-visual-audit.md).


## D035 visual correction retry — 26 September 2026

GitHub billing ceased blocking the user-requested retry. Native run 36233599779 compiled but found caption/artist target geometry failures; direct review exposed incorrect wrapped title height. These were corrected without weakening the gates. At `5e78b5f722bd16a80c44aa831c072b407c8f8f7d`, [run 36234432936](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36234432936) passed 28/28 native tests and unsigned device archive. Artifact10904305394 was verified against SHA-256 `4fbc064fb1934bd241f99836289c00147fd3cb0e2e37b39f132dcd710956aba7`. All 43 first-run captures were inspected, then the ten changed/new final captures; the other 36 final captures are pixel-identical. Gallery: `local/ios/review-b1-visual/review.html`.

[Signed release run 36235235938](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36235235938), tag `ios-preview-2026-09-26-b1-visual`, repeated 28 passing tests and archive validation, signed and uploaded 0.1.0 (7.1.0). Apple processing was observed; group availability is recorded separately. No live NDX, volume, playback, speech, firmware or route mutation occurred.

User feedback during upload identified a missed shared-header inconsistency. The latest source still places Silent Demo at y24 on NOW versus y6 elsewhere; this refactor remains open. Safe-area fitting and canvas centering were compared with the earlier B1 source and are unchanged. The visual review therefore does not constitute user acceptance; [audit](ios-visual-audit.md) records the affected screens and retained limitations.

Release completion: Apple processed build **0.1.0 (7.1.0)**; assignment to the existing **Naim NDX2 Controller TestFlight** group is verified with status **Testing**. Release artifact `10904386131` SHA-256 verified: `9c2f040628353880234e2d80d710d806bacbd51d7998fc4d0966cb340b4d910b`. Shared-boundary correction remains open.


## Brief B.1 testing amendment — 26 September 2026

Offline validation: 150 Python tests, five navigation tests, six silent TLS fixture stages and the generated iOS project check passed. No bridge/firmware/route change or live NDX command was made.

Native run 36246296700 at 6aac1917e6f065cee9726df00b319b8747469d95 passed 29 tests with zero failures and the unsigned iOS-device archive. Artifact 10907508574 is 69,608,552 bytes; SHA-256 7ae85874453c6dab336c9021ea224918db3c9b885a5c5e159741691e75c6ec9c verified. Gallery local/ios/review-b1-amendment-first/review.html contains 50 native captures. Forty-four were inspected directly; six (longtitle, noart, still-artwork, still-fallback, stopped, wake) are pixel-identical to the previously reviewed build. Shared marker, transport alignment, Library layouts, keyboard and phone safe areas were verified. Visual finishing aligns the artist selection underline with its label and fades the portrait boundary. Final evidence is tracked in ios-b1-amendment.md.


Final native source `0f9ecc6e1a2b9a9e4c49b614ff43edf2150fba41` passed all **30 native tests** and the unsigned device archive in [run 36247170788](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36247170788). Artifact `10908186354` (70,022,280 bytes) was SHA-256 verified: `2d83eb9cae1f086a41d375e77f93700fc888a7bc278b6ab453ce98dcba7d142f`. The final gallery is `local/ios/review-b1-amendment/review.html`, with 50 captures: eleven changed captures were inspected directly and 39 are pixel-identical to the first reviewed amendment. Artist underline, portrait fade, seeded playlists, queue and full-phone alignment were checked. This remains simulator visual evidence, not mounted-phone acceptance.

[Release run 36248128881](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36248128881) repeated all 30 native tests and archive checks, then signed and uploaded **0.1.0 (8.1.0)**. Apple processing completed; assignment to the existing **Naim NDX2 Controller TestFlight** group is verified with status **Testing**. Tag `ios-preview-2026-09-26-b1-amendment` remains at reviewed source `0f9ecc6e1a2b9a9e4c49b614ff43edf2150fba41`. Phone installation and acceptance of this amendment remain unverified.


## D036 live-beta preparation — 26 September 2026

Eleven offline project/distribution tests pass, including wrong-mode/wrong-bundle archive rejection. Native source `1fec99157969db2f94c116ccbb994365a54a31ac`, run 36251163829, passed 31 native tests and live-mode archive checks. Artifact 10908933076 SHA-256 verified: `1e42aef3af7fca96e0781dc30f58a86dc121805f40072515906cb32ae99a26bc`. Four changed captures were inspected; 46 match the reviewed 8.1.0 pixels. Gallery `local/ios/review-live-beta/review.html`. Release run 36252070759 repeated 31 passing tests and signed/uploaded 0.1.0 (9.1.0), with live build mode verified in the archive command. Apple processing and phone/bridge validation remain separate. No NDX address or live bridge was supplied, and no device command was attempted. [Trial plan](ios-live-beta.md).

Release completion: Apple processed **0.1.0 (9.1.0)** and the existing Naim NDX2 Controller TestFlight group assignment is verified with status **Testing**. Bridge host/address input, provisioning, physical pairing and actual NDX trials remain pending.


**Live pairing diagnostic follow-up:** Windows authenticated live reads succeeded; physical iPhone pairing remains blocked. Stage-specific, secret-free enrollment diagnostics are prepared on the live-beta branch; native validation/distribution pending. Browser reachability is confirmed and does not prove app enrollment. No live mutations. See [trial report](ios-live-beta.md).


**Pairing diagnostic beta uploaded — 26 September 2026:** source `f0dba3e` (including diagnostics commit `d43a7d1`), tag `ios-preview-live-2026-09-26-pairing-v3`, passed all **32 native tests**, the unsigned device archive, signing and upload in [run 36264297307](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36264297307). The uploaded live build is **0.1.0 (11.1.0)**. The separate branch validation run 36264296786 also passed; artifact 10913830393 SHA-256 `bb416fe9cd69ec5ce3b0901e4df4de941505ae8bb6e5ffe0efcb40b0a799b749` was verified and the revised pairing capture inspected. Eleven local project/distribution checks passed, followed by four passing project checks after the local-network declaration. The earlier diagnostic-only release was cancelled before upload.

Apple processing and existing-group assignment await restored browser sign-in; the existing API key returned HTTP 403 for build reads. Do not claim the diagnostic beta is available in TestFlight yet. Physical pairing remains unresolved: the next attempt should expose a safe stage-specific error if the local-network declaration does not resolve it. No playback, volume or collection mutations.


**Diagnostic beta available — 26 September 2026:** Apple processed **0.1.0 (11.1.0)**, build `6fbc4f31-7ba4-48e1-a522-40668aa021e2`. After the user restored sign-in, it was assigned to the existing **Naim NDX2 Controller TestFlight** internal group and the page verified **Testing**. No tester or permission expansion. This supersedes the pending-processing/group-assignment note above. Phone update and pairing outcome remain pending; request the exact new Setup status if enrollment fails.


**TLS pairing investigation — 27 September 2026:** physical pairing still fails before the pairing request reaches the bridge. The corrected private CA/leaf passes strict desktop validation, but that is not physical iOS acceptance. Add bounded, secret-free URL/Security numeric diagnostics and native URLSession tests against ephemeral loopback-only TLS peers (valid imported CA, unrelated anchor, wrong hostname). The fixture never contacts an NDX or changes an enrollment. Eleven local project/distribution checks pass; native compilation and the new TLS tests are pending. Trust policy, exclusive anchors, hostname/date validation and authenticated routes remain enforced. No live mutations.


**Native TLS reproduction — 27 September 2026:** the new iOS 26 native URLSession test at `f5eebcb` reproduced the failure with a valid synthetic CA/leaf: URL -1202, `trust callback not reached`. Both negative cases likewise failed before the custom verifier. This is direct evidence of a missing authentication callback in the async request path, not proof of the physical phone's complete cause. `5391726` passes the pinned verifier explicitly to `bytes(for:delegate:)` and routes task/session challenges through the same exclusive-anchor, hostname-validating evaluator. Numeric diagnostics remain secret-free. Tag `ios-preview-live-2026-09-27-tls-task` starts the internal release workflow; iOS 18 full regression and iOS 26 trust tests must both pass before upload. No acceptance or phone fix claimed yet. The duplicate branch run was cancelled to avoid redundant validation.


**TLS fix validated and uploaded — 27 September 2026:** source `5391726`, tag `ios-preview-live-2026-09-27-tls-task`, passed all **36 native regression tests** on iOS 18.6, the unsigned device archive, and **four native TLS tests on iOS 26.2** in [run 36309465696](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36309465696). The new tests reproduce the pre-fix missing trust callback and now prove acceptance of a valid synthetic imported CA plus rejection of an unrelated anchor and a wrong hostname. Task and session challenges share the unchanged exclusive-anchor/SSL policy; no arbitrary trust or transport exception was added. Eleven local iOS project/distribution checks and a loopback-fixture smoke test also pass. Signed upload of **0.1.0 (12.1.0)** succeeded in job 108593465390. Apple processing and existing-group assignment await restored browser sign-in; do not yet claim phone availability or physical pairing success. The user reports iOS 26.7; exact-version physical acceptance remains required. Windows bridge stays read-only; no NDX mutations.


**TLS-fix beta available — 27 September 2026:** Apple processed **0.1.0 (12.1.0)**, build `c677d11b-745c-4f41-8288-0fab577d0e1c`. After restored sign-in, it was assigned to the existing **Naim NDX2 Controller TestFlight** group and verified **Testing**. This supersedes the pending-processing/assignment note. No tester or permission expansion. Phone installation and physical pairing acceptance remain pending; reuse the corrected v2 trust file after clearing the failed local enrollment only when the bridge confirms no phone enrollment. No NDX mutations.


**Physical iPhone TLS verified — 27 September 2026:** after the 12.1.0 TLS fix, the bridge logged an accepted TLS connection from the trial phone and receipt of its pairing request. The one-use code was rejected; the log does not distinguish invalid input, expiry, cancellation or exhausted attempts. No phone enrollment was created. This proves physical TLS/request reachability, not completed pairing or live control. No NDX mutations.


**Private trial pairing window — 27 September 2026:** user requested a longer window because response delays may consume the code lifetime. The ignored Windows trial launcher now issues ten-minute codes. Six offline tests pass, including acceptance at599seconds, rejection at600seconds, one-use behavior, five-attempt lockout, reissue/cancel and leading zeros. Production defaults and authenticated routes are unchanged. Restarted read-only bridge passes authenticated snapshot/queue self-check; ephemeral self-check enrollment revoked. No live mutations.


**Physical phone pairing confirmed — 27 September 2026:** with TestFlight12.1.0 and the user-authorized ten-minute private trial code, the phone reported “Paired. Verifying an authoritative snapshot.” The bridge independently logged PAIR accepted, exactly one enrolled phone and subsequent accepted TLS connections. Preserve this enrollment; do not forget/re-pair. The pairing view's success text is static and does not itself prove snapshot display. Next gate is phone NOW/queue readback matching the NDX. Read-only trial restrictions remain; no playback, volume or collection mutations.


**Live display accepted; pause/resume stage prepared — 27 September 2026:** user confirms actual NDX track/artwork and requested read-only display check. Existing phone enrollment is preserved. Private launcher now offers an explicit pause/resume-only trial flag; default remains read-only and all other mutations stay blocked. Eight offline code-window/gate tests pass. Restarted authenticated initial snapshot reports playing and queue read succeeds, captured privately. No transport command has yet been sent; next is one user-initiated phone Pause followed by authoritative verification.


**Live artwork/control defects — 27 September 2026:** the user's follow-up corrects the earlier broad display-acceptance statement: pairing and metadata display succeeded, but artwork was absent and transport/volume controls flashed and did not work. The stopped Windows bridge was restored read-only with the existing phone enrollment. Three fixes are implemented: canonical oversized native TIDAL covers use the same image identity's 320px CDN rendition without increasing source/decode/response/cache bounds; optional library-state failure preserves (but never renews) the existing snapshot freshness timestamp; native controls can preempt background reads while synchronous command reservation, freshness, cancellation/generation checks and unknown-outcome/no-replay protection remain. No layout, firmware, authentication or route changes. A read-only CDN probe verified the bounded JPEG and 320 normalization. All 154 Python tests, five navigation tests and six silent fixture stages pass; the first run hit the previously observed Windows loopback reset, which passed unchanged on rerun. Two new native delayed-read tests await cloud execution and phone acceptance. Previous/next, volume and collection writes remain excluded from the private staged trial. No assistant-issued NDX mutations.


**Live controls regression gate passed — 27 September 2026:** source `3a04711`, tag `ios-preview-live-2026-09-27-controls`, passed all **38 native tests** on iOS 18.6 (34 unit/snapshot and four UI), all **four TLS tests on iOS 26.2**, and the unsigned device archive in [run 36337966670](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36337966670). Both new delayed-read/control regression cases passed. Signed upload job108674221425 succeeded; Apple shows **0.1.0 (13.1.0)** processing. Existing group assignment and physical artwork/control acceptance remain pending. The tested bridge fixes are running read-only, preserving phone enrollment; no NDX mutations.


**Controls-fix beta available — 27 September 2026:** Apple processed **0.1.0 (13.1.0)**, build `0da6431b-3d07-4c90-8dc4-b96069f323ff`, and the build is assigned to the existing **Naim NDX2 Controller TestFlight** internal group (one tester). No tester/access expansion. Install this update over the paired app; do not forget enrollment or re-import trust. The bridge remains read-only during this acceptance check. Artwork visibility and steady controls on the physical phone remain to be confirmed; staged pause/resume testing follows, with previous/next and amplifier still excluded.


**Bridge process lifetime correction — 27 September 2026:** after the phone reported Reconnecting, inspection found no bridge process/listener; the temporary exec session had ended. The ignored Windows launcher now supports a noninteractive background mode and was started hidden, independently of stdin. A separate subsequent command verified the listener remained alive and the authenticated native snapshot/queue startup checks passed. Eight private pairing/gate tests pass. Existing trust and phone enrollment are preserved; read-only restrictions remain. This establishes host recovery, not yet phone reconnection or reboot persistence. No NDX mutations.


**Artwork and transport follow-up — 27 September 2026:** D037 adopts the user's selected-app-palette artwork correction. Palette rendering across all displayed covers/portraits and bounded completed-preview reuse across navigation are implemented; 11 local project/distribution tests pass. Three new native tests plus sand/slate snapshots await cloud execution. The private trial bridge now enables only pause/resume. The user reports Pause works after explicitly acknowledging the earlier uncertain command; the bridge logged Pause and Resume submissions and a subsequent native read reports playing. Paused state was user-observed, not independently sampled before Resume. The ignored launcher now returns a valid rejected envelope for blocked trial actions, avoiding a generic HTTP error that the client correctly treated as uncertain; nine private tests pass. No assistant-issued playback commands, volume/skip trials, firmware or route changes.

**Palette artwork beta validated and uploaded — 27 September 2026:** source `355c855`, tag `ios-preview-live-2026-09-27-artwork`, passed all **41 native tests** on iOS 18.6 (37 unit/snapshot and four UI), **four TLS tests on iOS 26.2**, and the unsigned device archive in [run 36351447312](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36351447312). Signed export/upload of **0.1.0 (14.1.0)** succeeded in job 108712405195. The new palette-rendering, navigation-reuse/original-expiry and disconnect-clearing tests passed. Reviewed actual native captures of NOW in sage/sand/slate, Library albums/tracks, Artist, Up next and the full-phone NOW layout; artwork follows the selected palette with preserved detail and unchanged layout/safe areas. Eleven local project/distribution checks and nine private trial tests also pass. Apple browser sign-in has expired; processing/group assignment and physical-phone acceptance of this artwork build remain pending. Do not claim TestFlight availability yet. Preserve current pairing and v2 trust. User confirms Pause works after acknowledging the earlier uncertain command; private bridge remains pause/resume-only, with all other live writes blocked. No assistant-issued playback commands.

**Up Next live artwork correction — 27 September 2026:** source `bf87b8c` fixes the user's missing queue covers. Captured native queue entries have queue-only identities and valid artwork; catalogue browse rejects those identities. The bridge now returns and registers covers only for the requested queue page, and iOS consumes these authenticated references directly. Catalogue cards without a cover retain the browse fallback. No route, mutation capability, source allowlist, cache/expiry or response-bound changes. A 50-item offline regression verifies first/second-page covers without browsing queue IDs; a native regression covers direct 320-preview loading. All 155 Python tests, five navigation tests and six silent TLS fixture stages pass. Native cloud validation and physical acceptance remain pending; the fix requires a newer build than 14.1.0. Preserve pairing and v2 trust.

**Live host verification:** authenticated snapshot and queue each returned 12 registered cover references after restart. A separate read-only native queue/artwork probe returned an available 320x320 preview for a real queue-only item. No playback or volume command was issued. Native release validation is running at https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36352638237; phone rendering remains to be verified after update.

**Queue artwork native gate passed — 27 September 2026:** release run36352638237 at `bf87b8c` passed 42 native tests on iOS 18.6 (38 unit/snapshot plus four UI), the four iOS26.2 TLS tests, and the unsigned device archive. The new queue-only artwork test passed. Signed build **0.1.0 (15.1.0)** uploaded successfully in job108715949065. Apple currently shows Processing; group assignment and physical queue rendering remain pending. This build includes the selected-palette and navigation-reuse changes from 14.1.0. Existing pairing and v2 trust are retained.

**Queue artwork beta available — 27 September 2026:** Apple processed **0.1.0 (15.1.0)**, build `b4c18748-7e9f-40a4-8eea-18039850bc1c`, assigned to the existing **Naim NDX2 Controller TestFlight** group (one tester) and verified **Testing**. This supersedes the pending assignment above and includes the palette/reuse fixes from 14.1.0. Install over the paired app, then check Up Next covers on the physical phone; rendering acceptance remains user verification. No re-pairing, added testers or permission expansion. Bridge remains pause/resume-only.

**Live beta rejected as unusable — 28 September 2026:** user reports empty Library, failed Pause, missing Artist/Album navigation and slow/cycling covers. These supersede any implication of integrated acceptance from build15.1.0. Read [the performance assessment](ios-performance-assessment-2026-09-28.md). Authenticated host timing measured 1.16–1.23s and 417,993 response bytes per 320 cover, 16 source fetches even on a repeat pass. The current queue has 12 tracks sharing one cover, fetched separately by the client. Library read is blocked in the trial and its catalogue/library adapter is absent; exact links are absent in actual snapshots. Current Pause failure is unresolved, not proven fixed by earlier success. Added read-only diagnostics and requested Up Next track labels; no new release or broad remediation is claimed. Proposed compressed artwork/scheduling/account remediation needs an integrated acceptance sprint; preserve pairing, existing bounds and no replay.

Assessment validation: source `5b741b5` passes all 156 offline Python tests. Read-only live and isolated authenticated TLS timing runs completed; phone enrollment and the running bridge were unchanged. Native queue-label geometry/rendering-baseline validation is in progress in run36398476466 (https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36398476466). No new TestFlight upload was started. The performance architecture recommendation is a proposal; current phone defects remain open pending integrated remediation and physical acceptance.


**28 September remediation in progress (D038):** user selects a separate TIDAL My Collection connection. Project Client ID/Secret are absent from process/user/machine environment; account setup awaits secure developer-app input, not native favourites substitution. Optional bounded JPEG artwork delivery, native whole-image validation, shared-cover reuse, early source revalidation and bounded rendered-palette reuse are implemented. Legacy firmware responses, TLS/authentication, pairing and routes remain unchanged. 159 Python tests, five navigation tests and six silent fixture stages pass. Native validation and physical performance/control acceptance are pending; no new release or live-host change yet. Existing assessment/Up Next title validation run36398476466 passed both native jobs. No assistant-issued NDX mutations.


**Remediation measurement:** isolated authenticated TLS against the same live cover now takes 98.6 ms cold / 12.6 ms repeat, 15,568 bytes and 1 / 0 source downloads. This is a host measurement, not physical iPhone acceptance. 160 Python tests pass after the compressed-path diagnostic regression; native fixtures now exercise JPEG delivery too. Account-disconnected/read-error Library messages are explicit. Native CI runs without a release tag; TIDAL developer-app input and consent remain pending. No live trial restart or NDX write.


**Native remediation checkpoint:** source `2e4d53f` passed 45 iOS 18.6 simulator tests (41 unit/snapshot plus four UI), four iOS26.2 TLS tests and the unsigned device archive in [run36410715309](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36410715309). Twelve warm palette-render calls measured 0.67 ms versus the earlier 488.2 ms uncached baseline; this is simulator evidence, not iPhone timing. Follow-up `d250acf` adds complete JPEG fixture coverage, source-orientation checking, metadata registration renewal for paged covers and explicit disconnected/error Library states. Its final native validation is running at [run36411702204](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36411702204). All 160 Python tests, five navigation tests and six fixture stages pass. No TestFlight upload, running bridge restart or assistant-issued NDX mutation. TIDAL developer-app credentials and user consent are still required; never paste secrets into chat.


**TIDAL access recovered — 28 September:** the original archived chat “Design NDX2 Tidal controller” confirms the existing NDX2-Controller developer app and prior successful My Collection consent. The developer portal session still works; its existing credentials were recovered without rotation or a new app and stored only in Windows-user-protected private trial state outside Git. A live read-only catalogue search succeeded. This supersedes the earlier request for the user to locate/provide credentials. The separate music-account session requires sign-in; its authorization page is open. No new bridge/listener route, collection write or NDX mutation. Final native follow-up run36411702204 at d250acf passed both simulator and modern-TLS jobs; TestFlight distribution remains pending integrated account/runtime readiness.


**My Collection consent scope correction — 28 September:** developer portal access is restored, but the separate music-account sign-in remains incomplete. Automatic approval review rejected the inherited POC read/write OAuth request for this read-only trial. Added an explicit `TidalLibrary(read_only=True)` mode: request/validate `collection.read` only and reject writes before any provider call. The private operator uses that mode; the functional prototype's existing default is preserved. A fresh read-only login is open in the Login | TIDAL tab. No bridge route or live mutation change.


**My Collection connected — 28 September 2026:** completed the user-approved read-only TIDAL authorization with state/PKCE validation. Tokens are stored only in Windows-user-protected private trial state. A live collection read returned 20 albums on the first page and a next-page cursor. This proves account access, not Library visibility in the installed iPhone build. Integration into the private bridge, bounded metadata scheduling, integrated runtime checks and TestFlight distribution remain pending. No collection or NDX mutation was issued.


**Integrated collection read gate — 28 September 2026:** the private bridge now loads the Windows-protected read-only TIDAL account and allows existing authenticated collection/search reads. Exact relationships use a dedicated single background worker (no pending queue), 32-entry/60-second cache and 10-second failure backoff. Saved-state polling never scans My Collection; fresh unverified membership stays unknown. Refresh-token changes persist with Windows protection. Native Naim totalCount was observed as a string; normalized it before pagination, fixing a reproduced authenticated browse rejection. The isolated authenticated read test returned 12 albums with next_offset 12, a resolved native album, available JPEG artwork, connected account and exact current artist/album links. Measured collection 194 ms, native browse 757 ms, cold cover 598 ms and warm snapshot 100 ms. These are host measurements, not phone acceptance. Existing enrollment/trust and pause/resume-only write gate remain; no assistant-issued NDX or collection writes. New TestFlight preparation follows regression validation.


**Integrated beta release started — 28 September 2026:** `b7b1742` is committed/pushed; all 165 Python tests, five navigation tests and six silent TLS fixture stages pass. Nine private pairing/gate tests pass. The running bridge loaded the corrected count normalization and passed authenticated startup reads with original trust/enrollment preserved. Separate live reads verify both exact current Artist and Album destinations, and two distinct 20-album provider pages. Internal release tag `ios-preview-live-2026-09-28-integrated` started [run36445069246](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36445069246). Validation/upload and Apple availability remain pending; installed build15.1.0 does not yet contain the compressed-artwork/render-cache client changes. Do not re-pair or claim physical performance/control acceptance.


**Integrated release uploaded — 28 September 2026:** run36445069246 attempt2 at b7b1742 passed all 47 simulator tests, four modern TLS tests and the device archive; signing/upload job109015628325 succeeded. Build0.1.0(16.2.0) is Processing in Apple. The first attempt timed out waiting for keyboard disappearance; its captured results screen showed the keyboard dismissed. One unchanged-source rerun passed, without weakening the test or changing app code. Existing-group assignment and physical acceptance remain pending.


**Integrated beta available — 28 September 2026:** Apple processed 0.1.0(16.2.0), build30f4b246-d494-4b61-be3c-99a2b466bb8d. Assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. No added testers or permissions. Update over the paired app; preserve v2 trust/enrollment. Physical checks remain: collection pages, exact Artist/Album links, cover reuse across NOW/Up Next and user-initiated pause/resume. No assistant-issued playback mutation.


**28 September grid-cache and Play follow-up:** user reports grids reloading on Back and no way to start an album/track. Confirmed that loadQueueArtwork discarded all other-page entries, and the private trial still rejected Play. Implemented bounded cross-page retention (24 item entries, original expiry), missing-visible-first loading, short sequential scheduling and cancellation-safe failure backoff. Added navigation-reuse/cache-bound and observed Play-label tests; native validation pending. Detail Play shows Starting, Playing only for a fresh matching player observation, and Check player for unknown outcome. The prepared private trial option would enable only explicit native album/track Play; playlists, skip, amplifier and collection writes remain blocked. Automatic approval review rejected activating this queue-replacing write category under the earlier pause/resume scope. Explicit user approval is pending; the running bridge remains unchanged. Naim re-resolution and durable no-replay remain enforced. No assistant-issued playback command.


**Album/track Play explicitly approved and enabled — 28 September 2026:** user answered yes to enabling queue-replacing native album/track Play. Restarted the verified private bridge with --play-trial plus pause/resume; authenticated startup snapshot and queue checks passed, reporting stopped. Existing trust/enrollment retained. Other write categories remain blocked. No assistant-issued playback command; next is one user Play tap and authoritative readback. Grid-cache/Play-feedback source6c3a812 is validating in run36450830904; those client fixes are not yet in TestFlight.


**10 October bridge restoration:** user authorized certificate renewal after the bridge was found stopped and its server leaf expired. Issued v3 trial CA/server certificates valid until 8 January 2027, retaining prior certificate files and the existing protected enrollment vault. Restarted the private bridge with previously approved native album/track Play and pause/resume only. Strict desktop TLS plus authenticated snapshot/queue checks passed; the native player was observed playing without any assistant-issued playback command. Ten private trial tests pass. Physical iPhone reconnection awaits importing the new public trust certificate and choosing Replace trust / Verify snapshot and replace; do not forget pairing or install a system profile.


**10 October pairing recovery:** user confirmed the v3 fingerprint but trust replacement failed and Use saved pairing reported local recovery required. The traced retry produced no new bridge connection; exact phone-local cause remains unknown. After explicit user approval, revoked the sole old bridge enrollment and restarted with unchanged approved trial limits. Startup authenticated snapshot/queue checks passed. Phone Forget locally and fresh pairing remain pending; no assistant-issued NDX mutation.


**10 October recovery verified:** user reports Paired. Bridge diagnostics independently show the new phone pairing accepted followed by repeated authenticated observed snapshots (38–129 ms snapshot age, HTTP 200). This establishes renewed TLS and live readback after the approved enrollment reset; visual rendering and controls still require phone testing. Preserve this new pairing. No assistant-issued playback or volume command.


**10 October physical acceptance results — beta remains failed:** user passes Now Playing and app restart/reconnection. Pause/resume fails: delayed button state and resuming starts the wrong track. Up Next track tap does nothing; user expects selected queue-track playback. Artist/track navigation works, but detail Play does nothing. Library loads partially, but covers repeatedly reload/resync slowly across navigation and track Play does nothing. User also reports "Tracks show library?"; precise label/content issue awaits clarification. Prior grid-cache/Play-feedback fixes are not yet distributed; do not claim them accepted. Priorities: wrong-track resume and ineffective explicit Play first, selected Up Next playback, artwork retention/performance, then Library Tracks semantics. Existing bridge log shows pause/resume submitted but no logged successful explicit Play; submission is not proof of correct playback, and lack of a successful Play log does not locate the failure. No assistant-issued NDX commands. Preserve new pairing. Next build also includes the previously queued bridge-address retention issue.


**10 October Library-label clarification:** supplied phone photo shows the album detail action beside Play labelled "Library ?"; this is not a Tracks-tab content/title report. Source uses that label for unknown membership or an uncertain library-save action. The screenshot alone does not distinguish those states. Queue a clear unavailable/unknown saved-status presentation, distinct from a pending/uncertain write, and avoid implying an enabled library edit during the read-only collection trial. Preserve unknown state rather than inventing membership.


**October corrective sprint in progress (D039):** corrected pending grid-cache metadata re-registration regression exposed by two failing native tests; retained bounded cross-page artwork reuse. Added fresh-state preflight and expected-track/state guard for pause/resume, selected native queue-item Play with no replay, definite pre-dispatch resolution rejection, detail command feedback, restored saved origin on Pairing entry and trust error diagnostics. Unknown album saved status is plain unavailable text. 168 offline Python tests, five navigation tests and all six silent fixture stages pass. Native validation, running-bridge update and TestFlight distribution remain pending; the reported wrong-track behavior is not yet physically verified fixed. No assistant-issued NDX writes.


**11 October release gate follow-up:** release validation at caa6c8f could not start the modern TLS test within the 60-second setup wait; its artifact confirms both synthetic peers eventually became ready. A prior run timed out generating an ephemeral RSA certificate at 20 seconds. Increased only bounded test setup waits (60 seconds per OpenSSL process, 180 seconds total readiness), added early process-failure diagnostics and atomic fixture metadata publication. Native trust assertions and production TLS policy are unchanged. Final native validation and TestFlight upload remain pending.


**11 October native corrective verification:** source caa6c8f passed all 55 iOS 18.6 tests (50 unit/snapshot and five UI) and the unsigned device archive in run38169883382. The real-screen UI test exercised Pause/Resume, selected Up Next playback, navigation to a track and explicit Play; its final capture shows the chosen track Playing. Reviewed native NOW/full-phone, Up Next with titles, Library albums and detail captures; palette treatment and safe perimeter remain. The overall run did not upload because its separate modern-TLS fixture setup missed the deadline. Replacement source e63a51e in run38170416443 changes only bounded CI startup and documentation; final TLS validation/upload are pending. Private Windows bridge is running corrected code with existing v3 trust and new phone enrollment preserved, explicit native Play/pause/resume trial only. No assistant-issued playback/volume writes. Physical acceptance remains open.


**11 October corrective build uploaded:** release source e63a51e, tag ios-preview-live-2026-10-11-recovery-2, passed all 55 iOS 18.6 native tests, four iOS 26.2 TLS tests and device archive validation in https://github.com/LeweeLewee/NDX2-Controller/actions/runs/38170416443. Signed upload job114564717212 succeeded for 0.1.0(18.1.0). Apple shows Processing (build f7e837e1-170e-4b66-861c-0532a5a2b162); existing-group assignment and physical acceptance remain pending. App source is identical to the visually reviewed caa6c8f captures.


**11 October corrective beta available:** Apple processed 0.1.0(18.1.0), build f7e837e1-170e-4b66-861c-0532a5a2b162. Assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. No added testers or permissions. Install over the current paired app; do not import trust or pair again. Physical acceptance order: pause then resume the same track; tap a different Up Next track and verify actual sound/title; choose an album/track and Play; return from detail to Library/Artists and check warm cover reuse; restart and check saved bridge origin. Record actual delay and any error, and do not repeatedly tap an uncertain action. Native/offline success is not physical acceptance.


**24 October defect sprint:** user accepts Up Next selection and Album Play on build18.1.0; rejects Pause and Library cover reuse. Next/Previous remain blocked by the private trial. Also requests readable Playing state and album names beneath Artist covers. Host log contains submitted Play requests but no transport request; a read-only native status reports playing. This does not prove why the phone suppressed Pause. Fixed a reproducible client path that marked a reserved, undispatched preflight as uncertain during navigation, and made actual uncertain-command recovery reachable from NOW without replay. Live trial skip/volume controls are explicitly disabled. Album track rows no longer fetch invisible covers and evict the bounded Library cache. Valid completed artwork survives brief player freshness/read failures only to its original artwork deadline; security/boot/session invalidation still clears it. Playing uses a legible ink outline state; artist cover labels use sans15 at70%, with tabs/covers shifted up32 units. Offline/native validation and phone acceptance pending. No assistant-issued playback/volume commands.


**24 October native verification follow-up:** the first complete run passed 59 of 60 native tests, including all five real-screen UI tests, and all four modern TLS tests. Its only failure was a regression-test observer attached to a different mock transport; the renewed image and deadline assertions passed. Corrected that test without weakening assertions. Native screenshot review also exposed automatic iOS dimming of the disabled Playing label; replaced that helper button style with explicit contrast handling, preserving disabled interaction. Reviewed Artist captions, long-name/no-biography layouts and full-phone safe margins. Final source 2b3e2d2, tag `ios-preview-live-2026-10-24-defects-4`, is validating in https://github.com/LeweeLewee/NDX2-Controller/actions/runs/40116857111. No new beta distributed yet; physical acceptance remains pending.


**24 October final native visual gate:** source 2b3e2d2 passed all 60 iPhone 11 / iOS 18.6 tests, including five UI tests, with zero skips/failures, and its device archive gate. Reviewed the final native Playing capture: text now retains full ink contrast while disabled. Final review gallery is ignored `local/ios/review-2026-10-24-final/`. The separate iOS 26.2 trust test timed out on its synthetic loopback peer; the same-source branch trust job passed. Retrying only failed jobs on unchanged source as run40116857111 attempt2; security checks are not weakened. Signing/upload and phone acceptance remain pending.


**24 October beta uploaded:** run40116857111 attempt2 passed the retained 60 native tests, all four modern TLS checks and signed archive/upload. Source 2b3e2d2, tag `ios-preview-live-2026-10-24-defects-4`, uploaded as 0.1.0(22.2.0). Apple shows Processing; existing internal group assignment and physical acceptance are still pending. No assistant-issued NDX playback or volume mutations.


**24 October defect beta available:** Apple build `54997ffd-a1e8-4738-83bd-01095a2835bd`, version0.1.0(22.2.0), is assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. Release source2b3e2d2, tag `ios-preview-live-2026-10-24-defects-4`; run40116857111 attempt2 passed all native/TLS gates and signed upload. No new testers or expanded permissions. Install over the currently paired app; do not re-import trust or pair again. Retest Pause then resume the same track, warm Library return, readable Playing state and Artist album captions; regress Up Next selection and Album Play. Skip/amplifier remain intentionally disabled by the current private trial. Physical Pause/cache acceptance is still open.


**24 October build22.2.0 phone retest:** user confirms Play after explicit uncertain-command acknowledgement and Pause/resume now work. Library/artwork FAIL: leaving and returning produces unavailable artwork for about30 seconds; Library loses albums and remains loading, eventually loads, then loses artwork again. Do not claim cache acceptance. Source inspection finds busy artwork reads wrongly entered the30-second missing-cover backoff and read invalidation could bypass the page-task defer, leaving loading true. Follow-up clears loading with an explicit retry error, skips busy/active page loads before artwork scheduling, uses a bounded2-second transient retry, and avoids loading the NOW cover while browsing Library. Genuine absent metadata retains30-second backoff; all original artwork deadlines and security invalidation remain. Three regression tests added; native validation pending. Simultaneous expiry versus connection recovery is not yet proven as the cause of the repeated cover loss. No assistant-issued NDX writes.


**25 October physical retest correction:** user confirms Pause passes but Resume on NOW fails. This supersedes the earlier broad pause/resume pass; album/track Play is not newly reported failed. Album artwork reloads on opening; Tracks, Artists and Playlists initially display artwork, then lose it and reload. Library/artwork acceptance remains failed across all sections. Follow-up source4cad42b has not been released: run40120947338 passed modern TLS and five UI tests but failed `testFailedLibraryReadEndsLoadingAndCanRetry` at line286 (combined loading/error/items assertions); diagnose before distribution. No automatic uncertainty acknowledgement, replay, re-pairing or assistant-issued playback commands.


**25 October follow-up diagnosis:** user clarifies NOW Resume stays as Play. The existing private bridge log contains repeated submitted resume requests, but lacks per-attempt timestamps and does not prove audible resumption or correlate a particular phone tap. Do not substitute selected-track Play or retry automatically. The failed Library recovery test used an unseeded, intentionally empty collection; seed saved albums and separate the three recovery assertions without weakening them. Native validation of this test correction remains pending. Grid artwork renewal currently begins only five seconds before the original 60-second expiry on a serial read lane; this is a performance risk, not yet a proven explanation of every reported disappearance. No production behavior or trust policy changed in this follow-up.


**25 October resume and artwork correction:** a user-initiated Pause was observed as native state3, canResume1 and restrictResume0. Following the user's Resume tap, native state, title and position remained unchanged despite submission. Map the controller Resume intent to `/nowplaying?cmd=play`, never catalogue Play, queue selection or a toggle; preserve expected-track/state preflight and no retry. Published first-hand protocol observations also identify this native command (https://community.naimaudio.com/t/turning-mu-so-on-and-off-with-apple-shortcuts/34262). Physical verification of the corrected mapping is pending. Artwork now begins authenticated source revalidation20 seconds before expiry, reuses valid grid previews immediately in detail, and retains one bounded Library page per section for60 seconds. Original image expiry and security/session clearing remain; no stale images or larger image caches. Tests cover current-player Resume routing/no retry, early renewal retaining old valid pixels while awaiting the response, warm page reuse/expiry/security clearing and immediate grid-to-detail reuse. 170 Python tests and five navigation tests pass; native validation and release pending. No assistant-issued audible commands.


**25 October physical Resume PASS:** after restarting the private bridge with sourcef981a00, the user tapped Resume once and confirmed the same track resumed. Read-only NDX verification changed from state3/position107847 to state2/position137183 with the same title and album. The assistant issued no playback command. Existing phone enrollment/trust is retained. All six silent fixture-demo stages also pass. Native release run40206262462 is validating sourcef981a009282102eda5f77c474a9e50f4769535e5, tag ios-preview-live-2026-10-25-resume-cache; artwork phone acceptance remains pending the new build.


**25 October artwork host timing:** isolated read-only live service test: collection186.6ms; six native album metadata reads531.5–610.4ms; cold normalized JPEGs79.8–496.1ms; immediate cached JPEG reads0.3–0.5ms with unchanged image identities. No playback calls or new listener. These are host service timings, not phone rendering or a measurement of the running process cache. They support retaining the architecture while correcting page/image reuse and renewal scheduling; physical artwork acceptance remains open.


**25 October release validation/upload:** sourcef981a00 passed all65 native tests (60 unit/snapshot plus5 UI), zero failures/skips, four modern TLS tests and unsigned device archive. Reviewed actual Library albums and Playing album captures; palette/layout retained. Release run40206262462 signed upload job121210453086 succeeded. Existing-group assignment awaits renewed Apple browser sign-in; not yet claim available. Phone Resume already passed against the updated Windows bridge; artwork phone acceptance remains pending.


**25 October distribution handover:** exact uploaded build is0.1.0(23.1.0). Apple browser session expired and sign-in is stuck loading; existing protected API credential also returns403 for build reads. User sign-in is requested. Group assignment/Testing status remains unverified, so do not claim availability. Resume physically passes on the updated running bridge. Artwork code passed all65 native tests but needs phone acceptance after23.1.0 is assigned. Existing tester/group/pairing unchanged.


**25 October beta23.1.0 available:** after renewed Apple sign-in, build1e3171bf-6c3a-4ae8-a4bd-e34ceea630ec was assigned to the existing Naim NDX2 Controller TestFlight internal group and visibly verified Testing. Sourcef981a00; release run40206262462 passed65 native tests, four modern TLS checks and signed upload. No new testers, permissions or pairing changes. Update over the paired app. Retest Library Albums/Tracks/Artists/Playlists round trips and leave covers visible for at least90 seconds to exercise renewal; verify detail cover reuse and regress same-track Pause/Resume. Resume already passed physically against the corrected bridge; artwork phone acceptance remains open.


**25 October beta23.1.0 retest:** user confirms Pause/Resume PASS and artwork stable when remaining on Albums, but artwork reloads across Album/Track/Artist navigation. Confirmed design limitations: grid cache counted24 item aliases rather than unique images, palette cache held only12 renders, and only visible covers renewed. Follow-up bounds client storage at64 unique320 RGB565 images (12.5MiB pixel data),128 aliases and64 palette renders (25MiB pixel data), plus the existing four-preview recent cache. Renew exact shared aliases together, preserve render identity when authenticated pixels are unchanged, retain resolved cover references in cached pages, and maintain already-viewed catalogue covers while foreground artwork is satisfied. Original expiry, authentication, security clearing, serialized reads and command priority remain; bridge cache/routes/firmware/playback unchanged. Tests cover36 distinct covers across three sections, independent unique-image/alias limits, stable identity on renewal and off-screen renewal without fetching unseen pages. Native validation pending. User-requested unseen-cover prefetch is queued after navigation reuse passes physical acceptance; no prefetch implementation claimed.


**25 October navigation-cache beta25.1.0 available:** source72491c4b5d145f7df5e141fea8aba45879c2f48c, tag `ios-preview-live-2026-10-25-navigation-cache-2`, passed all68 iPhone11/iOS18.6 tests (63 unit/snapshot plus5 UI), zero failures/skips, all four iOS26.2 TLS tests and device archive validation in https://github.com/LeweeLewee/NDX2-Controller/actions/runs/40222947976. Signed upload job121261055837 succeeded. Apple build21ca3f7f-60cb-4dd0-a1be-11b224595699 is assigned to the existing Naim NDX2 Controller TestFlight group and visibly verified Testing. Reviewed final native Library albums and Playing detail captures; palette and layout remain intact. The superseded first run had a test-only ambiguous Preview type annotation; qualified it without weakening assertions. Native gallery and distribution proof remain ignored local artifacts. User confirms physical Pause/Resume PASS. Navigation artwork acceptance remains open: update over the paired app, load Albums/Tracks/Artists/Playlists, revisit each, then revisit after90 seconds while connected. Check immediate detail cover reuse and no repeated unavailable/refresh cycle. Unseen-cover prefetch remains queued after this acceptance. No playback, bridge route, firmware, trust or pairing changes in this release.


**25 October beta25.1.0 user feedback:** artwork is now improved. User identifies unused space to the right of Library Albums/Artists/Playlists and requests larger covers and text in a future build. Native captures and source confirm a704-unit six-column grid within a710-unit container on a1048-unit canvas; approximately242 units remain between the container edge andx1000 content boundary. Larger card layout is queued, not implemented. Pause/Resume remains the earlier explicit physical PASS.


**25 October beta25.1.0 further retest — connection failure:** user reports Albums displays "Library unavailable while disconnected". Source confirms this message means client online=false, distinct from disconnected TIDAL account. Existing Windows bridge listener is running; a certificate-verified local TLS probe returned the expected unsupported-GET response in0.02 seconds, without authentication/pairing or player mutations. This establishes host listener responsiveness only, not phone connectivity or authenticated snapshot freshness. Requested NOW connection status to distinguish Library-only recovery from general connection loss. Do not mark artwork acceptance complete or discard saved pairing.


**25 October Library recovery follow-up:** user confirms NOW works normally after Albums showed disconnected. Source inspection finds that failed Library reads end loading with pageError, while a later successful snapshot restores online state but does not reload the failed page; back navigation also restores context without loading. This is a confirmed recovery gap, not proof of the original failure cause. Requested one manual Albums-tab retry. Queue a bounded read-only recovery after a fresh authenticated snapshot, with foreground command priority, no retry storm, preservation of valid page/artwork state, and regression coverage for repeated failure, navigation cancellation and successful recovery. No pairing reset or bridge restart warranted by current evidence.


**25 October Library manual recovery verified:** user reports Albums return after reopening Library and tapping Albums once. NOW was working normally. Physical evidence confirms manual page retry restores content; automatic failed-page recovery remains a defect for the next appropriate build. This does not establish the original read failure cause. Preserve pairing and valid cached covers; implement bounded read-only page recovery after a fresh authenticated connection, with tests and command priority. No new build or playback mutation in this feedback turn.


**25 October beta25.1.0 physical test completion:** user reports all tests pass following the manual Library retry. Record the requested round-trip artwork navigation,90-second renewal/revisit, detail/back, selected album and Up Next playback, and app reopen/reconnection checks as user-reported PASS; Pause/Resume was already explicitly passed. This completes the current physical test round. Retain the separately observed intermittent Library failure and missing automatic page recovery as an open defect: one Albums-tab retry restored content. Do not erase that observation or claim a defect-free release. Future-build backlog remains larger Library Albums/Artists/Playlists covers and names within existing iPhone11 safe boundaries, UX-prioritized artwork memory/cache policy, and bounded background prefetch. No new app build, bridge restart or player mutation in this acceptance-recording turn.


**25 October next UX/control beta implementation:** user authorizes proceeding and adding volume/Next/Previous to the next phone test. Library cards now144 units with18-unit labels across the existing952-unit safe content width, retaining six columns and notch boundary. Failed Library pages have at most two automatic read-only retries after fresh connection recovery; manual tab retry resets the budget. Artwork memory ceilings expand to256 unique RGB565 previews (50MiB) and256 palette renders (100MiB), with1024 metadata aliases; memory warnings release offscreen caches and pause prefetch60 seconds. Idle NOW may prefetch one first Library page every15 seconds and at most12 initial covers per section, below foreground artwork/player/command priority; original expiry and auth remain. No persistent disk cache implemented in this cycle: cross-launch display reuse still requires authenticated freshness; this remains separate work. Existing native Next/Previous and verified wired System Automation nudges are enabled for user testing via an explicit private extended-control flag; no assistant-issued audible commands. Tests/native validation and distribution pending.


**26 October native prefetch validation correction:** source76f12a9 passed recovery tests, layout snapshots, five UI tests and four modern TLS checks, but the new idle-prefetch test failed because fixture snapshots explicitly report account=fixture while the new guard accepted only connected. Allow the explicit fixture account for silent-demo prefetch, retaining disconnected-account rejection, and add that negative assertion. No weakened test assertions or live permissions. Initial release upload was skipped; replacement validation pending. Private bridge extended-control gate has passed12 local tests and restarted with existing pairing/trust; authenticated startup snapshot and queue observed, NDX stopped, System Automation enabled. All170 Python tests, five navigation tests and six silent fixture stages passed. No assistant-issued playback/volume mutations.


**26 October final native layout/recovery verification:** source9ceae2a6607df1af6481aefe1efee161074f8a6a passed all71 iPhone11/iOS18.6 tests (66 unit/snapshot, five UI), zero failures, plus device archive validation in run40296447908. Reviewed final native Albums, Artists and Playlists captures:144-unit artwork and18-unit names occupy safe content width; existing left anchor, circular portraits, playlist stack and scrolling fade retained. Gallery is ignored local/ios/review-2026-10-26-ux-controls/. Separate iOS26.2 synthetic TLS test timed out at loopback pairing; rerunning only failed jobs on unchanged source as attempt2, without weakening trust assertions. Upload/group assignment remain pending; Apple browser sign-in requested. Existing beta25.1.0 remains the latest distributed build.


**26 October UX/control beta uploaded, distribution awaiting sign-in:** release source9ceae2a6607df1af6481aefe1efee161074f8a6a, tag `ios-preview-live-2026-10-26-ux-controls`, run40296447908 attempt2 passed71 native tests, four modern TLS checks and signed archive/upload (job121496609133). Exact version0.1.0(27.2.0). Apple browser session is expired; sign-in has been requested. Existing-group assignment and Testing status are not yet verified, so do not claim available. Windows private bridge is listening with existing enrollment/trust and explicit `--extended-control-trial` alongside transport/play flags;12 private gate tests pass. No assistant-issued audible commands. Physical acceptance next: (1) larger Albums/Artists/Playlists covers/names and scrolling/safe area; (2) idle NOW for about60 seconds then first Library visits and warm round trips; (3) Library recovers automatically after a transient failure without repeated manual taps; (4) same-track Pause/Resume, album Play and Up Next regression; (5) user taps Next once then Previous once, verifies actual native track behavior; (6) at comfortable playback level, one volume-down tap, then one up tap only after confirming the audible decrease. Stop on an uncertain outcome; never auto-replay. Persistent disk cache remains deferred; this release adds generous memory caching, memory-pressure trimming and bounded prefetch.


**26 October beta27.2.0 available:** after user sign-in, Apple build76e24c30-2bc9-4c71-951b-0f98b593d21b was assigned to the existing Naim NDX2 Controller TestFlight group and visibly verified Testing. Release source9ceae2a, run40296447908 attempt2, all71 native tests and four modern TLS checks passed; signed upload succeeded. Existing private bridge listener verified running with authorized extended-control trial and pairing preserved. Install over the paired app. Phone acceptance now includes larger Library cards/names, automatic Library recovery, idle prefetch and warm navigation, Pause/Resume/album/Up Next regressions, native Next/Previous, and one System Automation volume-down then one up tap after audible confirmation. No assistant-issued audible commands. Screenshot evidence remains ignored local/ios/live-trial/testflight-27.2.0-testing.png. Physical acceptance of this build remains pending.


**31 October beta27.2.0 physical acceptance and UX follow-up:** user reports all requested tests pass, including Next/Previous and audible volume controls. Retain three explicit observations as open UX issues: NOW buttons dim/disable for roughly a second when another control is pressed; Albums/Artists prefetch is observed but Playlists prefetch is not; larger Library covers are preferred but about half the second row is clipped. Source confirms a shared controlsAvailable command gate drives icon opacity and a300-unit Library viewport starts at180, while two182-unit cards plus16 gap need380 units. Native screenshot inspection confirms the clipping. Proposed next layout: Library title at existing left anchor; section tabs moved up and right beside it, separate from Back; raise grid to roughly110 and tighten card vertical padding/row gap to fit two144-unit cover rows plus names within the480-unit canvas. Keep notch/safe boundary unchanged; prevent bottom fade from obscuring the second-row labels. Separate visual busy feedback from the single-command safety gate: stable non-target icons, local feedback on pressed control, no overlapping writes/replay. Playlist prefetch is included in source but ordered after albums/artists and after renewals; starvation is a hypothesis, not a proven root cause. Trace playlist metadata/image availability and add fair scheduling plus all-section prefetch coverage. Feedback recorded only; no new build or player mutation in this turn.


**31 October refinement sprint (D040 amendment):** 27.2.0 physical functional tests passed. Authorized refinements keep NOW controls visually steady during serialized writes, add exact collection-provided playlist covers and authenticated source-page renewal, and move Library tabs beside its title so two rows of 144-unit covers and captions fit the safe canvas. The grid footer fade is reduced to four units to keep the second-row names legible. No mutation replay, route, firmware or trust changes. A read-only TIDAL check returned 12 playlist artwork relationships; native playlist browse had failed. Offline/native validation and the next TestFlight distribution are in progress, not yet claimed complete.


**Refinements released — 1 November 2026:** source `899a19f` (following `283a4f6`), tag `ios-preview-live-2026-10-31-refinements-320`, passed [release run 41242362462](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/41242362462): all **72 native tests** (67 unit/snapshot, five UI), four iOS26 TLS tests, unsigned archive and signed upload. **0.1.0 (29.1.0)**, Apple build `ca6dae58-b16a-4148-9004-d134f2c7211a`, is assigned to the existing Naim NDX2 Controller TestFlight group and verified **Testing**. The 52-capture gallery is `local/ios/review-2026-10-31-refinements/review.html`; changed captures were visually reviewed and remaining captures matched the prior reviewed build. Two full Library grid rows and names fit the unchanged safe canvas; NOW pending controls retain contrast and show target-local feedback, while serialization/uncertainty checks remain enforced. Playlist collection pages now include exact related cover metadata; source selection requires at least320 pixels, and renewal repeats the saved authenticated source-page request rather than failing native playlist browse. Of12 actual playlist relationships,11 had supported JPEG covers; absent/unsupported covers remain placeholders. No native playback capability is granted by collection artwork. The complete172-test Python suite, five Node tests and six silent demo stages passed; the final source-size selection also passed all nine collection tests. The corrected Windows bridge was restarted with existing pairing and explicit user-test gates. No assistant-issued audible commands. Physical acceptance of these refinements is pending.

Next phone checks: install29.1.0 over the paired app; test one Pause/Resume, Next/Previous and volume step for steady controls with localized feedback; leave NOW idle for about a minute then open Playlists and return after navigation to check prefetched/retained covers; verify both rows and captions in Albums, Artists and Playlists clear the safe perimeter. Original27.2.0 functional acceptance remains recorded. Do not forget pairing or re-import trust.


**1 November D040 defect sprint:** physical29.1.0 acceptance confirms Library layout, navigation artwork retention, volume, reconnect, Pause/Resume and Next/Previous. Remaining defects: one NOW button flash and Playlists not prefetched (manual loading and retention pass). Cross-launch artwork persistence stays deferred. Source tracing found perform() cleared command feedback during preflight/readback while preparingCommand still disabled controls; retain the enclosing command's feedback through the whole operation and remove press-opacity dimming only for NOW transport/volume icons. Prefetch pages and images now rotate across sections, prioritize never-read pages, and skip authoritative missing playlist covers rather than retrying native playlist browse. Added delayed three-stage command/no-overlap and all-section/failure/missing-cover prefetch regressions. Native validation and release pending; no audible commands or bridge/firmware/route changes.


**1 November 2026 defect sprint validation/upload:** source `1ac294c55209980ac4bc6c4637694dfdf9aa44fe`, tag `ios-preview-live-2026-11-01-feedback-prefetch`, passed [release run 41313655226](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/41313655226): 75 native tests (70 unit/snapshot and five UI), four modern TLS tests, unsigned archive and signed upload of **0.1.0 (30.1.0)**. Offline validation passed 172 Python tests, five Node navigation tests, six silent demo stages and project-generation verification. The 52-capture native gallery is `local/ios/review-2026-11-01-feedback-prefetch/review.html`; 50 captures match the accepted prior build byte-for-byte, with the other two visually reviewed without layout regressions. New tests cover command feedback throughout preflight/write/readback without permitting overlapping writes, all-section prefetch fairness, failure progression and missing playlist covers. Apple processing/group assignment is pending. Physical validation remains required; no assistant-issued audible commands.


**1 November 2026 beta30.1.0 available:** Apple build `d7b8e4b4-3660-4969-bd89-d852181dcf88` is assigned to the existing **Naim NDX2 Controller TestFlight** group and visibly verified **Testing**. Release source `1ac294c`, run41313655226; validation above passed. Screenshot proof: ignored `local/ios/live-trial/testflight-30.1.0-testing.png`. Install over the paired app; no bridge restart or re-pairing is needed for this iOS-only sprint. Targeted phone acceptance: (1) press NOW Pause/Resume, Next/Previous and volume individually and confirm other controls do not flash, while commands still work; (2) leave NOW connected and idle for60-90 seconds, then open Playlists for the first time and check covers are ready, followed by a navigation round trip to confirm retention. Playlists without a supported source cover retain a placeholder. These two fixes remain awaiting physical acceptance. Cross-launch disk artwork caching remains deferred. No assistant-issued playback or volume changes.


**1 November 2026 beta30.1.0 phone feedback and prefetch investigation:** user reports NOW buttons PASS, but all Library sections still load covers on first opening after the requested idle wait. Prefetch acceptance therefore FAILS; do not mark it fixed based on unit tests. Isolated read-only checks using the existing connection returned observed responses for all four first Library pages (12 items each, approximately143-409ms across two checks); account was connected. Albums/Artists/Tracks pages had no direct cover references and require metadata reads; Playlists exposed11 supported covers of12 items. Sample metadata and artwork reads succeeded (metadata173-571ms; artwork33-238ms). These host-side checks do not prove phone scheduling or cache population. Private timing evidence: ignored local/ios/live-trial/prefetch-read-check.json. Source review: existing prefetch tests invoke helpers directly rather than the timer scheduler; scheduled page prefetch occurs after artwork work and can be skipped when that read loses freshness/connectivity. Also deactivate() calls invalidate() with its default clearArtwork=true, clearing prefetched pages/images on foreground exit. Asked whether the phone remained lit or locked during the idle wait; cause is not yet established. No playback/volume commands, bridge restart, pairing changes or new release in this investigation.


**1 November 2026 prefetch trace resolves this test run, not the intermittent cause:** user clarified the failed repeat stayed lit, so sleep is not a sufficient explanation. Restarted the same private authenticated Windows bridge with existing pairing/test flags and bounded action/kind/timing-only logs; no assistant-issued playback or volume changes. In the following phone idle trace, Albums, Artists, Playlists and Tracks first pages were observed at15:29:47,15:30:02,15:30:18 and15:30:33 UTC, with successful artwork reads. The user then opened all four sections and reported **Immediately visible**. This is physical prefetch PASS for the traced run of the unchanged30.1.0 app, alongside NOW buttons PASS. Preserve the earlier all-section prefetch failure as intermittent/unexplained; a bridge restart preceded recovery but causation is not proven. The trace also shows substantial expiry renewal traffic and repeated playlist-page revalidation; these are optimization candidates, not a proven cause. Raw trace remains ignored `local/ios/live-trial/prefetch-trace.log`. Added a production-timer regression simulating90 seconds of idle NOW, polling and artwork work, verifying all four sections receive covers without direct prefetch-helper calls or mutations (source f5e76de). No speculative production scheduler change or new TestFlight upload. Current phone build remains30.1.0.


**Scheduler regression validation:** [run41321053099](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/41321053099), sourcef5e76de, completed successfully: 76 native tests (71 unit/snapshot plus five UI), four modern TLS tests and unsigned archive. The new90-second production-timer prefetch test passed. This corroborates the successful traced phone run; it does not erase the earlier intermittent failure or establish its cause. Continue testing the existing30.1.0 build; no new production code or release was needed for this investigation.


**1 November D040 app-switch artwork retention amendment:** user explicitly authorizes keeping artwork visible across foreground/background transitions and refreshing in the background without blanking it. Retain bounded in-memory previews and Library page display state on ordinary deactivation; expiry continues to govern authenticated renewal, but no longer erases already-loaded display pixels or their palette. Never extend original deadlines locally or use retained images/page display as player freshness or permission to write. Resume first obtains a fresh authenticated snapshot; an expired visible Library page refreshes while its saved contents remain visible. Failed ordinary reads retain display artwork. Explicit invalidation, trust/authentication failure, changed bridge boot and transport/enrollment replacement still clear artwork; memory-pressure and256-image/1024-binding bounds remain. This supersedes earlier expiry-as-display-removal language only; bridge registration/expiry, routes, rate limits, firmware and no-replay rules are unchanged. This is in-process retention, not disk persistence or networking while iOS suspends the app. Lifecycle/renewal/security regressions and next TestFlight validation pending.


**1 November artwork-retention validation:** source `720d7bc07384c50e6d5efa626127ca7cd2a4800a`, tag `ios-preview-live-2026-11-01-artwork-retention`, [release run41323697269](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/41323697269) passed79 native tests (74 unit/snapshot, five UI), four modern TLS checks and unsigned device archive. New tests passed for expired NOW artwork surviving suspend/resume and a failed refresh; Library page/covers remaining visible during held metadata/image refreshes; and cache clearing on explicit invalidation/transport replacement. Python172 tests, Node5 tests, six silent fixture stages and generated-project verification passed. Initial sandbox Python/demo attempts encountered Windows temporary-directory permission errors; the unchanged suites passed outside that restriction. Signed upload and group assignment are pending, not yet claimed available. Phone checks after release: switch to another app and return promptly on NOW and Library; repeat after more than60 seconds away/locked and confirm covers remain visible while reconnecting and refreshing, with controls working after fresh connection. Force-quit/process termination still loses the memory cache.


**Retention release visual review:** the52-capture gallery `local/ios/review-2026-11-01-retention/review.html` was generated from artifact13090951973 for source720d7bc. All but three native captures match the previous reviewed gallery byte-for-byte; changed after-search, artist-tracks-phone and keyboard captures were visually inspected with existing layout/safe boundaries preserved. Signed upload of0.1.0(31.1.0) succeeded (job124901779459).


**1 November beta31.1.0 available:** Apple build `7fedbd84-b175-4222-8c2b-04254a9ea29e` is assigned to the existing **Naim NDX2 Controller TestFlight** group and verified **Testing**. Source720d7bc, tag `ios-preview-live-2026-11-01-artwork-retention`, release run41323697269. All79 native tests, four TLS tests, required offline checks and visual review passed. Screenshot evidence: ignored `local/ios/live-trial/testflight-31.1.0-testing.png`. Install over the paired app; no re-pairing or bridge restart required. Acceptance pending: retain NOW and Library covers after a short app switch and after over60 seconds away/locked, with asynchronous renewal without placeholders and fresh controls after reconnection. Cached artwork remains display-only; trust failure/bridge replacement still clears it. No disk persistence, firmware/route changes or assistant-issued audible commands. Prior30.1.0 button and traced prefetch passes remain recorded; earlier intermittent prefetch failure is not declared resolved by this lifecycle change.


**1 November beta31.1.0 physical acceptance:** user reports PASS for the requested NOW and Library artwork-retention checks after switching apps promptly and after more than60 seconds away/locked. This completes physical acceptance of the app-switch retention change; prior NOW button, transport/volume and traced idle-prefetch passes remain recorded. Keep the earlier intermittent all-section prefetch failure in the history because its original cause was not established. Recommended next phase is ordinary-use soak testing on31.1.0, including a longer idle return and recovery from a temporary Wi-Fi interruption; do not start another release solely for these checks. Persistent artwork across process termination and live voice capture remain separate future scope. No new code, bridge restart, pairing change or player command in this acceptance-recording turn.


**1 November 2026 D041 Pi deployment:** installed local Home Assistant app0.1.0
on the existing Raspberry Pi4/4GB, Home Assistant OS18.3/Core2026.10.4. Pre-install
backup completed. Encrypted private configuration transfer; same existing CA,
new host-specific leaf with strict SKI/AKI/SAN/EKU validation; CA signing key remains
on Windows. App has no HA/Supervisor API, host network or Docker privileges. Existing
HTTPS routes and auth/rate/command bounds remain. First start before Supervisor
created the app-config directory exited safely; after provisioning and correcting
strict leaf certificate extensions, verified authenticated real snapshot80ms,
queue32ms, Albums162ms and Playlists407ms (12 items each). 320px artwork cold456ms,
cached34ms; unauthenticated requests401. Retained enrollment verified after a bridge
app restart. Windows fallback TLS remains reachable; no assistant-issued audible
commands. Start-on-boot/watchdog enabled. Initial idle bridge memory about18MB,
CPU0.01%; HA Core CPU0.22% at sample, not sustained-load proof.

177 Python tests, five Node navigation tests and all six silent demo stages pass.
The Pi-side sampler started at17:17:06 UTC on1 November, scheduled to finish after
17:17:06 on2 November, recording every five minutes in private app storage. The
sampler survives PC shutdown, but a Pi/Terminal app restart can interrupt it; missing
samples are not a pass. Host trial is running; phone origin cutover/pairing and
physical acceptance are pending. User was asked to prepare Pairing using the new
private Pi origin and the same v3 trust certificate. Windows files/pairing are
preserved; rollback after token rotation needs secure TIDAL-state synchronization.
No production reliability or24-hour completion claim. See docs/pi-bridge-trial.md.
A separate proposed hourly Codex follow-up was rejected by automatic approval
review as a persistent schedule without explicit authorization; permission was
requested. This does not affect the already-running bounded Pi sampler.

## 5 December 2026 — D041 Pi trial reviewed

PASS for the recorded 24-hour host coexistence trial, combined with the user's
previous phone acceptance (all requested checks passed, including Windows off).
The sampler completed on 2 November at 17:21:44 UTC. There were 287 samples from
1 November 17:17:06 to 2 November 17:21:40 UTC; maximum interval 304 seconds.
All 574 host statistics responses were successful and all 287 bridge status
records shared one process start, with no observed bridge restart. Bridge RAM
was 18.27–32.61 MiB (28.68 MiB final), sampled CPU peaked at 6.43%; HA Core RAM
was 715.20–750.69 MiB, sampled CPU peaked at 4.0%. One rejected bridge request
is present in aggregate counters; this alone does not establish a failure.

At review, Home Assistant responded and the bridge app was Running, with boot
start and watchdog enabled; current displayed RAM was 24.74 MB. Its process
start still matched the trial start. Sampling is not continuous end-to-end
availability proof, and no new phone acceptance or playback test was performed
on 5 December. Windows fallback is preserved. The host leaf certificate expires
31 December 2026 at 17:07:31 UTC and requires planned renewal before then.

## 5 December 2026 — Pi leaf certificate renewal

User authorized renewal while preserving existing phone pairing and Windows fallback.
Renewed only the Pi server leaf under the existing CA and existing Pi public/private
key. Retained subject, SAN, EKU, key usage, SKI and AKI. Staged chain passed strict
OpenSSL server-purpose/IP verification and public-key match before atomic install;
original chain retained in protected Pi storage for rollback. Restarted only the
bridge app. Post-restart SHA256 checks confirmed unchanged key and trust files;
canonical device-map digest confirmed saved enrollments unchanged. Desktop strict
TLS validated the served renewed certificate, and the existing protected operator
enrollment returned an observed real snapshot. No phone re-pairing, playback,
volume command, provider-token migration or Windows fallback modification.

New leaf expiry: 7 January 2027 15:44:31 UTC. Existing phone CA expires 8 January
2027 15:44:31 UTC, so extending beyond that requires planned trust-anchor renewal
on clients, separate from this leaf-only maintenance. Physical phone reconnect
confirmation remains pending. Correction to the preceding trial note: the old
leaf expired at 31 December 2026 17:12:31 UTC; 17:07:31 was its start-time minute,
not its expiry minute. Network verification here established the exact old expiry.


**5 December D042 Pi delivery deployed:** source a499673 rebuilt successfully in
the existing Home Assistant bridge app. Active TLS chain, server key, trust file
and device records compare unchanged to the pre-update hashes. Existing operator
credential passed strict TLS legacy snapshot, opt-in generation0 trust delivery,
generation1 acknowledgement (no repeated bundle), and unauthenticated request401.
The operator acknowledgement is NOT the phone acknowledgement. Bridge started and
watchdog remain enabled. Generation1 old+v4 trust manifest is active; new v4 server
chain is still staged, awaiting updated phone acknowledgement before cutover.
Private backup and verification report remain in the local migration directory.
No playback/volume commands or phone revocation were issued.


**5 December native trust validation setup failure:** release run47551103375
(source a499673) compiled, but the new real-Keychain test failed with
errSecMissingEntitlement(-34018) in the unsigned simulator host. The other80 native
tests (including five UI) and five other modern trust tests passed. No signed upload
ran. Source5e438ff enables local ad-hoc signing for simulator tests only, retaining
real Keychain checks; distribution credentials/profile and unsigned device-archive
check remain unchanged. Release run47552084961 (prospective33.1.0) is pending.


**5 December D042 native validation PASS:** source5e438ffd46cb585f5aca1a651de31b60d0617ffa,
tag ios-preview-live-2026-12-05-trust-renewal-r2,
[release run47552084961](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47552084961)
passed81 native tests (76 unit/snapshot and five UI), six additional iOS26 TLS/trust
tests, and the unsigned device archive check. Real simulator Keychain renewal now
passes with local ad-hoc signing, preserving the exact enrollment and persisting
revocation; the earlier unsigned-host failure was not skipped. Artifact IDs
15946382451(native) and15946582098(TLS). Signed33.1.0 upload is running; availability
and physical automatic trust update remain pending. Production UI is unchanged.


**5 December D042 signed upload succeeded:** job145778383353 uploaded0.1.0(33.1.0)
at18:26:54 UTC from validated source5e438ff. Apple processing/group assignment
remain to be verified. Apple warned that uploads from April2027 require iOS27 SDK;
this build's iOS26.2 SDK was accepted. Track toolchain upgrade as future maintenance.


**5 December D042 beta33.1.0 available:** Apple build
5eefb935-ccce-4b9e-9903-8de831d398d3 is assigned to the existing Naim NDX2 Controller
TestFlight group and verified Testing (90 days remaining). Screenshot evidence is
ignored local/ios/live-trial/testflight-33.1.0-testing.png. Source5e438ff, release
run47552084961,81 native tests plus six modern trust tests and archive PASS;179 Python,
five Node and six demo checks passed, plus11 focused distribution checks after the
simulator-only signing correction. User asked to install over the paired app and
leave NOW connected for20 seconds. No file import or re-pairing. Pi is delivering
generation1 under current valid v3 TLS. Wait for the PHONE device acknowledgement
(not the operator's generation1 test) before installing staged v4 chain and combined
trust, restarting bridge and verifying the same enrollment. Windows fallback remains
untouched, with a separately staged same-key v4 leaf; do not activate both TIDAL
hosts. Actual phone automatic renewal and v4 certificate cutover are still pending.


**5 December D042 physical automatic trust delivery and Pi cutover:** user installed
TestFlight33.1.0 over the existing app and confirmed NOW connected without a file
import or new pairing code. The actual phone (distinct from the operator test)
acknowledged trust generation1 before cutover. Installed the staged v4 Pi chain
and combined public trust, retaining the previous active files for rollback, then
restarted only the bridge. The phone acknowledged generation1 again after restart;
strict TLS against the v4 CA, exact expected leaf, the unchanged operator enrollment
and unauthenticated401 checks all pass. Device-record and private-key hashes are
unchanged. Bridge is started with watchdog enabled. Active leaf expires
5 December2027 at17:49:53 UTC; v4 CA expires5 December2031. Public/host evidence is
in ignored local/ios/live-trial/trust-transition-20261205/cutover-verification.json.
User confirmed NOW still shows the real player and is connected after the
certificate switch: physical automatic trust renewal and preserved pairing PASS.
This completes D042 phone acceptance for TestFlight33.1.0. Windows fallback
launcher, vault, keys and active certificates remain unchanged; its
separately staged same-key v4 leaf is not installed. Do not operate both hosts
against shared rotating TIDAL authorization. No playback/volume command, phone
revocation, pairing reset or credential replacement was performed. Trust delivery
is automatic for connected paired clients; future server certificate issuance and
operator rollout still require maintenance before expiry.

**5 December Presence design rejection and revision (D043 amendment):** user confirms
34.1.0 enters quiet water, but finds it too dark and its geometric rings inconsistent
with the organic app. This is an aesthetic failure; no blanket physical acceptance.
Revised native presentation uses bundled natural riverbed artwork with soft moving
reflections and removes the additional Presence brightness cap. Timings, first-touch
consumption, retained artwork/navigation, pairing, Pi and Windows fallback remain.
Native validation and capture review are recorded below; revised phone acceptance remains open.

**Organic Presence native validation:** final source `8f5b886` passes all 88 native
tests, six iOS 26 trust tests and device archive in run 47559076117. The first
iteration's native visual review caught hard light-band edges; these were softened
and revalidated. Build 35 is deliberately unassigned. All 60 final captures are
covered by direct review or exact pixel comparison. The local 179 Python tests,
five navigation tests and six silent fixture stages passed. Build 36.1.0 uploaded successfully and Apple shows Testing in the existing
Naim NDX2 Controller TestFlight group. Physical aesthetic acceptance remains open. See
[ios-display-presence.md](ios-display-presence.md). No live player commands or host changes.

**6 December build 36.1.0 phone feedback:** quiet-water design is much better;
tap-to-wake and the configured dark-screen timeout PASS. Presence appears static
with iOS Reduce Motion explicitly OFF. Motion acceptance FAIL; the earlier still
captures did not establish motion. Preserve the accepted riverbed, brightness and
wake/timing behaviour. Revised reflections travel further with clearer contrast,
and a periodic 12 fps clock drives them only while active and motion is allowed.
Native validation now includes a six-second foreground frame-difference check and
four timed phases in each palette. Native results, visual review and next TestFlight
assignment are pending. No bridge, pairing, trust, Windows fallback or live commands.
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


**6 December D044 voice-search sprint:** user authorizes live voice search next.
Real on-device capture is enabled only outside preview/fixture mode. First-use
permission setup requires a fresh microphone tap after grant; partial transcript,
explicit search/no playback, typing fallback, silence/30-second stopping and
cancellation/late-callback protection are implemented. No bridge, firmware, routes,
trust or host changes. Eleven local project/distribution checks pass; native
validation, new permission/recovery captures, release and physical voice acceptance
are pending. See [voice search](ios-voice-search.md). Build 38 Presence phone
acceptance remains open; this sprint does not assert it passed.

**6 December live voice-search beta released (D044):** source `4ab7f1e`, tag
`ios-preview-live-2026-12-06-voice-search-r3`, passed [run 47645689742](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47645689742):
100 native tests (94 unit/snapshot and six UI), six additional iOS 26 trust tests,
unsigned device archive and signed upload of **0.1.0 (41.1.0)**. All 75 captures
covered: 69 pixel-identical to reviewed build 38, four changed and two new captures
inspected. First-use permission, microphone-ready and recovery text fit the existing
Find layout. The foreground Presence motion check also passes. Apple processing
completed; the existing **Naim NDX2 Controller TestFlight** group is assigned and
build **41.1.0** visibly shows **Testing**. Earlier candidates 39/40 were blocked
before upload; their compile/test issues were corrected, not waived.

On-device voice starts only after an explicit microphone tap. First-use permission
setup requires another tap after grant; partial words appear as spoken. Stop/Ready
then explicit Search returns catalogue results without automatic playback. Typing,
30-second limit, silence stopping and interruption/background cancellation remain.
See [voice search](ios-voice-search.md) for evidence and phone checks. Physical
recognition accuracy, permission UX and microphone performance with room music/in
the case remain open. Build 38 Presence phone acceptance is also still open. Existing
pairing, automatic trust renewal, Pi bridge and Windows fallback are unchanged.
No live player commands, bridge/firmware/route changes or credential changes.


**6 December physical voice failure under investigation:** user granted microphone
permissions in build 41.1.0; a Stop button appears briefly, followed almost
immediately by the generic capture error. No successful transcription is confirmed.
This is a startup failure observation, not evidence of a microphone/hardware cause.
Phone Dictation availability is being checked. Staged audio-start diagnostics and
allowlisted Speech error-code guidance are prepared, with no raw system errors or
transcripts logged. No automatic retries, cloud recognition or bridge changes.
Eleven local project/distribution checks pass; native validation remains pending.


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


**6 December saved-status defect (open):** user reports “Saved status unavailable”
on Album and other detail screens. Offline reproduction confirms a deterministic
contract/adapter mismatch: `Contract.handle(library_state)` forces `fresh=True`,
while the Pi's `ObservedReadOnlyLibrary.contains(..., fresh=True)` always returns
None. After a synthetic collection page, direct cached membership is True but the
phone contract returns observed/unknown. No live account or player requests were
issued. This explains the message in the current source; deployed Pi state was
not independently inspected in this check.

Next defect sprint: reconcile read-only membership observations with explicit
fresh verification, represent read-only capability honestly in the native UI, and
avoid showing unknown as a transient error or enabling unsupported save actions.
Preserve bounded nonblocking reads, original observation expiry/account boundaries,
unknown-write handling and no false “unsaved” claims from partial collections.
Check Albums, Tracks, Artists and Playlists from Library, search and NOW links,
including expiry and disconnect. No app/bridge code or running host changes yet.


**6 December coherent-water preview revision:** user cannot perceive movement in
v1. Parent decoded the old MP4: 0-to-6s mean RGB change about 1/255, so the file
contains motion but it is too subtle for acceptance. Sub-agent prepared a stronger
preview only in `local/ios/presence-refraction/local/presence-refraction-review-v2/`.
Broader existing light crests are extracted/reconstructed, with an 18-second coherent
cycle; source stone grain and engraved note remain stationary. Revised GIF is
720x394, 108 frames, infinite loop, 18s, with timer/bar outside the artwork. MP4
is 1024x534, 216 frames/18s; original/revised comparison also provided. Decoded
artwork 6s mean change is about 3.43/255; source note-centre delta is zero (lossy
MP4 up to 1/255). Parent inspected phase sheet and decoded GIF frame. User
visibility/aesthetic acceptance pending; native code is NOT updated to this
revision, no merge or TestFlight release. Do not infer native/device validation
from the prototype. The preview generator is in the isolated refraction worktree.


**6 December distance-aware water concepts (preview only):** user rejects v2 as
too subtle on iPhone 11 at 2–3 m and requests a natural wave/current cause. Isolated
sub-agent commit `e50f758` on `codex/presence-coherent-refraction` adds v3 preview
generator/evidence only. A gentle river current (12 s) and B broad waves (10 s) move
broader existing light crests with focusing coupled to the same travelling field.
Parent showed both GIFs; source note centre unchanged, no source/camera transform.
Decoded2s artwork change is~7.4–7.7/255 and survives 160 px thumbnail reduction;
whole-frame mean luminance range<0.75/255. Thumbnail is a perceptibility proxy,
not proof of actual 2–3 m phone visibility. No native integration/release; user
choice and physical-distance acceptance pending. Artifacts are ignored under
`local/ios/presence-refraction/local/presence-refraction-review-v3/`.

**Parallel API evaluation requested:** user explicitly asks a second agent to
run20 varied music-selection combinations and evaluate results. Agent
`music_selection_evaluation` owns read-only live evaluation and a separate report;
no playback/library/queue/volume changes, deployment or trust changes authorised.
Initial code finding: app voice/typed Find uses literal TIDAL search; earlier
natural-language recommendation service is not connected to Pi ConnectedBridge.
Do not present semantic query handling as implemented. Live observations pending.


**6 December latest direction supersedes v3 acceptance:** user rejects BOTH A/B
previews as distorting the entire riverbed/rocks. Required effect is shimmering
light, with stone geometry/texture/shadows/note fixed. Sub-agent now prepares a
preview with no spatial image/mask transport: fixed caustic-ridge locations with
coherent illumination modulation only. Must review difference masks and crops for
mineral-texture contamination; no perfect baked-light separation is claimed.

**Music selection is central; fix authorised:** user explicitly authorises fixing
the missing natural-language music-selection flow. Baseline20 actual Pi searches
completed; evaluation agent is finalising details/report. No implementation or
live OpenAI requests yet: OpenAI API Key skill's mandatory reuse/create choice is
pending after safe checks found no key in process, user and machine environment or
project env/OpenAI-named files. Parent owns that single credential question; avoid
duplicate requests. Read-only TIDAL evaluation and water preview can continue.


**Live selection baseline complete:** see
[music-selection-api-evaluation-2026-12-06.md](music-selection-api-evaluation-2026-12-06.md).
20 actual Pi search cases plus20 native metadata detail reads: all 40 HTTP 200/observed;
intent/usefulness: 13 pass, 5 partial, 2 fail. Search median 519 ms, p95 642 ms, maximum 706 ms
(desktop-to-Pi, not phone rendering). All 144 album/track result rows omitted artists;
Blue/Hello ambiguity verified against different native performers. Natural-language
constraint/refinement support absent fromactual app flow. No playback/library/account
mutations, new enrollments or OpenAI requests. Metadata-only TIDAL correction is
assigned independently while the OpenAI reuse/create choice remains pending.


**6 December independent metadata correction integrated:** `be0742b` retains
credited artists in album/track search results using batched nested TIDAL includes.
Parent reviewed the diff and reran the five focused tests after integration; the
isolated full Python suite passed 184 tests after canonical generated-project
normalisation for Windows line endings. Direct live catalogue comparison populated
80/80 performer labels (previously 0/80), with identical IDs/rank and no additional
page-request fanout. See [artist metadata](music-search-artist-metadata.md).
No Pi deployment or native release yet. This fixes disambiguation, not the missing
natural-language selector. The OpenAI reuse/create decision is still pending;
no OpenAI requests or dependent implementation occurred.

**Latest water preview — illumination only:** isolated `bf9d96b` provides
`local/ios/presence-refraction/local/presence-refraction-review-v4/illumination-only-shimmer.gif`
and MP4. Fixed source and mask coordinates; scalar illumination changes only on
selected existing caustic ridges. Source pixels outside the mask and note centre
are unchanged. Parent inspected crops/difference maps and showed the GIF. User
perceptibility/aesthetic approval and actual phone at 2–3 m acceptance remain pending.
ALL earlier spatial candidates are rejected, including native candidate `0217048`:
do not merge or release it. v4 is preview-only, not a native implementation.


## 6 December 2026: AI search restoration deployment

The user created replacement GitHub Actions secret `NAIM_NDX_CONTROLLER_OPENAI_SECRET_KEY` after the previous POC credential could not be located, then explicitly approved provisioning it on the Pi in `/config/private/openai.env`. It is not the recovered original credential. The one-time provisioning branch is `codex/ai-provision-20261206`; run 47680926317 succeeded. Only a CMS-encrypted configuration and source package were exported. The recipient public key was matched against the Pi certificate through the authenticated Home Assistant terminal. No plaintext API key was printed, stored in source, included in an app, or entered into browser/shell input.

The key was decrypted directly on the Pi into an owner-only (0600) file. The prior local app source was backed up, and the bridge source at `b4aa294` was rebuilt successfully. The bridge reports started, protected and watchdog enabled. Before/after checks match both enrolled-device records and TLS certificate/private-key files. Windows fallback was untouched. No playback or volume commands were issued. This proves provisioning and service restart, not recommendation quality.

The bridge now exposes authenticated, bounded asynchronous `discover`/`discovery_status` jobs. Native typed/voice Find presents a brief, up to three suggestions, explicit refinement and direct TIDAL fallback; selecting a suggestion searches the real catalogue and never starts playback automatically. Provider errors stay local to Find. Source `e6d7df0` includes viewport/hit auditing and updated UI tests after the first native run caught discovery scroll/audit overlap and old literal-search UI expectations. Native run 47680799788 and the live 20-case AI/catalogue evaluation are pending at this checkpoint. Do not call this released or phone-accepted yet.

The physical shoreline v5 handover remains concept only, with no app boundary changes. Water animation and saved-status issues remain separate; no rejected water prototype was merged.

## Editable Pi discovery policy — 6 December 2026

Backend 98247b7 passes all 199 offline Python tests. Valid policy replacements are
read on the next request; missing/malformed/oversized/unreadable files retain the
last valid in-memory policy or startup default. Protocol, model, key and playback
authority remain unchanged by policy edits. The extracted 3,083-byte full-model
default is byte-identical to a967603; SHA256
`726b1ac75fc3f79c6c9075e1a346208afc2ea219eb5a7a396290ccd9f12a08a5`.

Source-only package run 47686769315 was checksummed and deployed to the Pi. Rebuild
completed; bridge started with protection/watchdog enabled. Prompt mode 0600 and
hash verified; TLS files and enrolled-device records match pre-update evidence.
Windows fallback untouched. Full-model live quality rerun remains separate/pending.

### Catalogue-grounded recommendation candidate

Backend a81d9e5 adds an independent public-catalogue verifier. All 213 Python tests
passed; the final clarification-era retention adjustment passed 14 focused tests.
Wrong title/artist, unsupported editions, explicit-era contradictions, missing dates,
rate limits, time budgets, context retention and request-schema compatibility are
covered. A live manually supplied candidate check rejected a 2002 album for the 1990s
and retained catalogue-dated 1995 and 1998 recordings in 2.09s, including track album
metadata without per-item detail fanout. This proves the verifier on these cases,
not model quality; the combined provider/verifier live gate remains pending.


### Search timing baseline — 6 December 2026

Instrumented baseline e5a5f22 was deployed from source-only run 47690316056,
artifact 16004428227 (ZIP SHA256 bf68545d60bb531457a3938395692696c35e59dec3ebc858517f8dae31e9826e).
Archive and all seven entries verified; bridge rebuilt and started with protection
and watchdog enabled. TLS key/chain and device-record fingerprints unchanged;
editable policy remains 726b1ac75fc3f79c6c9075e1a346208afc2ea219eb5a7a396290ccd9f12a08a5.
No player commands or Windows fallback changes. Eleven local iOS project/distribution
checks passed. Native timing/polling source 3f77e71 was tagged
ios-preview-live-2026-12-06-ai-search-latency; release run 47690838818 is validating.
No TestFlight assignment or phone performance acceptance is claimed here.


Native search timing source3f77e71 passed113 simulator tests (106unit/snapshot,
7interaction), six iOS26 TLS tests and unsigned device archive in run47690838818.
Artifact16005214297 ZIP SHA256770ef406aba2a808bf4dea4269367566316d8db1d721f2243ef86badbf4b9ff1
verified. The new Connection timing capture was inspected at1510x692: all three
diagnostic lines fit below the uncertain-command row, with existing controls and
Back unobstructed. Signed upload is separate/in progress at this checkpoint.

Signed run47690838818 uploaded **0.1.0 (43.1.0)** successfully at19:37UTC,
source3f77e71. Apple processing/group assignment remains unverified because the
existing browser session expired and user sign-in/control return is pending.
Native42.1.0 remains unassigned and is superseded by43 for this release.


### Final hybrid deployment — 6 December20:24UTC

User returned authenticated browser control and authorized final checks/release.
Source4b2d6a5 package16005322983 from run47692912315 was downloaded on thePi;
ZIP SHA256505e9514151b788f294f398bbc3426eb37b508c17a742a3f5ed84523e776039a
and all8file checksums passed. Six reviewed Python modules copied; existing private
policy not overwritten. Rebuild completed, app started with protection/watchdog.
TLS key/chain and enrolled-device fingerprints unchanged; policy726b... unchanged.
Windows fallback untouched. Final read-only20-case evaluation plus refinements
and cache probes is in progress. App Store Connect shows43.1.0 Ready to Test;
What to Test saved, Groups0. Assignment remains gated on final live results.


### Editable English-prose policy — 6 December 2026

The final matrix exposed mixed-language explanatory wording for an unknown request.
A prompt-only correction now asks for English explanatory prose while preserving
original artist/album/track spellings. Baseline policy matched the verified package
before change; a dated private backup was preserved and replacement installed
atomically with mode 0600. No bridge restart, app build, credential, pairing or
Windows fallback change was needed. Live and versioned LF policy hashes match:
`5c96979cfb79f329ef1d04ef5b739c2780b3df94aa6d39fb377fd36082b9681b` (3,216 bytes).
Source copy: `docs/music-search-policies/2026-12-06-english-prose.txt`.
Targeted copy, contextual refinement and cache checks follow this policy change;
the preceding core 20-case results retain their original baseline-policy provenance.


### AI search released to TestFlight — 6 December 2026

App Store Connect now shows **0.1.0 (43.1.0) Testing**, assigned to the existing
Naim NDX2 Controller TestFlight internal group (one tester). What to Test is saved.
Native source3f77e71/run47690838818 passed113 simulator and6TLS tests; final backend
source4b2d6a5 passed228 Python tests and is deployed on the Pi. The live core20 and
focused refinement/cache checks support release for phone acceptance, not a blanket
musical-fit or latency guarantee. English-prose policy5c96979c is active; Blue ->
Joni Mitchell -> album retains the correct verified album. Explicit album/track
checks took537/764ms, artist736ms, cache415ms; full-context refinement reached11.828s.
One earlier local network-interrupted start remains unknown, not counted as a pass
or silently replayed. A fresh authorized context sequence subsequently passed.
See music-discovery-live-restoration-2026-12-06.md for complete provenance/limitations.

Existing phone pairing, TLS identity and Windows fallback are preserved. No playback,
volume, queue or collection mutations were issued. Phone installation and spoken
Find usability remain the next acceptance step. Build42 remains unassigned.


### One-tap voice search validated — 6 December 2026

Source `671423db129ca08da4710697864b7e19d615fd13`, simulator run
[47704044949](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47704044949),
passed **117 native tests** (110 unit/snapshot including 18 speech tests, seven UI),
six additional iOS26 TLS tests and the unsigned device archive. Eleven local
project/distribution tests passed. NOW mic -> listening -> automatic discovery is
covered by the real UI fixture interaction; speech lifecycle tests use synthetic
recognition, never live microphones or playback. Quiet completion is two seconds;
unchanged recognized words complete after four seconds despite continued audio
activity. Actual speech and room-music timing still require phone acceptance.

Run68's 13 changed Find/device/keyboard captures were directly inspected from
verified artifact16010545286, SHA256
`87e407b19927c98e2f1f54a35debc9a3974014644d6aa4f44508dae7b21915f5`.
Final source differs from that visual source only in the timeout test; app/UI files
are identical. Final artifact16011117102 advertised SHA256
`f88af8a67643ff93e55f6edfd49b57936bae10302483211e671a8d149002d5b8`.
The earlier compile failure was an obsolete Stop on silence binding; the later
single test failure expected the old manual Stopped stage. Both are corrected;
final tests verify nonempty timeout searches and empty timeout/cancellation do not.

No new TestFlight build was uploaded: automatic approval review rejected the release
tag push because the latest user request authorized UX refinement but did not
explicitly authorize a new external TestFlight release. The unpublished local tag
was removed; development-branch validation completed as the approved safer action.
Build43.1.0 remains the existing released build. Await explicit approval to tag,
validate/sign/upload and assign this implementation to the existing tester group.
Pi source/configuration, trust, pairing and Windows fallback are unchanged.


### One-tap voice search released — 6 December 2026

The user explicitly approved release to the existing TestFlight group, superseding
the preceding pending-approval entry. Tag `ios-preview-live-2026-12-06-one-tap-voice`
points to validated source `671423db129ca08da4710697864b7e19d615fd13`.
[Release run47707688487](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47707688487)
passed 117 native tests (110 unit/snapshot, seven UI), six additional iOS26 TLS
tests, and the unsigned device archive. Signed live-beta upload **0.1.0 (44.1.0)**
succeeded. Apple processing completed; build `c5eed2d0-a51d-48ea-af7d-96a0c2d5a872`
visibly shows **Testing**, assigned to the existing Naim NDX2 Controller TestFlight
group `c397cecc-a632-4ab6-bc5a-395b4d7bc2fc` (one tester). What to Test was saved.

Native evidence artifact16012538194 (137,877,645 bytes), advertised SHA256
`ad30d69f8818e010df8217358cbb89b22788b20e5ffddfad75a0d7cd368cd5c1`;
TLS artifact16012656620 (110,520 bytes), advertised SHA256
`e9379f0668b4d0f9bdbea07b67e60978f06c6a9de5fad10fb71221eaacbd7fc1`.
Apple emitted a non-blocking future SDK warning: iOS27 SDK required from April2027.
This accepted December2026 TestFlight upload uses iOS26.2 SDK.

Phone acceptance remains pending: NOW microphone once -> progressive words ->
automatic search; immediate finish via mic; longer speech and music in the room;
Refine; keyboard editing; Back/background cancellation. Synthetic tests do not
establish real acoustic timing. Existing phone pairing, Pi source/configuration,
TLS identity and Windows fallback are preserved. No playback, volume, queue or
collection mutation was issued. No other TestFlight group or build was changed.


### Build44 phone acceptance and next defect — 7 December 2026

User updated and tested TestFlight44.1.0 and reports one-tap voice search PASS.
This closes the reported one-tap interaction acceptance; it does not individually
prove every unreported acoustic, cancellation or first-use scenario.

User still sees Saved status unavailable. Source inspection reconfirms the open
6 December defect: library_state forces fresh=True, while the deployed-adapter
implementation ObservedReadOnlyLibrary returns unknown for all fresh reads.
The current source has not corrected this mismatch; build44 was scoped to voice UX.
No new live Pi observation is claimed. Prioritize saved-status reads and honest
read-only collection presentation across Album, Track, Artist and Playlist details;
retain bounded reads, observation expiry/account isolation and uncertain-write
recovery. Do not infer unsaved from a partial collection or enable unsupported
writes. No code, Pi, pairing, playback or new release changes in this feedback check.


### 7 December — saved-status deployment and combined native candidate

Root cause confirmed: Contract forced fresh membership while the read-only adapter
returns unknown for fresh requests. The correction uses only recent positive
observations; no collection scan is introduced. Offline regression:230 tests PASS,
including readonly known/unknown/expired/disconnected states and writable fresh reads.

Deployed only m2_bridge.py and controller_service.py to the existing Pi app. Before
and after source SHA256 checks matched reviewed files; a private rollback copy was
retained. Supervisor rebuild completed, app started/protected/watchdog true. SHA256
comparison confirms server chain/key and saved device records unchanged. Home
Assistant Core info returned ok. Strict-TLS authenticated real snapshot returned
collection_writable=false. Read-only first pages of Albums/Tracks/Artists/Playlists
each returned12 items; one item per section returned saved and writable=false.
No playback, queue, volume, collection writes or Windows fallback changes.

Native candidate adds Answer/New search, read-only collection presentation and
bundled approved Higgsfield video. Native compile, screenshots and release remain
pending at this entry; offline/live bridge evidence is not a native acceptance claim.


### Build 45 uploaded and validated — 7 December 2026

Source e13759a, tag ios-preview-live-2026-12-07-followup-water-r1, release
run47789976861:127 native tests, six iOS26 TLS tests, archive and signed upload PASS.
Build45.1.0 is uploaded, NOT yet assigned to testers: App Store Connect sign-in
is pending. An async sign-in request is open; continue assignment when user returns.

Screenshot review prompted a stronger ongoing-motion test (initial capture had
been the loading still). Test-only b65e62e/run47793087437 also passed127+6 and archive.
App sources/media are unchanged from build45. Two post-startup video frames show
moving highlights; mean delta8.05, changed fraction63.7%. Detail/Answer/New search
screens reviewed. Native artifact checksums matched. Full evidence and remaining
phone acceptance checks are in docs/still-water/testflight-45.md.

Next: use the existing Edge App Store Connect tab, save What to Test for45.1.0 and
assign only Naim NDX2 Controller TestFlight group c397cecc-a632-4ab6-bc5a-395b4d7bc2fc.
Confirm Testing, record build ID and report release. No rebuild/re-pairing needed.
Pi saved-status patch is live and verified; TLS/device identity and Windows fallback
are preserved. No live playback/volume/collection mutations were issued.

## 7 December 2026 - Build 45 released

Build 0.1.0 (45.1.0), ID 27b69ab6-fef7-404b-84a1-783c8967eebc, now shows Testing in App Store Connect. What to Test was saved and only the existing Naim NDX2 Controller TestFlight internal group (one tester) was assigned. This supersedes the pending-sign-in checkpoint. No rebuild or re-pairing is required; Pi identity, phone pairing and Windows fallback remain preserved. Next is phone acceptance of saved status, Answer/Refine versus New search, and the Higgsfield quiet-water loop, wake, timeout and warmth. See docs/still-water/testflight-45.md for validation evidence and limitations.

## 7 December 2026 - Build 45 acceptance and voice presentation refinement

User reports voice search provisional PASS and quiet water PASS on build 45. Saved-status phone acceptance has not yet been reported. User requests a more organic finding-music animation and a better return path from voice search.

Implemented for native validation: a palette-tinted musical pebble with softly moving light contours, 24 fps only while active and a Reduce Motion still presentation; no invented progress or search stages. Search submission removes completed recording steps and superseded refinements from Back history while retaining the entry page. Cancel before submission restores previous results, item Back retains catalogue results, and a Now shortcut exits deeper searches. No bridge, prompt, pairing, hardware or playback changes. Native validation and visual acceptance remain pending.


## 7 December 2026 - Voice refinement build 47 uploaded

Source a474da7, tag ios-preview-live-2026-12-07-voice-pool-r2, release run 47820749938: all 133 native tests (123 model/snapshot, ten UI), six iOS 26 trust tests, device archive and signed upload PASS. Upload completed at 12:49 UTC. Build 0.1.0 (47.1.0) is uploaded, not yet confirmed processed or assigned in App Store Connect. Build 46 was cancelled before upload to correct an overlapping detail hit rectangle. Final search-album/search-artist captures inspected; checksum-verified artifacts and motion evidence recorded in docs/still-water/voice-search-refinement.md.

User has a pending Apple sign-in request. Do not use browser control until they return. Existing Edge Personal browser4/tab48197084 was handed over at Apple login; previous binding asc46. After sign-in, verify build47 processing, save What to Test, assign only existing Naim NDX2 Controller TestFlight internal group c397cecc-a632-4ab6-bc5a-395b4d7bc2fc (one tester), and confirm Testing before reporting availability. No rebuild or re-pairing needed. Pi, pairing, Windows fallback and quiet-water media unchanged. Phone acceptance should cover finding animation at normal distance, refinement/cancel, detail -> Results -> Now, and immediate Now controls. Saved-status acceptance remains unreported.

## 7 December 2026 - Build 47 released

Apple processing and existing-group assignment are complete. Build 0.1.0 (47.1.0), ID 427f8e60-4f33-415a-b35e-c6577a7cb97a, visibly shows Testing. What to Test was saved and only Naim NDX2 Controller TestFlight (internal, one tester) was assigned. This supersedes the pending sign-in checkpoint above. Code/source and validation evidence are unchanged; no rebuild or re-pairing is needed. Phone acceptance: finding animation, detail -> Results -> Now, refinement/cancel, and immediately available Now controls. Saved-status phone acceptance remains unreported.

## 7 December 2026 - Build 47 phone acceptance

User installed the update and reports both the finding-music animation and search navigation PASS. This closes the reported presentation/navigation acceptance for 47.1.0. Prior voice quality remains provisionally accepted and quiet water is accepted; do not infer unreported acoustic, accessibility or recovery cases from this feedback.

Next recommended work is acceptance and ordinary use, not another cosmetic release: confirm the saved-status correction on known saved Album/Track/Artist/Playlist items, then use the current beta for 24-48 hours including idle/wake, app switching and a temporary Wi-Fi interruption. Mounted-phone voice pickup, edge touch/readability and warmth remain physical integration checks once the enclosure is assembled. No new trial, scheduled automation, code change or player command was started. AI prompt refinement is already operator-editable on the Pi without an app release.

## 7 December 2026 - Saved status accepted and NOW alignment inspected

User confirms Saved status unavailable has gone, closing the reported saved-status phone defect. They will use build47 for the next couple of days and report issues; no scheduled follow-up or new release was requested.

Read-only alignment inspection of release source and its native captures confirms both NOW circle centres at canvas x524: play/pause x472 + 104/2, microphone x488 + 72/2. In the 1510x692 paused capture E49C4C7C-ACC5-46A1-9FF7-86B8760B5632.png, both ring bounding centres are x754.5 pixels (play extent679..830; mic702..807). The symmetric microphone and pause paths are centred. The outlined play triangle is asymmetric: thresholded bright-stroke centroid in the isolated glyph is x752.45 versus microphone x754.5, consistent with the reported apparent rightward mic shift. This is an optical-weight observation, not a misplaced mic or hit target. Any future polish should consider only the play glyph's optical placement, retaining aligned rings and tap areas. No UI/code or hardware change made for this check.
