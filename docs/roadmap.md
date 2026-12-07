# Roadmap

> **7 December 2026 status:** Current priorities and acceptance are in [current-software.md](current-software.md) and [open-issues.md](open-issues.md). The dated entries below are history; later passes supersede earlier pending/failure statements.

**Live-beta follow-up — 26 September 2026:** user authorized staged live NDX testing (D036). The 8.1.0 silent beta is preserved. Work is on `codex/still-water-live-beta`; explicit live build and pairing startup are implemented, with real speech disabled. Eleven local project/distribution checks and all 31 native tests pass. Source `1fec991` passed the live-mode device archive; signed release run 36252070759 uploaded **0.1.0 (9.1.0)**. Apple processing completed; **0.1.0 (9.1.0)** is assigned to the existing Naim NDX2 Controller TestFlight group with status **Testing**. Host provisioning, phone pairing and live observations remain pending. [Trial plan](ios-live-beta.md). Bridge host and NDX address are requested; do not invent them.

**Brief B.1 testing amendment — 26 September 2026:** the completed-testing instruction authorizes the accumulated boundary, NOW, artist and Library addendum changes. Implementation is on the isolated B1 branch; preserve the primary checkout. Common x48/y24 caption anchor, unchanged phone safe area, aligned transport/mic/volume, larger touched cover, no NOW Find icon, aligned artist children, Library grids/shared thumbnail rows, settled-cover tint and 320px displayed artwork are implemented. The sole mic entry opens Find idle as the documented implementation assumption so typing remains accessible. [Amendment report](ios-b1-amendment.md). All 150 Python tests, five navigation tests and six silent fixture stages pass. First native run passed 29 tests and archive; all 50 captures were reviewed directly or matched to prior reviewed pixels. Final source `0f9ecc6` passed all 30 native tests and archive; all 50 final captures are covered by direct review or pixel-identical comparison. Gallery: `local/ios/review-b1-amendment/review.html`. Release run 36248128881 repeated all 30 native checks and signed/uploaded **0.1.0 (8.1.0)**. Apple processed the build; it is assigned to the existing Naim NDX2 Controller TestFlight group with status **Testing**. Phone acceptance of this amendment remains open. No bridge, firmware or route changes; no live commands.

**B1 visual correction — 26 September 2026:** GitHub retry succeeded. Source `5e78b5f` on `codex/still-water-b1` passed all 28 native tests and the unsigned device archive; all 46 final captures are covered by direct review or pixel-identical comparison. [Visual audit](ios-visual-audit.md); gallery `local/ios/review-b1-visual/review.html`. [Release run 36235235938](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36235235938) repeated native validation, signed and uploaded **0.1.0 (7.1.0)**; Apple processing completed; the build is assigned to the existing Naim NDX2 Controller TestFlight group and shows **Testing**. New user feedback confirms an unresolved shared header boundary: Silent Demo is at y24 on NOW and y6 on every secondary screen. NOW is the required anchor; Up next, Find states/results, Library, detail/artist and all utility screens need a coordinated header/content refactor. This is not fixed in 7.1.0. No overall left shift occurred: the centred canvas, iPhone safe area and extra 8 pt inset remain unchanged. Preserve that left exclusion zone, the working prototype and newer primary-checkout/physical-trial work.

**B1 available in TestFlight — 26 September 2026:** isolated branch `codex/still-water-b1` (D035), tested source `85628f2`. All 150 Python tests, five navigation tests, six silent TLS stages and **28 native tests** passed, including the unsigned device archive. All changed captures in the 46-image gallery were inspected. Revised NOW, Find Idle/Listening/Ready, album/artist layouts, bounded authenticated artist bio/portrait reads and default-on silence stop are implemented. [Implementation and evidence](ios-b1.md); gallery `local/ios/review-b1/review.html`. Tag `ios-preview-2026-09-26-b1` passed [the signed workflow](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36230634817); **0.1.0 (6.1.0)** is assigned to the existing internal group and Apple shows **Testing**. The release workflow repeated all 28 native checks successfully. Preserve the primary checkout, full-bleed safe area and track access/likes. Presence is excluded; live controls, physical speech and mounted-phone acceptance remain untested.


**D034 UI amendment — 25 September 2026:** **0.1.0 (5.1.0)** has been signed and uploaded; Apple processing and existing-group assignment are pending. Album and artist pages are redesigned, NOW elapsed/total time is removed, and Find uses a keyboard icon, microphone-centered ripples, progressive fixture text, Tap to search and microphone clear/restart. Presence is explicitly excluded and not queued. All **26 native tests** and the unsigned archive passed in [run 36191105906](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36191105906), source `10313a8e417b29274112af09548c5d7546707182`. Nine local project/distribution checks also passed. Gallery: `local/ios/review-amendment/review.html` (40 captures). This remains UI-only: simulated speech, fictional artist metadata and neutral portrait fallback; no live NDX or audio. Mounted-phone/user acceptance remains open.

**D033 available in TestFlight — 25 September 2026:** **0.1.0 (4.1.0)** is assigned to the existing Naim NDX2 Controller TestFlight group and Apple shows **Testing**. Source `1fddc6ac877e36c8e072acf2acba311bebd17459`, [run 36186308393](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36186308393), passed all **25 native tests**, unsigned archive and signed upload. NOW has a larger icon-only heart, warm ivory outlined/filled states, Find and Library icons, and one Find entry. Find opens idle voice input with explicit recording and secondary typing; both search paths share Results. Still artwork is about 9% larger, with metadata shifted right. The safe-area layout and locked orientation remain. Gallery: `local/ios/review-find/review.html` (36 captures). This remains a silent fixture preview; mounted-phone/user acceptance is open.

**D032 safe-area update available — 25 September 2026:** internal TestFlight **0.1.0 (3.1.0)** is assigned to the existing Naim NDX2 Controller TestFlight group and Apple shows **Testing**. Source `6f0b9afa49da5e6953c17664bdc5987e312a9524`, [run 36178335036](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36178335036), passed all 23 native tests and archive/sign/upload checks. The background fills the screen, content respects the system safe area plus an 8 pt inactive inset in the existing locked orientation, Like is compact beside the album, and secondary screens have one plain Back control. Other review suggestions were not adopted. Gallery: `local/ios/review-safe-area/review.html`. Mounted-phone/user acceptance remains open; this is still a silent preview.

**D032 remediation available in TestFlight — 25 September 2026:** version **0.1.0 (2.1.0)** was signed and uploaded from `dbd5c379c0c57e58bdab6a360a01e214f80d65bd` in [run 36174233828](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36174233828). All **23 native tests** passed, none failed or skipped; unsigned device archive and signed internal export succeeded. The phone-fit layout, larger type/transport, volume icons, exact artist/album navigation, track likes, album library controls, artist follow controls and row-specific membership actions are implemented. Fixture Library reflects per-item additions/removals. Apple processing completed; the build is assigned to **Naim NDX2 Controller TestFlight** and shows **Testing**. The existing tester can update through TestFlight; group distribution remains manual. Read [the parity checklist](ios-remediation.md). Physical readability and user acceptance of this replacement remain open; it is still a silent fixture preview.

