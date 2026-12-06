# Evidence ledger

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

### 26 September 2026 — enlarged iPhone aperture

User-proposed 6.5 mm overlap on each outer phone edge gives a 137.9 × 62.7 mm nominal opening, 35.7% larger rectangular area than 118 × 54 mm. Updated layout generator, JSON, interface diagram and 1:1 paper template. Dimensions/centring and SVG XML checked offline; microphone paths remain a firm constraint, not a tested result. Notch registration, corner/relief geometry and physical acoustic comparison remain open.

**26 September aperture follow-up:** reduced every edge overlap to 6 mm per user instruction. Nominal aperture is 138.9 × 63.7 mm; updated generated layout, JSON, interface schematic and paper mask. Checked SVG parsing and all four paper-template offsets; no physical fit or acoustic proof.

**27 September 2026 — user physical feedback:** aperture size passes; square corners expose a small amount outside the screen at each corner. Updated template and schematics to provisional R3 mm in-plane corner radii without altering bounds or overlap. SVG geometry checked offline. Corner fit and microphone performance remain unverified.

**27 September — rounded aperture pass:** user reports “pass” for the R3 paper-template revision. Width, height and corner masking are now user-validated for that trial. No independent physical measurement, mounted voice or cradle-fit test is claimed.

**27 September — interface sample v1:** generated aperture frame and 0.4/0.8 mm spacer gauges as STL/STEP. Three valid solids and three watertight, consistently wound, single-component meshes; frame fits 170 × 95 × 5.2 mm and accepted aperture is unobstructed in CAD. Actual tessellation preview inspected. Open fixture has no retention, verified mic passages or physical result; see hardware/river-stone/iphone-mount/sample-v1.

**28 September — sample v2:** four end tabs added. CAD checks show zero nominal body interference at the shallowest spacer setting and clear 36 mm central end channels above the lip. Three valid solids and watertight, consistently wound single-component STL meshes within P1S bounds. Actual geometry preview inspected. Body-box check excludes buttons/camera/plug; no physical fit, slicing or acoustic validation claimed.

**10 October — v3 handover integration:** user-supplied updated README identifies snug-frame-0p20 as printed with perfect fit on 28 September. Same print exposed inactive display at all four R3 corners. Record physical body-fit pass and corner failure separately. R6.5 is a derived correction, not a physical pass. Phone STEP SHA-256 independently matches the handover. Original sample STEP/STL and source reports imported; their older unprinted status is superseded only for the user-tested 0p20 body fit. No source proximity/containment validation was rerun. New R6.5 and compact-study checks are stored alongside their outputs.

**Executed checks, 10 October:** v3r1 is a valid single solid and watertight single-component STL. Boolean difference removes 0 mm³ of original geometry and adds 34.25045 mm³ at aperture corners only; geometry above the 1.2 mm lip is unchanged by construction/check. Original imported STEP/STL hashes match the supplied package. Compact candidate 210 × 145 × 102 mm contains all study volumes; phone/frame/rear reserve/plug/turn boxes have zero bank-bay intersection. Candidate bounding volume is 27.5% lower than the old plan. Actual tessellation previews visually inspected. Cable boxes remain assumptions and no curved-shell fit or physical result is implied.


**10 October — shell study checkpoint:** Curved-shell working checkpoint: internal mesh validity does not survive STL reload (nonmanifold edge). Actual-phone collision/removal checks blocked; no full-shell release. Bank/bay/cover/camera internal intersections are zero. M3 coupon sliced at 17m36s / 2.86g, with embedded bed-temperature warning; no physical hardware test. See hardware/river-stone/iphone-mount/shell-study-v1/README.md.


**10 October — Lightning plug measured:** User reports 18 mm L, 5.25 mm H, 8.25 mm W following the plugged-in projection request. Recorded in cable-measurements.json; shell generator updated with explicit provisional clearances. Existing shell exports are not regenerated or newly validated. Cable diameter/bend, bank port and passed-fit spacer remain unresolved.


**24 October — routing assumptions:** User authorizes 4 mm cable allowance and front USB assumption. These are design inputs, not measured cable/port geometry. Previous fit-sample spacer use remains unknown; it does not invalidate the reported body-fit pass. No new CAD regeneration or print validation in this update.


