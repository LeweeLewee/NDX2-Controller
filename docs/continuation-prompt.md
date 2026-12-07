# Continuation prompt — native iOS cloud validation and parallel mounting design

**Live-beta follow-up — 26 September 2026:** user authorized staged live NDX testing (D036). The 8.1.0 silent beta is preserved. Work is on `codex/still-water-live-beta`; explicit live build and pairing startup are implemented, with real speech disabled. Eleven local project/distribution checks and all 31 native tests pass. Source `1fec991` passed the live-mode device archive; signed release run 36252070759 uploaded **0.1.0 (9.1.0)**. Apple processing completed; **0.1.0 (9.1.0)** is assigned to the existing Naim NDX2 Controller TestFlight group with status **Testing**. Host provisioning, phone pairing and live observations remain pending. [Trial plan](ios-live-beta.md). Bridge host and NDX address are requested; do not invent them.

**Brief B.1 testing amendment — 26 September 2026:** the completed-testing instruction authorizes the accumulated boundary, NOW, artist and Library addendum changes. Implementation is on the isolated B1 branch; preserve the primary checkout. Common x48/y24 caption anchor, unchanged phone safe area, aligned transport/mic/volume, larger touched cover, no NOW Find icon, aligned artist children, Library grids/shared thumbnail rows, settled-cover tint and 320px displayed artwork are implemented. The sole mic entry opens Find idle as the documented implementation assumption so typing remains accessible. [Amendment report](ios-b1-amendment.md). All 150 Python tests, five navigation tests and six silent fixture stages pass. First native run passed 29 tests and archive; all 50 captures were reviewed directly or matched to prior reviewed pixels. Final source `0f9ecc6` passed all 30 native tests and archive; all 50 final captures are covered by direct review or pixel-identical comparison. Gallery: `local/ios/review-b1-amendment/review.html`. Release run 36248128881 repeated all 30 native checks and signed/uploaded **0.1.0 (8.1.0)**. Apple processed the build; it is assigned to the existing Naim NDX2 Controller TestFlight group with status **Testing**. Phone acceptance of this amendment remains open. No bridge, firmware or route changes; no live commands.

**B1 visual correction — 26 September 2026:** GitHub retry succeeded. Source `5e78b5f` on `codex/still-water-b1` passed all 28 native tests and the unsigned device archive; all 46 final captures are covered by direct review or pixel-identical comparison. [Visual audit](ios-visual-audit.md); gallery `local/ios/review-b1-visual/review.html`. [Release run 36235235938](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36235235938) repeated native validation, signed and uploaded **0.1.0 (7.1.0)**; Apple processing completed; the build is assigned to the existing Naim NDX2 Controller TestFlight group and shows **Testing**. New user feedback confirms an unresolved shared header boundary: Silent Demo is at y24 on NOW and y6 on every secondary screen. NOW is the required anchor; Up next, Find states/results, Library, detail/artist and all utility screens need a coordinated header/content refactor. This is not fixed in 7.1.0. No overall left shift occurred: the centred canvas, iPhone safe area and extra 8 pt inset remain unchanged. Preserve that left exclusion zone, the working prototype and newer primary-checkout/physical-trial work.

**B1 available in TestFlight — 26 September 2026:** isolated branch `codex/still-water-b1` (D035), tested source `85628f2`. All 150 Python tests, five navigation tests, six silent TLS stages and **28 native tests** passed, including the unsigned device archive. All changed captures in the 46-image gallery were inspected. Revised NOW, Find Idle/Listening/Ready, album/artist layouts, bounded authenticated artist bio/portrait reads and default-on silence stop are implemented. [Implementation and evidence](ios-b1.md); gallery `local/ios/review-b1/review.html`. Tag `ios-preview-2026-09-26-b1` passed [the signed workflow](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36230634817); **0.1.0 (6.1.0)** is assigned to the existing internal group and Apple shows **Testing**. The release workflow repeated all 28 native checks successfully. Preserve the primary checkout, full-bleed safe area and track access/likes. Presence is excluded; live controls, physical speech and mounted-phone acceptance remain untested.