**Internal TestFlight ready — 25 September 2026:** version **0.1.0 (1.2.0)** was signed and uploaded from `eb72f22fe764f91687e16bff5f4a74714ba56102` in [run 36166397352, attempt 2](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36166397352). All 19 native tests passed. Apple processed the build and reports **Ready to Test**. The user-created internal group **Naim NDX2 Controller TestFlight** contains this build and only the explicitly approved tester, whose status is **Invited**. Build distribution is **Manual for Xcode Builds**. Phone installation and hands-on acceptance remain unverified. This is the compile-time silent fixture preview; live bridge, playback and speech remain disabled. This checkpoint supersedes older pending-signing/upload statements below.

**Software follow-up — Brief B / D031, 25 September 2026:** native SwiftUI source and an unsigned private GitHub Mac-runner workflow are implemented. The user authorized the cloud build from Windows. [Cloud instructions](ios-cloud-build.md) and [implementation report](ios-still-water.md) track native evidence separately from the parallel mounting work.

- [x] Create the app, fixture codec/lifecycle tests, native snapshot gate and keyboard UI tests.
- [x] Push a separate build branch based on the newer mounting commits; keep the original dirty checkout.
- [x] Native compilation and 17 simulator tests pass at `5c211f7`; inspect all 23 states plus three interaction captures ([run](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36130364216)).
- [x] Prepare a Windows gallery with unchanged native PNGs, reference comparisons and exact build/artifact identity.
- [ ] Complete user review of the native design; retain known keyboard, OS-chrome and native-control differences.
- [x] Prepare the silent internal TestFlight workflow, app icon, privacy manifest and signed-archive checks; Apple account configuration is pending.
- [x] Pass 19 native tests and unsigned iOS device archive validation under Xcode 26.3 ([run](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36134704504)); inspect changed captures.
- [x] Revalidate the registered bundle identity: 19 native tests and unsigned archive passed ([run](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36152860230)); configure the GitHub environment and app-identity variables.
- [x] Verify the Apple team and register `com.ndx2.controller` plus the NDX2 Controller iOS app record; keep Still Water as the phone display name.
- [x] Configure and verify protected certificate, exact-app profile and Developer-role upload key in the private GitHub environment.
- [x] Upload the signed internal preview and verify Apple processing. Banking details remain outside this non-commercial trial.
- [ ] Install the preview on the selected phone and complete user/device evaluation; live bridge and speech require a later trial.

> **Current scope — 25 September 2026, D030:** iPhone 11 + selected UGREEN 20,000mAh PD20W bank. Agree rear-loaded mounting and masked screen/stone interface, confirm exact bank SKU, then validate a physical aperture/cradle sample. Waveshare CAD, fit-coupon printing and display bring-up are parked fallback. Older scope/selection statements below are historical.

- [x] Preserve and mark Waveshare mechanical/slicing work as fallback.
- [x] Record iPhone/bank selection and publish [mounting proposal](hardware/river-stone/iphone-mount/README.md).
- [x] Prepare iPhone front/section/underside layout, working UGREEN bay, acoustic reservations and a 1:1 paper aperture template. Plane/box clearance checked; no fitted shell or acoustic proof.
- [ ] Agree aperture/interface details and verify physical mask, touch, sensors and voice.
- [ ] Confirm bank variant, phone/plug/camera measurements and fresh internal layout.

> **Current scope — 23 September 2026, Brief A/A.1:** Bridge additions are validated; screen selection is open and neither UI is authorized for implementation. D029 records this bounded revised-direction scope; D028 remains the design pause. Older display/visual-selection statements below are history.

> **Historical closeout — before Brief A:** Design work was paused at the user's request. The working prototype is retained, but its visual direction is not accepted. Earlier approval/gate/next-step statements below are historical and do not authorize further design work. Read [the chat closeout](chat-closeout-2026-09-23.md) and D028; resume only under the user's revised direction.

## M0 — Concept and native playback feasibility

- [x] Agree compact form, battery operation, weight and bespoke UI direction.
- [x] Record native Naim TIDAL as a hard constraint.
- [x] Reach the actual NDX 2 and browse native TIDAL content.
- [x] Launch one native track and observe playback.
- [x] Establish a local repository and evidence record.

## M1 — Software feasibility (closed, 20 September 2026)

- [x] Verify public catalogue search and pagination using the project's own TIDAL app (artists, tracks, albums and playlists).
- [x] Verify search-result IDs through native Naim browse and playback on the home network (Teardrop through the UI).
- [x] Retrieve artwork with bounded caching and no credential leakage (native TIDAL JPEG).
- [x] Launch albums and playlists using native Naim semantics.
- [x] Verify queue listing, add/remove/reorder and next/previous behaviour.
- [x] Identify System Automation commands and audibly verify volume down/up; add bounded UI controls.
- [x] Verify high-resolution playback where the service and recording support it (24-bit/44.1 kHz observed).

Automatic track advancement and a new controller connection during playback passed. Audible gaplessness, app concurrency and actual network outage recovery remain open. Switching the Naim app from High to Max changed the native API setting to losslessHd and enabled 24-bit playback through the same native command. Higher sample rates remain untested.
- [x] Build the first 800 × 480 computer-side UI and check demo search, selection, transport and queue interactions.
- [x] Verify search → select → native play → now playing through the UI on the home network.
- [x] Add AI discovery/refinement and verify suggestion → live TIDAL search → native artist browsing.
- [x] Validate browser microphone capture and transcription (user confirmed correct transcript).
- [x] Connect cached native artwork to the UI and verify live Now Playing display.
- [x] Implement TIDAL collection hearts, album saves, artist/playlist saves and OAuth account connection; verify all four save/remove round trips live.
- [x] Provide Back from discovery, nested browsing and main sections with restored browsing context.
- [x] Add save/unsave hearts directly to album search results.
- [x] Add direct Now Playing album/artist shortcuts and related links on track/album details.

**Closeout:** the user accepted software feasibility as achieved. The essential control path has live evidence and native playback is preserved. This is not production readiness or full feature parity. Unfinished UI and reliability work is carried forward below; no failed or untested item is marked proven. Frozen reference: `software-feasibility-v1`; see [handover](milestone-handover.md).

## M2 — Detailed design, deployment and hardware proof (started)