**6 December — physical sample fit passed without spacers:** User states “The fit is perfect no spacers required” following the v3r1 print instructions. Photo shows the phone fitted in the frame. Record user-reported fit and zero spacers; do not infer separate edge-touch, microphone, charging, clamping or thermal tests. Photo retained in ignored local/fit-evidence-2026-12-06; SHA-256 and limits in hardware/river-stone/iphone-mount/sample-v3r1/physical-fit-result.json. Existing generated reports are historical; shell not regenerated.


**6 December — zero-spacer rear-retainer/shell checks:** Shell v2 uses double-precision Booleans and 0.002 mm simplification; all exported main parts reload as one closed volume. Actual community-phone shell contact is about 0.000060 mm³; keepers/cover have zero phone overlap. Sampled removal positions and correctly oriented L-key working poses pass within 0.001 mm³ numerical contact tolerance (neither continuous tool nor removal sweep is proven). Thirty-six rear-pad rays give 1.58–1.93 mm gaps. A 1,024-ray shell audit finds minimum sampled 0.80 mm at intentional acoustic floors; not a global thickness proof. Final shell offline support slice fits P1S, ~7 h / 267 g, not released. Retainer plate slice ~51m49s / 22.25 g, no supports, with inspected toolpaths. Both generic PLA profiles retain bed-temperature warning 1000C001; no printer contacted and no physical retention/acoustic/thermal pass inferred. Reports and actual-mesh previews are in shell-study-v2 and retainer-trial-v1.


**6 December - shoreline concept review:** User identifies visible left notch and imbalance after the test print. Three candidate cubic boundaries remain inside the passed R6.5 opening and centred at the existing aperture centre; retained aperture areas A/B/C are 89.3/86.3/81.6%. Proposed total content insets (L/R,T/B pt) are A(75,37), B(88,43), C(116,55), with a 2 mm geometric margin and nominal Apple pixel-density mapping. Actual v3r1 frame and shell-v2 meshes rendered unchanged with synthetic NOW/Library/quiet-water app captures; three 1:1 PDF mask pages rendered and inspected. Repair references establish the front microphone in the left receiver/sensor assembly, but exact inlet coordinates, active app microphone, optical cones and enclosed acoustic transfer remain unverified. No final CAD, app implementation or additional physical pass. See hardware/river-stone/iphone-mount/shoreline-concepts-v1/README.md.


**6 December - optical requirement resolved:** User explicitly permits front optics to be covered; voice search is the only required front function. This is a requirement decision, not evidence of microphone performance. Candidate artwork/masks and handover updated; front inlet and closed-channel acoustic path remain unverified.


**6 December - shoreline v2:** Following the user challenge, left-only candidates A/B/C retain 96.7/95.7/94.7% of the original R6.5 aperture area, preserving the passed right edge and corner radii. Independent hardware content insets and upper/middle/lower band envelopes are checked at 2 mm geometric clearance. Same frame/shell and app fixture scale used for comparisons. No physical notch, touch, voice or optical result inferred; front optics may be covered by the prior user decision. See hardware/river-stone/iphone-mount/shoreline-concepts-v2/README.md.


**6 December - B right-shore refinement:** v3 retains 93.2% of original aperture area. Right mid-height trim beyond the passed opening is 0.4283 mm; left band concealment remains at least 3.973 mm. All joins pass tangent-direction checks; contour, independent content rectangle and band envelopes pass geometric checks. Source frame/shell CAD remains unchanged. Revised single-page paper mask and before/after NOW/Library/quiet-water renders prepared; no physical fit, touch or acoustic result inferred.


**6 December - original B translated intact:** v4 translates original v1 B right segments 2-5 by +4.359589 mm X. Left end segments 8-11 and spans 0/7 remain exact; only joining spans 1/6 lengthen. Analytic cubic rightmost X reaches +69.45 mm. Shape invariants, tangent joins, containment and independent content envelopes pass; source CAD unchanged. Original B aperture area increases from 86.3% to 89.3%; unlike v2/v3, the original end shapes are retained. No physical notch, touch or microphone result inferred.