**D034 UI amendment — 25 September 2026:** **0.1.0 (5.1.0)** has been signed and uploaded; Apple processing and existing-group assignment are pending. Album and artist pages are redesigned, NOW elapsed/total time is removed, and Find uses a keyboard icon, microphone-centered ripples, progressive fixture text, Tap to search and microphone clear/restart. Presence is explicitly excluded and not queued. All **26 native tests** and the unsigned archive passed in [run 36191105906](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36191105906), source `10313a8e417b29274112af09548c5d7546707182`. Nine local project/distribution checks also passed. Gallery: `local/ios/review-amendment/review.html` (40 captures). This remains UI-only: simulated speech, fictional artist metadata and neutral portrait fallback; no live NDX or audio. Mounted-phone/user acceptance remains open.

**D033 available in TestFlight — 25 September 2026:** **0.1.0 (4.1.0)** is assigned to the existing Naim NDX2 Controller TestFlight group and Apple shows **Testing**. Source `1fddc6ac877e36c8e072acf2acba311bebd17459`, [run 36186308393](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36186308393), passed all **25 native tests**, unsigned archive and signed upload. NOW has a larger icon-only heart, warm ivory outlined/filled states, Find and Library icons, and one Find entry. Find opens idle voice input with explicit recording and secondary typing; both search paths share Results. Still artwork is about 9% larger, with metadata shifted right. The safe-area layout and locked orientation remain. Gallery: `local/ios/review-find/review.html` (36 captures). This remains a silent fixture preview; mounted-phone/user acceptance is open.

**D032 safe-area update available — 25 September 2026:** internal TestFlight **0.1.0 (3.1.0)** is assigned to the existing Naim NDX2 Controller TestFlight group and Apple shows **Testing**. Source `6f0b9afa49da5e6953c17664bdc5987e312a9524`, [run 36178335036](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36178335036), passed all 23 native tests and archive/sign/upload checks. The background fills the screen, content respects the system safe area plus an 8 pt inactive inset in the existing locked orientation, Like is compact beside the album, and secondary screens have one plain Back control. Other review suggestions were not adopted. Gallery: `local/ios/review-safe-area/review.html`. Mounted-phone/user acceptance remains open; this is still a silent preview.

**D032 remediation available in TestFlight — 25 September 2026:** version **0.1.0 (2.1.0)** was signed and uploaded from `dbd5c379c0c57e58bdab6a360a01e214f80d65bd` in [run 36174233828](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36174233828). All **23 native tests** passed, none failed or skipped; unsigned device archive and signed internal export succeeded. The phone-fit layout, larger type/transport, volume icons, exact artist/album navigation, track likes, album library controls, artist follow controls and row-specific membership actions are implemented. Fixture Library reflects per-item additions/removals. Apple processing completed; the build is assigned to **Naim NDX2 Controller TestFlight** and shows **Testing**. The existing tester can update through TestFlight; group distribution remains manual. Read [the parity checklist](ios-remediation.md). Physical readability and user acceptance of this replacement remain open; it is still a silent fixture preview.

**Internal TestFlight ready — 25 September 2026:** version **0.1.0 (1.2.0)** was signed and uploaded from `eb72f22fe764f91687e16bff5f4a74714ba56102` in [run 36166397352, attempt 2](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36166397352). All 19 native tests passed. Apple processed the build and reports **Ready to Test**. The user-created internal group **Naim NDX2 Controller TestFlight** contains this build and only the explicitly approved tester, whose status is **Invited**. Build distribution is **Manual for Xcode Builds**. Phone installation and hands-on acceptance remain unverified. This is the compile-time silent fixture preview; live bridge, playback and speech remain disabled. This checkpoint supersedes older pending-signing/upload statements below.

**Signing setup complete — 25 September 2026:** the approved distribution certificate, matching App Store profile and Developer-role upload key are prepared; all six signing inputs are encrypted in the private GitHub `apple-testflight` environment. The profile signature, exact app/team identity, certificate match and encrypted key storage were verified. No signed upload or phone installation is claimed yet. Private identifiers and recovery history remain in ignored `local/ios/apple-setup-status.md`.

**Apple registration follow-up — 25 September 2026:** explicit App ID `com.ndx2.controller` and the **NDX2 Controller** iOS App Store Connect record now exist. Apple rejected the account-record name Still Water as already used; the phone display name remains Still Water. The user resolved the agreement blocker and confirms no app sales; leave banking information alone. Build/test identifiers and the battery-task identifier now use the registered namespace. Nine offline iOS project/distribution checks passed. [Cloud run 36152860230](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36152860230) passed all 19 native tests and the unsigned iPhone archive at `ba2d18f95778d1856ab052b4aa3d394c68ff4825`, confirming `com.ndx2.controller`, preview mode and build `8.1.0`. The GitHub environment and both app-identity variables are configured; signing secrets are pending. Team/account details and setup progress stay in ignored `local/ios/apple-setup-status.md`. Signing inputs and the first upload are still pending. Do not create a duplicate record or replace the dirty original checkout.