- [x] Audit frozen reference and publish [phase plan](detailed-design-plan.md) with deliverables, dependencies and acceptance gates.
- [x] Resolve display choice: Waveshare selected, Android ruled out (D017, 21 September 2026).
- [x] Reconcile detailed-design records with published main; retain D015 for dedicated display and use D018 for the provisional bridge partition.
- [x] Implement the initial hardware-independent M2 workstream: development-host bridge, fixture-backed v1 contract, protected authentication/recovery tests, desktop HTTPS slice and native LVGL/build foundation. See [deliverables and evidence limits](m2-software.md).
- [x] Compile shared SDL/LVGL and ESP32 fixture targets with pinned tools; exercise actual LVGL pixels over authenticated TLS and add the bounded ESP32 HTTPS worker.
- [ ] Validate protected ESP32 provisioning and network transport on hardware; perform physical display/touch acceptance. Physical and host deployment gates remain open.
- [ ] Confirm HW-001/measurement inventory, obtain purchasing approval if required, then execute HP-01.
- [ ] Deferred B01: album-save visibility differs in laptop browser versus Codex preview; cause undocumented. Investigate only when relevant; no caching assumption or speculative fix.

- [x] Implement protected development-host credentials and synthetic persistent-authorization/rotation tests.
- [ ] Select deployment host after inventory and complete trusted OAuth administration, callback registration and long-running sign-in validation.
- [ ] Validate gapless transitions, native app coexistence and disconnect/reconnect recovery.
- [ ] Define interaction flows and touch targets on the actual 4.3-inch display.
- [x] Complete desktop visual design review: user approved the [UI baseline](ui-review/approval.md) on 22 September 2026.
- [x] Implement the approved core layouts/interactions in shared LVGL and exercise silent end-to-end slices; see [parity and remaining integration](m2-ui-parity.md).
- [x] Implement authenticated bounded artwork previews in shared LVGL with silent fixtures.
- [x] Persist local display preferences with native restart and storage-failure tests.
- [ ] Validate live artwork/quality, production provisioning and physical preference/touch behavior.
- [ ] Carry forward queue-edit controls and playlist creation/editing, shuffle/repeat/seek UI; prioritize only when required by the detailed design.

- [x] Record hardware baseline and BOM ([hardware](hardware/README.md)); Waveshare selected (D017), hardware proof pending.
- [ ] Validate the selected Waveshare display/touch hardware.
- [ ] Demonstrate browse/search input and now-playing on the preferred LCD; evaluate e-paper fallback only if needed.
- [ ] Measure full-board sleep, connected idle, browsing and refresh consumption.
- [ ] Implement wake/reconnect and stale-state handling.
- [ ] Validate provisional bridge partition (D018), select host after Pi inventory and implement Waveshare embedded UI.
- [ ] Resolve onboard versus external power path, then select the large base battery and charging electronics from measured load and packaging.
- [ ] Resolve wiring, charging access, low-battery handling and service isolation; track open choices in the hardware research register.

**Exit criterion:** usable interaction, reliable wake and a measured energy budget supporting the agreed usage profile. Confirm the desired daily interaction time and listening hours before promising runtime.

## M3 — Physical prototype

- [x] Select original River Stone as stationary table enclosure and record dimensioned packaging study ([layout](hardware/river-stone/README.md)).
- [x] Create the first River Stone shell/cover solids and check conservative display insertion and component-envelope collisions ([study](hardware/river-stone/shell-v1/README.md)).
- [x] Model provisional removable screen retainers and fit coupons; check meshes, insertion and sampled wall/overhang geometry ([v2 study](hardware/river-stone/shell-v2/README.md)).
- [x] Reinforce rim/crown and cover-boss junctions; add a valid screen-edge bevel and rerun geometry/mesh checks ([v3 study](hardware/river-stone/shell-v3/README.md)).
- [ ] Refine the exterior and verify minimum wall thickness, screen retention, connectors, antenna, microphone, print supports and physical fit before releasing a build.

- [ ] Finalize dimensions around measured components.
- [x] Slice small mounting coupons and compare supported shell orientations on the P1S baseline ([slicing study](hardware/river-stone/slice-v1/README.md)); actual material/plate and physical checks remain pending.
- [ ] Print fit prototype; evaluate tilt, weight, touch stability and screen protection.
- [ ] Integrate serviceable battery and charging access.
- [ ] Iterate finish and assembly.

## M4 — Daily-use validation

- [ ] Repeated reconnects, Wi-Fi outages and service authentication renewal.
- [ ] Sustained album playback and interaction from multiple controllers.
- [ ] Real battery-life trial and charging behaviour.
- [ ] Build/assembly documentation and reproducible firmware process.
- [ ] Evaluate additional native music sources.

## Current continuation — 22 September 2026

Desktop UI design is approved (D020). [M2 closeout](m2-closeout.md) records delivered software, prior validation and remaining gates; [the continuation prompt](continuation-prompt.md) starts the approved shared-LVGL implementation. The subsequent [native port](m2-ui-parity.md) implements the core layouts, Settings/detail navigation and immediate-record Stop & search, with integration limits recorded explicitly. This checkpoint does not close HP-01 or physical P3/P4/P5.


## Shared approved UI implementation — 22 September 2026

The approved direction is now implemented as native C/LVGL slices: Playing layout and controls, filtered search, nested details and membership, collection/queue reads, immediate-record voice search and Settings. See the [parity inventory and actual evidence](m2-ui-parity.md) for implemented behavior and remaining integration gaps. Desktop evidence: 72 Python tests, five JavaScript tests, two CTests, five-stage TLS demo and expanded native LVGL/TLS smoke passed. HP-01 and physical P3/P4/P5 remain open; the hardware-arrival checklist is unchanged.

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

## User trial: visible Next/Previous feedback

Next/Previous had the same silent-fixture gap: commands were logged without changing track data. Both fixtures now use a three-track sequence with distinct titles/references, wrapping in either direction and resetting position to zero. Queue/current-item/detail identity stays consistent. Skipping preserves paused state; explicit Play starts the selected fixture playback state. The icons for Next/Previous intentionally stay fixed; changed metadata is their feedback. Native pointer smoke now covers pause/resume, next, previous and wrapping with one request per tap. Live Naim adapters and D011 are unchanged; this is silent simulation, not live transport validation.

## Native visual polish - 23 September 2026

[Visual-polish scope, screenshots and validation](m2-visual-polish.md) records a shared LVGL refinement of D020: consistent outline icons, clearer typography, quieter status, cohesive palettes/navigation, structured lists/settings and rounded artwork. Approved layout, hit areas and playback/recovery constraints remain. Five CTests, both builds, native TLS screen/artwork smoke, transport checks, preferences restart and recovery fault checks passed; an intermittent library-state smoke timeout passed on unchanged rerun and remains recorded. ESP32 image: `0x98210`, 41% free. Native photographic artwork quality and physical acceptance remain open.