**6 December 2026 - shoreline v5:** Cubic top/bottom bows reach y=+/-31.85 mm; original left and translated right ends remain exact. Containment, tangent continuity and 2 mm-clearance software bands pass generator assertions. Aperture area is 90.7% versus v4 89.3%; seven source CAD hashes unchanged. PDF and review renders inspected. No acoustic/touch/physical acceptance inferred.


**6 December 2026 - screen-overlay clarification:** Added exact v5-to-passed/nominal-screen cross-sections and an explicitly illustrative physical-black/notch schematic. The earlier screenshot renders omit the physical notch, so cannot prove concealment. A 5.5 mm-deep illustrative notch leaves a sliver; this is a sensitivity illustration, not an actual phone measurement. No inactive top/bottom strip is exposed by the nominal centred model. Contour and CAD unchanged.


**6 December 2026 - actual Apple iPhone 11 reference:** Retrieved Apple R10 dated 2019-09-10 p132 via public archive. Cutout 35.96 x 5.15 mm, receiver/front-mic port 7.84 x 1.38 mm. Dimensioned contour comparison disproves complete concealment by v5: nominal maximum exposure 0.3554 mm, centre 0.265 mm, area 3.8169 mm2. Port is behind cover, about 3.109 mm from aperture in plan. No verified connected exterior acoustic path; shell internal relief alone does not prove one. Review artifacts in notch-microphone-review-v1. No geometry modified.


**6 December 2026 - v6 concept checks:** Exact v5 top/right/bottom control points preserved; left shoulder joins unchanged/tangent continuous. Apple-notch intersection is zero, minimum plan clearance 0.844589 mm. Proposed recess contains the complete receiver/front-mic footprint and opens into the aperture. Seven CAD STL hashes unchanged. Physical voice, printability and seated-angle concealment remain untested. PDF and diagrams inspected.


**6 December 2026 - River Stone v6 appearance review:** Added a built-in imagegen mockup based on original 01, with seated and left-lip close-up views. Illustrates intended blended rise and shaded acoustic mouth; not a dimensional or acoustic validation. Seven source CAD hashes rechecked unchanged. Full prompt retained in v6 package.


**6 December 2026 - approved shoreline CAD and trial:** User accepts v6 appearance direction. New shell-study-v3 and shoreline-trial-v1 use the exact v6 Beziers (v5 top/right/bottom unchanged), zero spacers, a smooth 1.5 mm raised left bank and 10 x 1.5 mm clear recess with 1.2 mm roof. Exported meshes are single watertight solids; original sample, v2 shell/cover/keepers are preserved. Pocket obstruction is zero, roof deficit numerical only (~0.0000037 mm3). One-micron mesh simplification is required for stable shell STL export and introduces a recorded 0.0435 mm3 distributed positive difference behind the glass; separate community-phone collision, sampled removal and checked tool poses pass 0.001 mm3 tolerance. No designed addition extends behind the glass. Offline P1S/0.4/PLA/0.10 slice estimates 1h47m20s/30.28g with exterior support and two bars. Checked air-core toolpaths contain no part/support extrusion. Actual G-code placement (128,126) differs from saved 3MF (128,128), verified against both keeper rectangles before clearance testing. Inherited bed-temperature warning remains: use actual filament profile and reslice. CAD and layer images inspected. No physical trial, acoustic or full-shell print release is claimed. See [trial instructions](hardware/river-stone/iphone-mount/shoreline-trial-v1/README.md).


**6 December 2026 - print delivery folders:** Published the current trial as a tracked `printing/shoreline-trial-v1` pack and a matching top-level workspace `3D Printing/01 - Shoreline and retainer trial` copy. SHA-256 verification confirms both copies match the engineering source files. Clear complete-plate/frame-only options and a self-contained START HERE guide replace the need to navigate the engineering docs; no geometry or slice changed.