**Latest TestFlight preparation — 25 September 2026:** the user confirmed paid Apple Developer Program membership and Account Holder/Admin access. [Internal preview setup](ios-testflight.md) now defines the signing inputs and Windows CSR route. The Xcode 26.3 [cloud run](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36134704504) passed all 19 native tests and the unsigned iOS-device Release archive at `768ebece4120dae58ae8ad783f5b4bce60f18608`. New gallery: `local/ios/review-testflight/review.html`; it preserves the original 26 captures. This is iOS 26.2 SDK compilation with iOS 18.6 simulator execution, not a signed or installed build. The upload workflow is prepared but has not run; team/bundle identifiers and certificate/profile/API secrets are still needed. It builds only a compile-time silent preview and exports as internal TestFlight only. No live NDX/bridge, real speech, certificate revocation or public release is authorized. This follow-up supersedes the older no-signing-preparation sentence below; actual signing/upload must be evidenced separately.

**Latest software authorization — 25 September 2026, Brief B / D031:** the user explicitly said “read and action” on `codex-prompt-B.md`, then authorized an unsigned GitHub-hosted simulator build because the development computer is Windows. This supersedes older “Brief B not authorized” wording for this software task. The native app and tests are on `codex/still-water-cloud-build`, based on main's newer mounting commits through `b976842`. Keep the original checkout's uncommitted work intact. Read [the implementation report](ios-still-water.md), [cloud build guide](ios-cloud-build.md), [phone configuration](hardware/iphone11-primary.md) and D031. Native compilation and all 17 simulator tests passed at `5c211f7e2dbe36f1e36d6156d73b23f105098597` ([run](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36130364216)); all 23 state captures plus three full-screen interaction captures are retained for Windows review. Next: review `local/ios/review/review.html` with the user, then separately configure signing and real-phone validation. Simulator success does not imply user design acceptance. No signing, device distribution, bridge route, firmware or live NDX change is authorized by the cloud follow-up.

> **Current override — 25 September 2026, D030:** iPhone 11 and the selected UGREEN Nexode 20000mAh PD 20W QC Power Bank are the active hardware. Waveshare CAD/slicing is parked fallback. Resume physical mounting/interface discussion from [the proposal](hardware/river-stone/iphone-mount/README.md); dimensions remain provisional. Original **01 River Stone** alone governs both body and screen/stone interface; do not use the superseded Tide pool image. Phone mounting must not obstruct microphone acoustic paths. The following Brief A closeout is historical. Do not execute Brief B or implement an iOS UI solely because screen selection is now closed.

Continue NDX2 Controller in `local/river-stone-repo`. First read `AGENTS.md`, `docs/chat-closeout-2026-09-23.md`, this prompt, `README.md`, `docs/decisions.md` (D028 and D029), and `docs/roadmap.md`. Inspect Git status/history before editing and preserve newer work, untracked materials and ignored artifacts. Working prototype b36098d and frozen `software-feasibility-v1` remain intact; do not reset/clean or replace the checkout.

The user authorized revised Still Water **Brief A and its A.1 follow-up only**, now implemented in the bridge. `docs/still-water/` is authorized revised-direction material and was preserved unchanged and is included in the same Brief A/A.1 commit. Read its README, spec sections 6/8, iphone-architecture sections 1/4/5 and evaluation. Screen selection remains open. Package statements selecting iPhone and its duplicate D028 decision draft are not adopted. D028 already records the design pause; D029 records the bridge slice. Use the next available ID for any future authorized decision. Do not implement either UI or modify firmware without a further brief.

Implemented: optional artwork `side` 1–320 and `pixel_offset` chunks through the existing authenticated action, unchanged default 80 × 80 response, bounded four-entry cache and source/registration/expiry rules; one volatile `battery_report` with integer level, charging boolean and client label; read-only `charge?` using the fresh report (below 35 yes, at least 75 no, middle follows charging; no at age >= one hour or restart). Brief A.1 adds `reason`: `window` for every fresh report, including yes; `stale` for an expired report; `none` for no report since boot. This is a D029 amendment, not a new decision. Read `docs/controller-contract-v1.md` for exact fields, chunk identity/assembly/expiry requirements and resource limits. No UI consumer or power hardware is implemented. Fixtures require no provider network or NDX.