## Object-led native design - 23 September 2026

The user clarified that the approved screens were rough prototypes and authorized expert iteration for the coffee-table ornament outcome (D027). [Design gate and evidence](m2-object-design.md) records three native iterations: 280 px artwork, quieter chrome/navigation, stronger Play/Pause emphasis, bounded long titles and larger browse text. The 13-state desktop composition gate passes; photographic artwork resolution, physical readability/touch/power and user acceptance remain separate. Six CTests, 128 Python tests, native TLS/transport/preferences/recovery checks and both builds passed; ESP32 `0x98810`, 40% free. Original demo sleeves are fixture-only and never conceal missing real covers.


## Still Water Brief A — 23 September 2026

- [x] Authenticated artwork sizes 1–320, chunked under the existing 32-KiB response and four-entry pixel-cache bounds; default 80 × 80 remains compatible.
- [x] Strictly validated, volatile last battery report; read-only `charge?` with 35–75% window and no at age >= one hour.
- [x] Silent fixtures, TLS authentication/revocation and bounded concurrency coverage; no additional HTTP/static route.
- [x] Fresh validation: 136 Python tests, five JavaScript navigation tests and all six stages of `python tools/m2_demo.py` passed. Tests use synthetic adapters/localhost only.
- [ ] Screen selection and subsequent UI brief. No firmware, UI, physical charging or live NDX operation in this slice.
- [ ] Deployment-host peak memory/throughput profiling, physical power and on-table acceptance remain open.

Preserved `docs/still-water/` byte-for-byte as supplied. Its iPhone-selection assertions and draft D028 conflict with this task's explicit open screen selection and the existing D028; D029 records precedence, without rewriting those source materials. The on-table trial must use a private artifact link or an external throwaway static server, never a new bridge route. Existing envelope concurrency/provider limits are preserved; no per-second bridge limiter existed or is claimed. See [contract](controller-contract-v1.md#still-water-brief-a-extension--23-september-2026) and [evidence](evidence.md).


### Brief A.1 follow-up — D029 amendment

`charge?` now reports `reason: "window"` for all fresh yes/no decisions, `"stale"` for expired reports and `"none"` for no report since boot. Stale and none remain no. Fresh validation: 137 Python tests, five JavaScript navigation tests and all six silent TLS demo stages passed. Boundary tests distinguish window/no from stale/no at exactly one hour, verify invalid reports cannot refresh expiry and confirm restart returns none. Brief A/A.1 and the unchanged 39-file Still Water source package form one coherent repository checkpoint. No new decision ID, UI, firmware, route or live-device operation.


**Live pairing diagnostic follow-up:** Windows authenticated live reads succeeded; physical iPhone pairing remains blocked. Stage-specific, secret-free enrollment diagnostics are prepared on the live-beta branch; native validation/distribution pending. Browser reachability is confirmed and does not prove app enrollment. No live mutations. See [trial report](ios-live-beta.md).


**Pairing diagnostic beta uploaded — 26 September 2026:** source `f0dba3e` (including diagnostics commit `d43a7d1`), tag `ios-preview-live-2026-09-26-pairing-v3`, passed all **32 native tests**, the unsigned device archive, signing and upload in [run 36264297307](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36264297307). The uploaded live build is **0.1.0 (11.1.0)**. The separate branch validation run 36264296786 also passed; artifact 10913830393 SHA-256 `bb416fe9cd69ec5ce3b0901e4df4de941505ae8bb6e5ffe0efcb40b0a799b749` was verified and the revised pairing capture inspected. Eleven local project/distribution checks passed, followed by four passing project checks after the local-network declaration. The earlier diagnostic-only release was cancelled before upload.

Apple processing and existing-group assignment await restored browser sign-in; the existing API key returned HTTP 403 for build reads. Do not claim the diagnostic beta is available in TestFlight yet. Physical pairing remains unresolved: the next attempt should expose a safe stage-specific error if the local-network declaration does not resolve it. No playback, volume or collection mutations.


**Diagnostic beta available — 26 September 2026:** Apple processed **0.1.0 (11.1.0)**, build `6fbc4f31-7ba4-48e1-a522-40668aa021e2`. After the user restored sign-in, it was assigned to the existing **Naim NDX2 Controller TestFlight** internal group and the page verified **Testing**. No tester or permission expansion. This supersedes the pending-processing/group-assignment note above. Phone update and pairing outcome remain pending; request the exact new Setup status if enrollment fails.


**TLS pairing investigation — 27 September 2026:** physical pairing still fails before the pairing request reaches the bridge. The corrected private CA/leaf passes strict desktop validation, but that is not physical iOS acceptance. Add bounded, secret-free URL/Security numeric diagnostics and native URLSession tests against ephemeral loopback-only TLS peers (valid imported CA, unrelated anchor, wrong hostname). The fixture never contacts an NDX or changes an enrollment. Eleven local project/distribution checks pass; native compilation and the new TLS tests are pending. Trust policy, exclusive anchors, hostname/date validation and authenticated routes remain enforced. No live mutations.


**Native TLS reproduction — 27 September 2026:** the new iOS 26 native URLSession test at `f5eebcb` reproduced the failure with a valid synthetic CA/leaf: URL -1202, `trust callback not reached`. Both negative cases likewise failed before the custom verifier. This is direct evidence of a missing authentication callback in the async request path, not proof of the physical phone's complete cause. `5391726` passes the pinned verifier explicitly to `bytes(for:delegate:)` and routes task/session challenges through the same exclusive-anchor, hostname-validating evaluator. Numeric diagnostics remain secret-free. Tag `ios-preview-live-2026-09-27-tls-task` starts the internal release workflow; iOS 18 full regression and iOS 26 trust tests must both pass before upload. No acceptance or phone fix claimed yet. The duplicate branch run was cancelled to avoid redundant validation.


**TLS fix validated and uploaded — 27 September 2026:** source `5391726`, tag `ios-preview-live-2026-09-27-tls-task`, passed all **36 native regression tests** on iOS 18.6, the unsigned device archive, and **four native TLS tests on iOS 26.2** in [run 36309465696](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36309465696). The new tests reproduce the pre-fix missing trust callback and now prove acceptance of a valid synthetic imported CA plus rejection of an unrelated anchor and a wrong hostname. Task and session challenges share the unchanged exclusive-anchor/SSL policy; no arbitrary trust or transport exception was added. Eleven local iOS project/distribution checks and a loopback-fixture smoke test also pass. Signed upload of **0.1.0 (12.1.0)** succeeded in job 108593465390. Apple processing and existing-group assignment await restored browser sign-in; do not yet claim phone availability or physical pairing success. The user reports iOS 26.7; exact-version physical acceptance remains required. Windows bridge stays read-only; no NDX mutations.