**6 December 2026 - full prototype preparation:** At the user's direction, separate samples are skipped. Shell v3 and phone/cover/keeper geometry hashes remain unchanged. Fresh 1,024-ray wall screening gives 0.80 mm minimum sampled depth and ~1.20 mm first/fifth percentiles, with sampling limits retained. Two P1S/0.4/PLA/0.16 orientations sliced: screen face down 9h23m49s/285.34g; table base down 11h34m20s/381.26g. Selected screen face down prints the mic roof before its open recess. Cover/two keepers fit a second support-free plate, 1h47m57s/63.02g; selected total11h11m46s/348.36g. Full-shell toolpath review includes auto-arrange rotation (-179.78 deg), actual placement registration (~0.00013 mm residual), air-core exclusion with bead allowance and bed/excluded-corner bounds. No air-core obstruction found. Actual CAD/support and nearest model/support-layer views inspected. Internal/exterior supports need removal through the open underside/aperture; actual effort/surface marks remain full-prototype observations. Source/output hashes and closed volumes verified before publishing the matching repo/workspace print pack. Inherited Generic PLA bed-temperature warning remains; actual filament/plate selection and reslicing are required. No printer contacted or physical completion claimed.


**6 December 2026 - actual organic exterior rebuild:** The user rejects v1's flat front. Shell v4 replaces it with a continuous curved front and rounded shoulder surface. The same plane/normal criterion measures a 99.993% reduction in planar-front area (11,610.11 to 0.78 mm2). Body extent is approximately 222.2 x 146.8 x 105.8 mm. The binary STL reloads as one closed positive solid without post-export repair. Bulk-exterior grid/surface filtering precedes exact aperture and duct cuts; no new skin enters the checked phone-seat region. An isolated sealed crown seam is filled and a 0.001 mm hidden base cleanup removes coincident faces. Exact v6 curves, zero spacers and unchanged cover/keepers remain the baseline. Fresh phone/sample service checks pass with maximum overlap 0.000578 mm3 at the existing 0.001 mm3 tolerance. Fresh 1,024-ray wall screen: minimum sampled normal depth 1.900 mm, P1 1.999 mm, P5 2.400 mm, zero samples below 1 mm; not a proof of global minimum thickness.

The current upright P1S slice retains a microphone support blocker and has no model/support extrusion in the checked air core. First-layer registration residual is 0.02743 mm; all printing paths fit the bed and clear the excluded corner. Shell estimate 13h03m05s/423.68g; unchanged cover/keepers 1h47m58s/63.02g; total14h51m03s/486.70g. Actual mesh and support views accompany the new pack. The unmodified automatic-support attempt entered the duct and is not released. No physical print, finish, voice or thermal pass is inferred; no printer contacted. See shell-study-v4 and full-prototype-v2 for reports and hashes.


## 6 December 2026 - whole-body River Stone reconstruction

The prior v4 exterior was rejected as too boxy; its earlier mesh/clearance passes did not establish visual likeness. Oval whole-body variants were compared to the approved reference, then the complete final STL was reviewed again after engineering cuts. That review caught and removed an obsolete rectangular aperture cut and a crown breakthrough. The current body is 228.65 x 160.33 x 98.85 mm, with an offset crown, rounded sides/foot and a new oval service cover.

Fresh v5 exports reload as single watertight volumes. Full-frame and front-pocket-band containment checks pass. Community-phone contact and sampled removal/tool checks pass at 0.001 mm3 tolerance. The microphone core and its connection to the opening, battery and cable reservations are clear. A 1,024-ray wall screen finds 1.005 mm at the tapered lower service rim, 1.899 mm next, and 1.996 mm first percentile; this is not a global minimum guarantee. The 45-degree upright 0.16 mm slice fits the P1S bed/excluded corner and has no model/support extrusion in the checked microphone air core. The shell 3MF retains its support blocker.

Evidence: `hardware/river-stone/iphone-mount/shell-study-v5/`, `whole-form-v5/engineered-form-review.png`, and `full-prototype-v3/`. Current delivery: `printing/river-stone-whole-form-prototype-v3`, mirrored to workspace folder 04 with a hash manifest. Full assembly still needs physical finish/support removal, retention, voice and thermal observation. No printer or app was changed.


## 6 December 2026 - user review and original-design Claude handover

User describes the whole-body v5/prototype-v3 revision as better but still too bulky around the screen. Its offline engineering passes do not establish visual acceptance. User requests that Claude receive the original design and build from that. The handover supplies the exact approved image, a fresh-build brief, a separate index of mechanical evidence and a copyable prompt. No geometry, new fit claim or physical performance result is introduced. Source and delivered handover files are hash-matched.