Fresh validation for Brief A/A.1: `python -m unittest discover -s tests -v` passed 137 tests; `node --test tests/test_navigation.cjs` passed five tests; `python tools/m2_demo.py` passed six silent TLS stages including artwork, battery reporting and all three charge reasons. Windows protected temporary vault/TLS tests required normal host execution outside the restricted sandbox; no ACL/trust checks were weakened. No fresh firmware/native build, live playback/volume or physical validation is claimed. Review evidence and rerun appropriate tests after subsequent changes.

Preserve authenticated TLS, provisioned trust, protected persistence, durable command suppression, unknown outcomes, no replay/automatic re-pairing, D011 and native Naim TIDAL. No new unauthenticated or credential-free route of any kind. On-table prototype trials use a private artifact link or throwaway static server outside the repository, never the bridge. The existing envelope has bounded single-worker concurrency, socket/request/response limits and provider limits, but no standalone requests-per-second limiter; do not claim one.

Keep the functional prototype, transport fixes, preferences, recovery, enrollment/setup/trust and packaging infrastructure. Consult the relevant `m2-*` runbooks before changes. Physical screen/touch/wake/microphone/power gates, HP-01 applicability after screen selection and Pi suitability remain open. No live audible tests, flashing, efuse changes, physical provisioning or Pi installation under this scope. Keep private information and generated artifacts in ignored `local/`. Update evidence, decisions and roadmap only for supported claims and authorized choices. Prior continuation `m2-continuation-before-revised-direction.md` is history, not authorization to resume visual work.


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


**My Collection consent scope correction — 28 September:** developer portal access is restored, but the separate music-account sign-in remains incomplete. Automatic approval review rejected the inherited POC read/write OAuth request for this read-only trial. Added an explicit `TidalLibrary(read_only=True)` mode: request/validate `collection.read` only and reject writes before any provider call. The private operator uses that mode; the functional prototype's existing default is preserved. A fresh read-only login is open in the Login | TIDAL tab. No bridge route or live mutation change.


**My Collection connected — 28 September 2026:** completed the user-approved read-only TIDAL authorization with state/PKCE validation. Tokens are stored only in Windows-user-protected private trial state. A live collection read returned 20 albums on the first page and a next-page cursor. This proves account access, not Library visibility in the installed iPhone build. Integration into the private bridge, bounded metadata scheduling, integrated runtime checks and TestFlight distribution remain pending. No collection or NDX mutation was issued.


**Integrated collection read gate — 28 September 2026:** the private bridge now loads the Windows-protected read-only TIDAL account and allows existing authenticated collection/search reads. Exact relationships use a dedicated single background worker (no pending queue), 32-entry/60-second cache and 10-second failure backoff. Saved-state polling never scans My Collection; fresh unverified membership stays unknown. Refresh-token changes persist with Windows protection. Native Naim totalCount was observed as a string; normalized it before pagination, fixing a reproduced authenticated browse rejection. The isolated authenticated read test returned 12 albums with next_offset 12, a resolved native album, available JPEG artwork, connected account and exact current artist/album links. Measured collection 194 ms, native browse 757 ms, cold cover 598 ms and warm snapshot 100 ms. These are host measurements, not phone acceptance. Existing enrollment/trust and pause/resume-only write gate remain; no assistant-issued NDX or collection writes. New TestFlight preparation follows regression validation.


**Integrated beta release started — 28 September 2026:** `b7b1742` is committed/pushed; all 165 Python tests, five navigation tests and six silent TLS fixture stages pass. Nine private pairing/gate tests pass. The running bridge loaded the corrected count normalization and passed authenticated startup reads with original trust/enrollment preserved. Separate live reads verify both exact current Artist and Album destinations, and two distinct 20-album provider pages. Internal release tag `ios-preview-live-2026-09-28-integrated` started [run36445069246](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/36445069246). Validation/upload and Apple availability remain pending; installed build15.1.0 does not yet contain the compressed-artwork/render-cache client changes. Do not re-pair or claim physical performance/control acceptance.


**Integrated release uploaded — 28 September 2026:** run36445069246 attempt2 at b7b1742 passed all 47 simulator tests, four modern TLS tests and the device archive; signing/upload job109015628325 succeeded. Build0.1.0(16.2.0) is Processing in Apple. The first attempt timed out waiting for keyboard disappearance; its captured results screen showed the keyboard dismissed. One unchanged-source rerun passed, without weakening the test or changing app code. Existing-group assignment and physical acceptance remain pending.