**TLS-fix beta available — 27 September 2026:** Apple processed **0.1.0 (12.1.0)**, build `c677d11b-745c-4f41-8288-0fab577d0e1c`. After restored sign-in, it was assigned to the existing **Naim NDX2 Controller TestFlight** group and verified **Testing**. This supersedes the pending-processing/assignment note. No tester or permission expansion. Phone installation and physical pairing acceptance remain pending; reuse the corrected v2 trust file after clearing the failed local enrollment only when the bridge confirms no phone enrollment. No NDX mutations.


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


**Integrated collection read gate — 28 September 2026:** the private bridge now loads the Windows-protected read-only TIDAL account and allows existing authenticated collection/search reads. Exact relationships use a dedicated single background worker (no pending queue), 32-entry/60-second cache and 10-second failure backoff. Saved-state polling never scans My Collection; fresh unverified membership stays unknown. Refresh-token changes persist with Windows protection. Native Naim totalCount was observed as a string; normalized it before pagination, fixing a reproduced authenticated browse rejection. The isolated authenticated read test returned 12 albums with next_offset 12, a resolved native album, available JPEG artwork, connected account and exact current artist/album links. Measured collection 194 ms, native browse 757 ms, cold cover 598 ms and warm snapshot 100 ms. These are host measurements, not phone acceptance. Existing enrollment/trust and pause/resume-only write gate remain; no assistant-issued NDX or collection writes. New TestFlight preparation follows regression validation.


**Integrated beta release started — 28 September 2026:** `b7b1742` is committed/pushed; all 165 Python tests, five navigation tests and six silent TLS fixture stages pass. Nine private pairing/gate tests pass. The running bridge loaded the corrected count normalization and passed authenticated startup reads with original trust/enrollment preserved. Separate live reads verify both exact current Artist and Album destinations, and two distinct 20-album provider pages. Internal release tag `ios-preview-live-2026-09-28-integrated` started [run36445069246](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36445069246). Validation/upload and Apple availability remain pending; installed build15.1.0 does not yet contain the compressed-artwork/render-cache client changes. Do not re-pair or claim physical performance/control acceptance.


**Integrated beta available — 28 September 2026:** Apple processed 0.1.0(16.2.0), build30f4b246-d494-4b61-be3c-99a2b466bb8d. Assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. No added testers or permissions. Update over the paired app; preserve v2 trust/enrollment. Physical checks remain: collection pages, exact Artist/Album links, cover reuse across NOW/Up Next and user-initiated pause/resume. No assistant-issued playback mutation.


**28 September grid-cache and Play follow-up:** user reports grids reloading on Back and no way to start an album/track. Confirmed that loadQueueArtwork discarded all other-page entries, and the private trial still rejected Play. Implemented bounded cross-page retention (24 item entries, original expiry), missing-visible-first loading, short sequential scheduling and cancellation-safe failure backoff. Added navigation-reuse/cache-bound and observed Play-label tests; native validation pending. Detail Play shows Starting, Playing only for a fresh matching player observation, and Check player for unknown outcome. The prepared private trial option would enable only explicit native album/track Play; playlists, skip, amplifier and collection writes remain blocked. Automatic approval review rejected activating this queue-replacing write category under the earlier pause/resume scope. Explicit user approval is pending; the running bridge remains unchanged. Naim re-resolution and durable no-replay remain enforced. No assistant-issued playback command.


**Album/track Play explicitly approved and enabled — 28 September 2026:** user answered yes to enabling queue-replacing native album/track Play. Restarted the verified private bridge with --play-trial plus pause/resume; authenticated startup snapshot and queue checks passed, reporting stopped. Existing trust/enrollment retained. Other write categories remain blocked. No assistant-issued playback command; next is one user Play tap and authoritative readback. Grid-cache/Play-feedback source6c3a812 is validating in run36450830904; those client fixes are not yet in TestFlight.


**Next-build issue — 10 October 2026: pairing address retention.** User reports that the app does not retain the bridge address. Investigate restoring the saved paired origin into the Pairing address field when reopening the screen and after app restart; preserve the existing trust binding and enrollment. Verify saved-pairing, trust-replacement and unpaired states. Backlog only: no implementation or new build requested by this report.


**10 October physical acceptance results — beta remains failed:** user passes Now Playing and app restart/reconnection. Pause/resume fails: delayed button state and resuming starts the wrong track. Up Next track tap does nothing; user expects selected queue-track playback. Artist/track navigation works, but detail Play does nothing. Library loads partially, but covers repeatedly reload/resync slowly across navigation and track Play does nothing. User also reports "Tracks show library?"; precise label/content issue awaits clarification. Prior grid-cache/Play-feedback fixes are not yet distributed; do not claim them accepted. Priorities: wrong-track resume and ineffective explicit Play first, selected Up Next playback, artwork retention/performance, then Library Tracks semantics. Existing bridge log shows pause/resume submitted but no logged successful explicit Play; submission is not proof of correct playback, and lack of a successful Play log does not locate the failure. No assistant-issued NDX commands. Preserve new pairing. Next build also includes the previously queued bridge-address retention issue.


**10 October Library-label clarification:** supplied phone photo shows the album detail action beside Play labelled "Library ?"; this is not a Tracks-tab content/title report. Source uses that label for unknown membership or an uncertain library-save action. The screenshot alone does not distinguish those states. Queue a clear unavailable/unknown saved-status presentation, distinct from a pending/uncertain write, and avoid implying an enabled library edit during the read-only collection trial. Preserve unknown state rather than inventing membership.


**October corrective sprint in progress (D039):** corrected pending grid-cache metadata re-registration regression exposed by two failing native tests; retained bounded cross-page artwork reuse. Added fresh-state preflight and expected-track/state guard for pause/resume, selected native queue-item Play with no replay, definite pre-dispatch resolution rejection, detail command feedback, restored saved origin on Pairing entry and trust error diagnostics. Unknown album saved status is plain unavailable text. 168 offline Python tests, five navigation tests and all six silent fixture stages pass. Native validation, running-bridge update and TestFlight distribution remain pending; the reported wrong-track behavior is not yet physically verified fixed. No assistant-issued NDX writes.


**11 October native corrective verification:** source caa6c8f passed all 55 iOS 18.6 tests (50 unit/snapshot and five UI) and the unsigned device archive in run38169883382. The real-screen UI test exercised Pause/Resume, selected Up Next playback, navigation to a track and explicit Play; its final capture shows the chosen track Playing. Reviewed native NOW/full-phone, Up Next with titles, Library albums and detail captures; palette treatment and safe perimeter remain. The overall run did not upload because its separate modern-TLS fixture setup missed the deadline. Replacement source e63a51e in run38170416443 changes only bounded CI startup and documentation; final TLS validation/upload are pending. Private Windows bridge is running corrected code with existing v3 trust and new phone enrollment preserved, explicit native Play/pause/resume trial only. No assistant-issued playback/volume writes. Physical acceptance remains open.