**Integrated beta available — 28 September 2026:** Apple processed 0.1.0(16.2.0), build30f4b246-d494-4b61-be3c-99a2b466bb8d. Assigned to the existing Naim NDX2 Controller TestFlight internal group and verified Testing. No added testers or permissions. Update over the paired app; preserve v2 trust/enrollment. Physical checks remain: collection pages, exact Artist/Album links, cover reuse across NOW/Up Next and user-initiated pause/resume. No assistant-issued playback mutation.


**28 September grid-cache and Play follow-up:** user reports grids reloading on Back and no way to start an album/track. Confirmed that loadQueueArtwork discarded all other-page entries, and the private trial still rejected Play. Implemented bounded cross-page retention (24 item entries, original expiry), missing-visible-first loading, short sequential scheduling and cancellation-safe failure backoff. Added navigation-reuse/cache-bound and observed Play-label tests; native validation pending. Detail Play shows Starting, Playing only for a fresh matching player observation, and Check player for unknown outcome. The prepared private trial option would enable only explicit native album/track Play; playlists, skip, amplifier and collection writes remain blocked. Automatic approval review rejected activating this queue-replacing write category under the earlier pause/resume scope. Explicit user approval is pending; the running bridge remains unchanged. Naim re-resolution and durable no-replay remain enforced. No assistant-issued playback command.


**Album/track Play explicitly approved and enabled — 28 September 2026:** user answered yes to enabling queue-replacing native album/track Play. Restarted the verified private bridge with --play-trial plus pause/resume; authenticated startup snapshot and queue checks passed, reporting stopped. Existing trust/enrollment retained. Other write categories remain blocked. No assistant-issued playback command; next is one user Play tap and authoritative readback. Grid-cache/Play-feedback source6c3a812 is validating in run36450830904; those client fixes are not yet in TestFlight.


**10 October bridge restoration:** user authorized certificate renewal after the bridge was found stopped and its server leaf expired. Issued v3 trial CA/server certificates valid until 8 January 2027, retaining prior certificate files and the existing protected enrollment vault. Restarted the private bridge with previously approved native album/track Play and pause/resume only. Strict desktop TLS plus authenticated snapshot/queue checks passed; the native player was observed playing without any assistant-issued playback command. Ten private trial tests pass. Physical iPhone reconnection awaits importing the new public trust certificate and choosing Replace trust / Verify snapshot and replace; do not forget pairing or install a system profile.


**Next-build issue — 10 October 2026: pairing address retention.** User reports that the app does not retain the bridge address. Investigate restoring the saved paired origin into the Pairing address field when reopening the screen and after app restart; preserve the existing trust binding and enrollment. Verify saved-pairing, trust-replacement and unpaired states. Backlog only: no implementation or new build requested by this report.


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


**24 October release validation in progress:** committed source 246485f (tag `ios-preview-live-2026-10-24-defects-2`) also retains at most 48 artwork registration deadline hints so an expired and pruned grid cover renews authenticated metadata before requesting its image. Five new native regression tests cover the defect paths. All 168 Python tests, five navigation tests and six silent TLS fixture stages passed before this Swift-only follow-up. Native release run https://github.com/LeweeLewee/NDX2-Controller/actions/runs/40115677417 is pending validation; no new build is yet distributed. The superseded release run40115530912 was cancelled. Current phone pairing remains intact; no assistant-issued NDX writes.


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


**25 October future-build backlog — larger Library cards:** user reports artwork now improved on beta25.1.0; this is improvement feedback, not blanket acceptance of every cache scenario. User requests larger artwork and names in Library Albums, Artists and Playlists for easier viewing, using the unused right-hand space. Inspected current native captures and source: six104-unit covers with16-unit gaps occupy704 units inside a710-unit container on the1048-unit canvas; content begins atx48, leaving about242 units before the established right content boundary atx1000. This confirms substantial usable space beyond the grid, separately from the iPhone11 physical safe area. In the next appropriate layout build, expand these grids within the existing safe content boundary and increase covers/portraits and label type together; use roughly140-unit covers and18–20-unit labels as a starting layout trial, not final approved dimensions. Preserve the NOW/Silent Demo left anchor, notch clearance, right safe inset, palette, circular artist portraits, playlist stacked edge, title truncation and scrolling/fade. Recheck vertical capacity and long names at actual iPhone11 landscape size; do not merely stretch the canvas or consume physical safe space. Include all three sections in native snapshot review. This request is queued only; no UI or release change in this turn.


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

**5 December 2026 handover:** reviewed the completed D041 Pi trial after the user's
return to the home network. Host sampling PASS with prior user phone acceptance;
287 samples over24h4m34s, maxgap304s, no bridge restart, no failed host-stat replies.
Bridge/HA are running now. See evidence.md. Preserve Windows fallback. Next priority
is certificate renewal: Pi leaf expires31 December2026 17:07:31 UTC. No playback,
volume, pairing, firmware or route changes in this review. The trial follow-up is
finished; no recurring review is needed. Apple agreement acceptance remains
unverified and was not performed as part of this review.

**5 December renewal supersedes the certificate deadline above:** Pi leaf now expires
7 January2027 15:44:31 UTC. Same CA and Pi key, unchanged enrollment records, strict
TLS and existing operator authenticated snapshot PASS after bridge-only restart.
Windows fallback unchanged; old chain retained privately on Pi. Ask user to open
NOW and confirm normal reconnect; no re-pairing needed. Plan trust-anchor renewal
before CA expiry8 January2027 15:44:31 UTC, preserving enrollment independently.
Do not claim a long-term certificate solution: the old imported CA still limits it.

**5 December trust-transition preparation (user authorized):** phone NOW reconnect
passed after correcting its clock; TestFlight also recovered. Prepared a v4 private
CA certificate using the existing protected CA key, new issuer name, expiry
5 December2031; staged Pi leaf under v4 expires5 December2027, same Pi server key.
Prepared old+new PEM trust bundle and ZIP in ignored local/ios/live-trial/
trust-transition-20261205. Strict OpenSSL chain/IP/server-purpose verification passed
on Pi for staged v4 leaf, and current live leaf passed against combined anchors;
new leaf public key matches active Pi key. No active server chain switched yet.
Historical manual path, superseded by D042 below: import combined PEM through app Import trust then Replace trust / Verify
snapshot and replace (NOT Forget locally or Pair once), and confirm success before
switching Pi. This existing code copies enrollment, changes anchors only, validates
fresh authenticated snapshot before saving. Digest in local report.json.
Staged Windows v4 leaf also preserves existing Windows key; active Windows files
untouched. After phone import, back up active Pi chain/trust, atomically install
staged chain/bundle, restart only bridge, verify unchanged devices and existing
operator credential using combined anchors. Preserve rollback and Windows fallback.
Do not report long-lived deployment complete until cutover and phone reconnection.

**5 December D042 implementation:** authenticated snapshot trust updates and local
Pi device revocation implemented with paired enrollment preservation. Python179,
Node5 and six silent demo stages passed. Native tests include automatic Keychain
renewal, generation acknowledgement, rejection of rollback/root removal, and revoked
credential denial. Native CI/release and Pi upgrade pending; current Pi certificate
still uses the old trust and must remain so until the updated phone acknowledges
generation1. Prepared public transition artifacts remain ignored local-only. No
manual file transfer should be required for an online paired phone on the new build.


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


**5 December D042 native validation PASS:** source5e438ffd46cb585f5aca1a651de31b60d0617ffa,
tag ios-preview-live-2026-12-05-trust-renewal-r2,
[release run47552084961](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47552084961)
passed81 native tests (76 unit/snapshot and five UI), six additional iOS26 TLS/trust
tests, and the unsigned device archive check. Real simulator Keychain renewal now
passes with local ad-hoc signing, preserving the exact enrollment and persisting
revocation; the earlier unsigned-host failure was not skipped. Artifact IDs
15946382451(native) and15946582098(TLS). Signed33.1.0 upload is running; availability
and physical automatic trust update remain pending. Production UI is unchanged.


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


**Parallel quiet-water work:** isolated sub-agent commit `0217048` on
`codex/presence-coherent-refraction`, worktree `local/ios/presence-refraction`.
Existing caustic-mask displacement prototype shown as MP4; no new light ribbons.
Eleven offline checks pass, approved source asset unchanged. Not merged/released;
native shader/render/performance validation and user aesthetic review pending.