**11 October corrective build uploaded:** release source e63a51e, tag ios-preview-live-2026-10-11-recovery-2, passed all 55 iOS 18.6 native tests, four iOS 26.2 TLS tests and device archive validation in https://github.com/LeweeLewee/NDX2-Controller/actions/runs/38170416443. Signed upload job114564717212 succeeded for 0.1.0(18.1.0). Apple shows Processing (build f7e837e1-170e-4b66-861c-0532a5a2b162); existing-group assignment and physical acceptance remain pending. App source is identical to the visually reviewed caa6c8f captures.


**11 October corrective beta available:** Apple processed 0.1.0(18.1.0), build f7e837e1-170e-4b66-861c-0532a5a2b162. Assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. No added testers or permissions. Install over the current paired app; do not import trust or pair again. Physical acceptance order: pause then resume the same track; tap a different Up Next track and verify actual sound/title; choose an album/track and Play; return from detail to Library/Artists and check warm cover reuse; restart and check saved bridge origin. Record actual delay and any error, and do not repeatedly tap an uncertain action. Native/offline success is not physical acceptance.


**24 October defect sprint:** user accepts Up Next selection and Album Play on build18.1.0; rejects Pause and Library cover reuse. Next/Previous remain blocked by the private trial. Also requests readable Playing state and album names beneath Artist covers. Host log contains submitted Play requests but no transport request; a read-only native status reports playing. This does not prove why the phone suppressed Pause. Fixed a reproducible client path that marked a reserved, undispatched preflight as uncertain during navigation, and made actual uncertain-command recovery reachable from NOW without replay. Live trial skip/volume controls are explicitly disabled. Album track rows no longer fetch invisible covers and evict the bounded Library cache. Valid completed artwork survives brief player freshness/read failures only to its original artwork deadline; security/boot/session invalidation still clears it. Playing uses a legible ink outline state; artist cover labels use sans15 at70%, with tabs/covers shifted up32 units. Offline/native validation and phone acceptance pending. No assistant-issued playback/volume commands.


**24 October final native visual gate:** source 2b3e2d2 passed all 60 iPhone 11 / iOS 18.6 tests, including five UI tests, with zero skips/failures, and its device archive gate. Reviewed the final native Playing capture: text now retains full ink contrast while disabled. Final review gallery is ignored `local/ios/review-2026-10-24-final/`. The separate iOS 26.2 trust test timed out on its synthetic loopback peer; the same-source branch trust job passed. Retrying only failed jobs on unchanged source as run40116857111 attempt2; security checks are not weakened. Signing/upload and phone acceptance remain pending.


**24 October beta uploaded:** run40116857111 attempt2 passed the retained 60 native tests, all four modern TLS checks and signed archive/upload. Source 2b3e2d2, tag `ios-preview-live-2026-10-24-defects-4`, uploaded as 0.1.0(22.2.0). Apple shows Processing; existing internal group assignment and physical acceptance are still pending. No assistant-issued NDX playback or volume mutations.


**24 October defect beta available:** Apple build `54997ffd-a1e8-4738-83bd-01095a2835bd`, version0.1.0(22.2.0), is assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. Release source2b3e2d2, tag `ios-preview-live-2026-10-24-defects-4`; run40116857111 attempt2 passed all native/TLS gates and signed upload. No new testers or expanded permissions. Install over the currently paired app; do not re-import trust or pair again. Retest Pause then resume the same track, warm Library return, readable Playing state and Artist album captions; regress Up Next selection and Album Play. Skip/amplifier remain intentionally disabled by the current private trial. Physical Pause/cache acceptance is still open.


**24 October build22.2.0 phone retest:** user confirms Play after explicit uncertain-command acknowledgement and Pause/resume now work. Library/artwork FAIL: leaving and returning produces unavailable artwork for about30 seconds; Library loses albums and remains loading, eventually loads, then loses artwork again. Do not claim cache acceptance. Source inspection finds busy artwork reads wrongly entered the30-second missing-cover backoff and read invalidation could bypass the page-task defer, leaving loading true. Follow-up clears loading with an explicit retry error, skips busy/active page loads before artwork scheduling, uses a bounded2-second transient retry, and avoids loading the NOW cover while browsing Library. Genuine absent metadata retains30-second backoff; all original artwork deadlines and security invalidation remain. Three regression tests added; native validation pending. Simultaneous expiry versus connection recovery is not yet proven as the cause of the repeated cover loss. No assistant-issued NDX writes.


**25 October physical retest correction:** user confirms Pause passes but Resume on NOW fails. This supersedes the earlier broad pause/resume pass; album/track Play is not newly reported failed. Album artwork reloads on opening; Tracks, Artists and Playlists initially display artwork, then lose it and reload. Library/artwork acceptance remains failed across all sections. Follow-up source4cad42b has not been released: run40120947338 passed modern TLS and five UI tests but failed `testFailedLibraryReadEndsLoadingAndCanRetry` at line286 (combined loading/error/items assertions); diagnose before distribution. No automatic uncertainty acknowledgement, replay, re-pairing or assistant-issued playback commands.


**25 October follow-up diagnosis:** user clarifies NOW Resume stays as Play. The existing private bridge log contains repeated submitted resume requests, but lacks per-attempt timestamps and does not prove audible resumption or correlate a particular phone tap. Do not substitute selected-track Play or retry automatically. The failed Library recovery test used an unseeded, intentionally empty collection; seed saved albums and separate the three recovery assertions without weakening them. Native validation of this test correction remains pending. Grid artwork renewal currently begins only five seconds before the original 60-second expiry on a serial read lane; this is a performance risk, not yet a proven explanation of every reported disappearance. No production behavior or trust policy changed in this follow-up.


**25 October resume and artwork correction:** a user-initiated Pause was observed as native state3, canResume1 and restrictResume0. Following the user's Resume tap, native state, title and position remained unchanged despite submission. Map the controller Resume intent to `/nowplaying?cmd=play`, never catalogue Play, queue selection or a toggle; preserve expected-track/state preflight and no retry. Published first-hand protocol observations also identify this native command (https://community.naimaudio.com/t/turning-mu-so-on-and-off-with-apple-shortcuts/34262). Physical verification of the corrected mapping is pending. Artwork now begins authenticated source revalidation20 seconds before expiry, reuses valid grid previews immediately in detail, and retains one bounded Library page per section for60 seconds. Original image expiry and security/session clearing remain; no stale images or larger image caches. Tests cover current-player Resume routing/no retry, early renewal retaining old valid pixels while awaiting the response, warm page reuse/expiry/security clearing and immediate grid-to-detail reuse. 170 Python tests and five navigation tests pass; native validation and release pending. No assistant-issued audible commands.