**Physical-chat handover correction (reported, no app implementation):** source
chat `01a0bf0f-28ce-74d1-8e8f-c7e4e5597645` reports main commit `5225cb0`, package
`docs/hardware/river-stone/iphone-mount/shoreline-concepts-v2/` in the separate shell
checkout. v1 symmetric left/right inset and phone-centred rules are withdrawn.
v2 retains the passed right edge, shapes only the left shore, and uses independent
per-edge/curve-band constraints. No candidate is selected; inspect v2 README and
boundary contract before any future implementation. Front optics may be covered;
voice and a physically verified acoustic path remain required. No app boundary
changes are authorised by the concept handover alone.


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

The bridge now exposes authenticated, bounded asynchronous `discover`/`discovery_status` jobs. Native typed/voice Find presents a brief, up to three suggestions, explicit refinement and direct TIDAL fallback; selecting a suggestion searches the real catalogue and never starts playback automatically. Provider errors stay local to Find. Source `e6d7df0` includes viewport/hit auditing and updated UI tests after the first native run caught discovery scroll/audit overlap and old literal-search UI expectations. Native run 47680799788 passed 112 tests with zero failures/skips, the unsigned device archive check, and six iOS 26 TLS checks. Discovery ready/error/clarification/refinement screenshots were inspected. The first live 20-case evaluation completed 21 jobs without provider/transport failures, but recommendation quality defects require a prompt correction and targeted rerun. Do not call this released or phone-accepted yet.

The physical shoreline v5 handover remains concept only, with no app boundary changes. Water animation and saved-status issues remain separate; no rejected water prototype was merged.

**Physical handover correction:** main 32b0189, notch-microphone-review-v1, supersedes any claim that v5 fully conceals the notch. The actual Apple drawing exposes a small residual notch area and does not validate the proposed acoustic route. No app boundary or physical mapping changes are authorized by that handover.

**AI release checkpoint, 18:24 London:** native release tag `ios-preview-live-2026-12-06-ai-search-r1` is source `9c35020`; run 47683696558 (#42) passed 112 native tests, six iOS 26 TLS tests and the unsigned archive check, and is archiving/uploading. Assignment remains gated on final live recommendation checks. Backend source has independently advanced to `1bf8371`: current-model prompt with pinned `gpt-5.4-mini-2026-03-17`, explicit reasoning none, unchanged schema/timeouts/no-auto-retry. This passed 197 offline tests and is deployed on the Pi (module SHA256 `0800ddb445ec9d4303bc7a644f41794852915d30d2ff7280f0cd238947c10656`). Rebuild is started/protected/watchdog enabled. The five live gate probes (quiet piano, Bonobo refinement, instrumental jazz, Blue, Blue-to-Joni clarification) now work; full twenty-case rerun is pending. No new key transfer, phone pairing or Windows change. Keep native build source and separately deployed backend source distinct in the final release record.

**Physical concept v6:** main 6df38b6 supersedes v5 for review only. Local left-shore correction conceals the dimensioned notch in plan; provisional acoustic channel and off-axis/printed/voice acceptance remain unverified. No app-boundary implementation is authorized.

**Editable search prompt — 6 December 2026:** user asks to refine music selection
without app releases. Backend98247b7 now deployed, started, protected/watchdog on.
MusicDiscovery loads owner-only /config/private/music-search-prompt.txt on each
new search. Current full gpt-5.4-2026-03-05 default SHA726b1ac75fc3f79c6c9075e1a346208afc2ea219eb5a7a396290ccd9f12a08a5.
199 offline tests pass. Source-only package47686769315/artifact16002893288 verified.
Pairing/TLS unchanged, Windows untouched. Agent running final full-model quality
gate/matrix. Native42.1.0 (source9c35020) uploaded/Ready to Test; no group yet.
Latest hardware handover f13d2c4 records approved v6-equivalent shoreline-trial-v1
hardware direction; no app boundary implementation independently authorized.

**Live policy refinement failed — 6 December,18:48UTC:** default full-model gate
recommended a 2002 album for the 1990s. A general constraint-audit prefix was hot-swapped
without restart (SHA3ad8f114832162dbb3e208181120710292f341e0aaf242a8a88019db0a5eac5a),
but proposed wrong artist/work pairings. Reverted atomically to baseline726b...;
no release assignment. Agent now implements independent public-catalogue title,
artist and supported-era validation with low reasoning, preserving native schema
and serialized player/vault isolation. No audio-property verification claimed.

**Hardware-only status update:** main70aa3c3 adds the full River Stone prototype
print package and supersedes sample-first holds. Accepted v6 contour/mapping is
unchanged; assembled-prototype testing is next. No app boundary work authorized
by that handover and no app layout edits included in AI restoration.

**Catalogue validation deployed — 6 December18:59UTC:** a81d9e5 is running on Pi
with separate read-only public-catalogue verifier, gpt-5.4 low reasoning/3000output
cap and unchanged editable726b... prompt. Source-only47688453766/artifact16003108978
verified. Bridge started, protection/watchdog on; pairing andTLS unchanged.213
Python tests passed (final clarification-era adjustment: 14 focused tests). Agent running
grounded livegate thenfull20. Native42.1.0 remainsReady/unassigned pendingquality.

**Quiet-water media handover (no app adoption yet):** user authorized saving and
handing over Higgsfield lapping-water preview. Media/docs-only commit333b83a on
codex/presence-coherent-refraction, package docs/still-water/shoreline-water-v5.
Do not merge branch ancestors (rejected spatial refraction code). Video H.264,
1420x652,24fps,12.042s,silent; SHA256
e1a336509946e88aa473a02a1eaf0d8c350f8c05905f383799b1f77fe00c8e11.
Existing artwork/app unchanged. Full motion/brightness/loop/phone decoding/power
review needed before any separately authorized adoption; preserve Reduce Motion,
palette,wake,timeout/lifecycle. Not included in AI-search release42.1.0.


**Latency follow-up — 6 December 19:22 UTC:** user explicitly requested stage
measurements and faster exact-name/AI search without quality loss. Pi baseline
e5a5f22 now exposes safe integer stage timings/adaptive poll hints with unchanged
full-5.4-low grounded behaviour. Pairing/TLS/prompt unchanged. Existing evaluation
agent owns fast-path/backend candidate and before/after live evidence; parent owns
job timing transport and native timing UI. Native 3f77e71/tag
ios-preview-live-2026-12-06-ai-search-latency is in release run47690838818 (43).
42.1.0 remains unassigned; hold release until timing/quality comparison and native
checks succeed. Eleven local iOS checks passed. Grounded pre-optimization matrix
completed 25 jobs, original20:14pass/6partial/0fail; audio-fit/ranking limitations
remain explicit in the agent report.


**19:39UTC checkpoint:** Native43.1.0 (source3f77e71, run47690838818)
uploaded successfully after113 simulator +6TLS tests and device archive. Timing
capture reviewed. Apple session expired; manual authentication takeover requested
and async question pending. Do not use CUA until user returns control. Both42and43
remain unassigned/unverified in Apple at this point.

Pi currently runs experimental adec6c9 (mini/low + first exact-name path), package
47691255420/artifact16005465766; all file/TLS/device fingerprints verified, bridge
started/protected/watchdog. No active evaluation jobs remain. Its matrix found
unnecessary bare-name clarification and lower-ranked RadioH collision; later local
13e20de/27d3005 correct these, but are NOT deployed. Mini also lost Blue in the
Joni Mitchell refinement. A final hybrid uses full5.4 for context and mini for
fresh descriptions, plus narrow no-context comparative preflight. Agent is
finishing tests/commit/report. Package this final commit (sixmodules including
music_selection_fastpath.py) after it passes; do not deploy obsolete27d3005
artifact16005870661 as final. Rebuild/health and final20+context/exact/cache live
checks precede43assignment. Browser takeover is the current deployment blocker.
Windows fallback/pairing/trust unchanged. No playback/volume mutations.

Final hybrid source is **4b2d6a56494bc6290b8cc69cabc8fd1ca9703f4b**,228Python
tests passed. Packager4ec8553/run47692912315 succeeded; artifact16005322983,
ZIP SHA256505e9514151b788f294f398bbc3426eb37b508c17a742a3f5ed84523e776039a.
This is the next deployment package, NOT yet on Pi. Existing evaluator is idle
and ready for final20/Bluecontext/exact/cache rerun after GO. Source checkout clean
at4b2d6a5 before this note. No further live calls while waiting for browser control.


**7 December combined correction checkpoint:** user accepted44.1.0 one-tap voice,
then authorized saved-status/explicit Answer-New search/Higgsfield video integration
and next existing-group TestFlight release. In-progress source is this checkout;
do not revert to the stale deployment checkpoints above. Pi's m2_bridge and
controller_service only are patched and rebuilt with byte-verified rollback. Live
strict-TLS snapshot and four recent collection membership reads PASS. TLS identity
and device records unchanged; Windows unchanged. Native tests/release pending.
Current browser session is Edge extension2, with Home Assistant Terminal authenticated;
App Store Connect sign-in has expired. Ask again only near assignment.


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