**25 October physical Resume PASS:** after restarting the private bridge with sourcef981a00, the user tapped Resume once and confirmed the same track resumed. Read-only NDX verification changed from state3/position107847 to state2/position137183 with the same title and album. The assistant issued no playback command. Existing phone enrollment/trust is retained. All six silent fixture-demo stages also pass. Native release run40206262462 is validating sourcef981a009282102eda5f77c474a9e50f4769535e5, tag ios-preview-live-2026-10-25-resume-cache; artwork phone acceptance remains pending the new build.


**25 October release validation/upload:** sourcef981a00 passed all65 native tests (60 unit/snapshot plus5 UI), zero failures/skips, four modern TLS tests and unsigned device archive. Reviewed actual Library albums and Playing album captures; palette/layout retained. Release run40206262462 signed upload job121210453086 succeeded. Existing-group assignment awaits renewed Apple browser sign-in; not yet claim available. Phone Resume already passed against the updated Windows bridge; artwork phone acceptance remains pending.


**25 October distribution handover:** exact uploaded build is0.1.0(23.1.0). Apple browser session expired and sign-in is stuck loading; existing protected API credential also returns403 for build reads. User sign-in is requested. Group assignment/Testing status remains unverified, so do not claim availability. Resume physically passes on the updated running bridge. Artwork code passed all65 native tests but needs phone acceptance after23.1.0 is assigned. Existing tester/group/pairing unchanged.


**25 October beta23.1.0 available:** after renewed Apple sign-in, build1e3171bf-6c3a-4ae8-a4bd-e34ceea630ec was assigned to the existing Naim NDX2 Controller TestFlight internal group and visibly verified Testing. Sourcef981a00; release run40206262462 passed65 native tests, four modern TLS checks and signed upload. No new testers, permissions or pairing changes. Update over the paired app. Retest Library Albums/Tracks/Artists/Playlists round trips and leave covers visible for at least90 seconds to exercise renewal; verify detail cover reuse and regress same-track Pause/Resume. Resume already passed physically against the corrected bridge; artwork phone acceptance remains open.


**25 October beta23.1.0 retest:** user confirms Pause/Resume PASS and artwork stable when remaining on Albums, but artwork reloads across Album/Track/Artist navigation. Confirmed design limitations: grid cache counted24 item aliases rather than unique images, palette cache held only12 renders, and only visible covers renewed. Follow-up bounds client storage at64 unique320 RGB565 images (12.5MiB pixel data),128 aliases and64 palette renders (25MiB pixel data), plus the existing four-preview recent cache. Renew exact shared aliases together, preserve render identity when authenticated pixels are unchanged, retain resolved cover references in cached pages, and maintain already-viewed catalogue covers while foreground artwork is satisfied. Original expiry, authentication, security clearing, serialized reads and command priority remain; bridge cache/routes/firmware/playback unchanged. Tests cover36 distinct covers across three sections, independent unique-image/alias limits, stable identity on renewal and off-screen renewal without fetching unseen pages. Native validation pending. User-requested unseen-cover prefetch is queued after navigation reuse passes physical acceptance; no prefetch implementation claimed.


**Queued after navigation-cache acceptance — first-visit prefetch:** warm a small, bounded set of likely Library covers only after an authenticated connection and foreground reads settle. Foreground artwork/player reads and user commands must preempt it. Reuse unique-image storage; retain original authenticated expiry, provider consent and existing rate limits. Do not eagerly scan the full collection or fetch audio. Validate first-entry readiness separately from return-navigation reuse and record idle request/memory costs. Not implemented in the navigation-cache build.


**25 October navigation-cache beta25.1.0 available:** source72491c4b5d145f7df5e141fea8aba45879c2f48c, tag `ios-preview-live-2026-10-25-navigation-cache-2`, passed all68 iPhone11/iOS18.6 tests (63 unit/snapshot plus5 UI), zero failures/skips, all four iOS26.2 TLS tests and device archive validation in https://github.com/LeweeLewee/NDX2-Controller/actions/runs/40222947976. Signed upload job121261055837 succeeded. Apple build21ca3f7f-60cb-4dd0-a1be-11b224595699 is assigned to the existing Naim NDX2 Controller TestFlight group and visibly verified Testing. Reviewed final native Library albums and Playing detail captures; palette and layout remain intact. The superseded first run had a test-only ambiguous Preview type annotation; qualified it without weakening assertions. Native gallery and distribution proof remain ignored local artifacts. User confirms physical Pause/Resume PASS. Navigation artwork acceptance remains open: update over the paired app, load Albums/Tracks/Artists/Playlists, revisit each, then revisit after90 seconds while connected. Check immediate detail cover reuse and no repeated unavailable/refresh cycle. Unseen-cover prefetch remains queued after this acceptance. No playback, bridge route, firmware, trust or pairing changes in this release.


**25 October future-build backlog — larger Library cards:** user reports artwork now improved on beta25.1.0; this is improvement feedback, not blanket acceptance of every cache scenario. User requests larger artwork and names in Library Albums, Artists and Playlists for easier viewing, using the unused right-hand space. Inspected current native captures and source: six104-unit covers with16-unit gaps occupy704 units inside a710-unit container on the1048-unit canvas; content begins atx48, leaving about242 units before the established right content boundary atx1000. This confirms substantial usable space beyond the grid, separately from the iPhone11 physical safe area. In the next appropriate layout build, expand these grids within the existing safe content boundary and increase covers/portraits and label type together; use roughly140-unit covers and18–20-unit labels as a starting layout trial, not final approved dimensions. Preserve the NOW/Silent Demo left anchor, notch clearance, right safe inset, palette, circular artist portraits, playlist stacked edge, title truncation and scrolling/fade. Recheck vertical capacity and long names at actual iPhone11 landscape size; do not merely stretch the canvas or consume physical safe space. Include all three sections in native snapshot review. This request is queued only; no UI or release change in this turn.


**25 October Library recovery follow-up:** user confirms NOW works normally after Albums showed disconnected. Source inspection finds that failed Library reads end loading with pageError, while a later successful snapshot restores online state but does not reload the failed page; back navigation also restores context without loading. This is a confirmed recovery gap, not proof of the original failure cause. Requested one manual Albums-tab retry. Queue a bounded read-only recovery after a fresh authenticated snapshot, with foreground command priority, no retry storm, preservation of valid page/artwork state, and regression coverage for repeated failure, navigation cancellation and successful recovery. No pairing reset or bridge restart warranted by current evidence.


**25 October Library manual recovery verified:** user reports Albums return after reopening Library and tapping Albums once. NOW was working normally. Physical evidence confirms manual page retry restores content; automatic failed-page recovery remains a defect for the next appropriate build. This does not establish the original read failure cause. Preserve pairing and valid cached covers; implement bounded read-only page recovery after a fresh authenticated connection, with tests and command priority. No new build or playback mutation in this feedback turn.


**25 October beta25.1.0 physical test completion:** user reports all tests pass following the manual Library retry. Record the requested round-trip artwork navigation,90-second renewal/revisit, detail/back, selected album and Up Next playback, and app reopen/reconnection checks as user-reported PASS; Pause/Resume was already explicitly passed. This completes the current physical test round. Retain the separately observed intermittent Library failure and missing automatic page recovery as an open defect: one Albums-tab retry restored content. Do not erase that observation or claim a defect-free release. Future-build backlog remains larger Library Albums/Artists/Playlists covers and names within existing iPhone11 safe boundaries, UX-prioritized artwork memory/cache policy, and bounded background prefetch. No new app build, bridge restart or player mutation in this acceptance-recording turn.


**25 October next UX/control beta implementation:** user authorizes proceeding and adding volume/Next/Previous to the next phone test. Library cards now144 units with18-unit labels across the existing952-unit safe content width, retaining six columns and notch boundary. Failed Library pages have at most two automatic read-only retries after fresh connection recovery; manual tab retry resets the budget. Artwork memory ceilings expand to256 unique RGB565 previews (50MiB) and256 palette renders (100MiB), with1024 metadata aliases; memory warnings release offscreen caches and pause prefetch60 seconds. Idle NOW may prefetch one first Library page every15 seconds and at most12 initial covers per section, below foreground artwork/player/command priority; original expiry and auth remain. No persistent disk cache implemented in this cycle: cross-launch display reuse still requires authenticated freshness; this remains separate work. Existing native Next/Previous and verified wired System Automation nudges are enabled for user testing via an explicit private extended-control flag; no assistant-issued audible commands. Tests/native validation and distribution pending.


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

**5 December 2026 D041 trial review:** recorded 24-hour Pi coexistence trial PASS:
287 samples, maximum gap304s, no observed bridge restart, all host statistics
successful; bridge peak32.61MiB RAM and6.43% sampled CPU. Prior user phone checks
all passed with Windows switched off. Pi/HA currently responding. Windows fallback
preserved. See docs/evidence.md for scope/limits. Next maintenance: renew Pi TLS
leaf before31 December2026 17:07:31 UTC. No new app build or live player mutation.

**5 December certificate renewal complete:** Pi leaf renewed until7 January2027
15:44:31 UTC under the unchanged CA/key; saved device records unchanged, existing
operator enrollment and strict TLS read verified after bridge-only restart. Windows
fallback untouched. Phone reconnect confirmation pending. Next maintenance must
renew client trust before the existing CA expires8 January2027 15:44:31 UTC; another
leaf-only renewal cannot solve that boundary. See evidence.md.

**5 December D042:** automatic trust renewal and backend local phone revocation
implemented; offline Python179/Node5/six demo stages pass. Native validation,
TestFlight publication and staged Pi rollout pending. Preserve current phone
pairing/old TLS overlap and Windows fallback throughout deployment.


**5 December additional phone observations:** user reports NOW stays lit despite
a two-minute app setting, and the quiet/presence animation never appears. Source
inspection finds only Waking/Still/Touched states; Presence was explicitly excluded
by D034/D035 and the original live trial, so this is a requested future feature, not
a proven regression. The Display label promises panel-off timing that iOS does not
provide: the app releases the idle timer, while actual lock follows system settings.
Current code also gates the hold on Touched (ending after8 seconds), so the chosen
timeout is not consistently applied. Record a display-policy/wording defect and
revisit the desired presence-to-sleep sequence separately. User confirmed system Auto-Lock is Never, explaining continued panel-on; advised
setting the system to2 minutes. The app cannot override Never. No speculative presence implementation in the trust release.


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


**5 December D043 display/presence release:** source `8f77bc3` implements configurable
water after 45 seconds and dark after 120 seconds by default, monotonic inactivity,
consumed wake contact, retained secondary context/artwork and bounded water rendering.
All 179 Python tests, five navigation tests, six silent fixture stages, 88 native
tests and six iOS 26 trust tests passed. All 60 captures were visually inspected or
matched to reviewed baseline pixels. Signed workflow 47555435873 uploaded **0.1.0
(34.1.0)**; Apple processing completed, the existing Naim NDX2 Controller
TestFlight group is assigned and the build shows **Testing**. Phone acceptance is
open. [Behaviour, evidence and acceptance checklist](ios-display-presence.md).
Pi/Windows trust, pairing, bridge and firmware remain unchanged. No live commands
were issued. iOS Auto-Lock controls physical locking; the app itself renders black
and reduces brightness at its configured deadline even when Auto-Lock is Never.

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

### Editable music-search policy, 6 December 2026

Implemented and deployed a private operator-editable prompt, reloaded per search
without app release or bridge restart. Offline reload/fallback checks pass within
199-test regression. Dated rollback copies, atomic replacement and the 20-query
quality matrix are the refinement workflow. Full-model live gate and native42.1.0
group assignment remain pending; no phone acceptance claimed.


### AI search timing build, 6 December 2026

Native43.1.0 uploaded after113 simulator and6TLS tests, with server-hint polling
and last-completed search timings in Connection. Visual timing-layout check passed.
Assignment and final hybrid backend evaluation pending. Apple upload also reports
a future SDK requirement: from April2027, uploads require iOS27SDK/Xcode27 or later;
current upload succeeded using iOS26.2SDK. Schedule toolchain upgrade before that
deadline; this is not a blocker for this accepted upload.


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


### One-tap voice search — 6 December 2026

User accepted voice search quality and requested fewer presses across the flow.
NOW's microphone explicitly starts capture on entry. Recognition completion or
two seconds of speech inactivity submits the transcript to existing read-only AI
discovery; a microphone tap can finish/search immediately. Empty input, permission
failure, interruptions, navigation and backgrounding never submit. First-time
permission setup retains its explicit post-permission tap. Keyboard switches preserve
recognized words for editing; Refine starts listening with the previous brief intact.
No automatic playback or new API/bridge behavior. This supersedes the old B1
mandatory Ready-before-search step. Native validation and phone acceptance pending.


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


### Next beta candidate — 7 December 2026

Build44 one-tap voice is user-accepted. Saved-status bridge correction is deployed
and verified with four read-only collection checks. Native candidate combines
honest read-only collection state, explicit Answer/New search and the approved
Higgsfield shoreline video. Pending native/TLS validation, visual review and release
to the existing internal group; preserve pairing and Windows fallback.

Phone acceptance: known saved album/track/artist/playlist status; ambiguous voice
request followed by Answer and an unrelated New search; visible shoreline movement,
loop, palette, Reduce Motion, tap-to-wake, dark timeout, foreground return and warmth.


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
