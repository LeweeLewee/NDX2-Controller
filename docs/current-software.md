# Still Water — current software handover

**7 December 2026. This is the starting point for a new software chat.** It
supersedes pending states in the historical roadmap/evidence. The old continuation
is preserved in [history](continuation-history-2026-12-07.md).

## Current state and next action

Still Water is a native iPhone 11 landscape controller for the Naim NDX 2. The Home
Assistant Pi hosts authenticated commands, TIDAL metadata/collection and AI music
discovery. Audio plays through **native Naim TIDAL**, never through the Pi.

**TestFlight 0.1.0 (47.1.0) is released and installed.** User reports finding-music
animation and search navigation PASS, quiet water PASS, and saved-status error gone.
One-tap voice passes; overall AI selection quality remains provisionally accepted.
The user will use this build for a couple of days and report issues. Do not start
another build/live trial merely because the chat resumes. Triage observations
against [open work](open-issues.md). UX-01 (optical play-triangle alignment) is
explicitly low priority; the mic/ring positions are already correct.

## Correct source and checkout

- Remote: https://github.com/LeweeLewee/NDX2-Controller
- Active software: **codex/still-water-live-beta**. Main is not the released app.
- Workspace-relative app checkout: `local/river-stone-repo/local/ios/b1-checkout`.
- Original `local/river-stone-repo`: intentionally dirty old prototype. Preserve
  its unstaged/untracked work; never reset, clean or stage it wholesale.
- Separate `local/river-stone-shell-repo`: physical design. At audit its clean main
  had local hardware commits 13092c1/d72ef1f ahead of published main. Check its
  current state; this software closeout does not publish those commits.
- Other worktrees (`local/ai-prov`, `music-selection-metadata`, `cloud-checkout`,
  `presence-refraction`) are historical/supporting. Do not merge entire experiment
  branches to recover a single feature.

Inspect `git status --short`, `git branch -vv` and latest commits before editing.
A fresh clone should select codex/still-water-live-beta, then read AGENTS.md and
this file. New worktrees follow the configured Codex worktree location/attachment
rule; old worktrees do not need relocating.

## Exact release

| Item | Accepted checkpoint |
| --- | --- |
| App source | a474da720b01de6b17e6ebeaba896eef653faa58 |
| Release tag | ios-preview-live-2026-12-07-voice-pool-r2 |
| Identity | com.ndx2.controller; version 0.1.0, build 47.1.0; live-beta mode |
| Workflow | [47820749938](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47820749938) |
| Validation | 133 native (123 model/snapshot, 10 UI), 6 additional iOS 26 TLS; archive/upload PASS |
| Apple build | 427f8e60-4f33-415a-b35e-c6577a7cb97a; visibly Testing |
| Existing group | Naim NDX2 Controller TestFlight; c397cecc-a632-4ab6-bc5a-395b4d7bc2fc; internal, one tester |

Later commits are documentation only. Build 46 was cancelled before upload.
See [release evidence](still-water/voice-search-refinement.md) and
[closeout](software-closeout-2026-12-07.md). TestFlight expires builds after 90 days;
it is not a permanent distribution path.

## Behaviour to preserve

- NOW mic starts on-device speech with progressive text; two seconds of speech
  inactivity submits, mic tap can finish immediately. Empty/cancelled/background
  or interrupted capture never submits. No autoplay. First permissions may need a tap.
- Answer/Refine carries bounded previous context; New search starts fresh. Submit
  removes completed recording/superseded refinements from Back history. Cancel
  retains results; detail Back returns to Results; Now exits and reveals controls.
  Late responses cannot overwrite a departed page.
- Finding music: native palette-tinted light around a musical pebble; Reduce Motion
  still; no artificial wait or invented progress stages.
- Quiet water: approved silent Higgsfield 12-second video integrated in build 45,
  with palette, looping, Reduce Motion fallback, wake, dark timeout and decoder
  lifecycle. Media-only source 333b83a; do not merge rejected distortion ancestors.
- App darkening is configurable but is not physical iOS lock; Auto-Lock controls that.
- Artwork/Library memory survives ordinary app switching and refreshes without
  blanking. Display cache is not command authority. Force-quit/eviction can reload;
  trust/authentication replacement clears caches. Disk persistence is not implemented.
- Current Pi TIDAL collection is **read-only**. Recent positive saved/following
  observations do not extend expiry; unknown is not unsaved. Unsupported writes
  direct the user to TIDAL. Old POC write capabilities do not change this contract.

## Pi, trust and Windows fallback

Read [the Pi runbook](pi-bridge-trial.md) before host operations. Existing Home
Assistant Terminal is the operator route; do not assume old tabs/logins exist.
Host state: `/app_configs/local_still_water_bridge/private`, mapped to
`/config/private` in the bridge. No fresh live-health check was made at closeout.

Last verified deployment: hybrid discovery source 4b2d6a5 on 6 December, followed
by the byte-verified m2_bridge/controller_service saved-status correction on
7 December (source in build 45). Strict TLS and first-page known-item membership
reads in all four sections passed; TLS/device identities preserved. Inspect actual
host hashes before assuming parity. Do not redeploy an older discovery-only package
over the saved-status correction. Current software branch includes both.

Recorded Pi/HA 24-hour trial PASS: 287 samples, maximum 304-second gap, no observed
restart; phone controls passed with Windows off. Protection/start-on-boot/watchdog
were enabled. Historical evidence does not establish current host health.

Actual phone acknowledged trust generation 1 before v4 cutover; existing pairing
continued afterwards. Active Pi leaf expires **5 December 2027 17:49:53 UTC**;
v4 CA expires **5 December 2031**. Phone trust delivery is automatic; future server
certificate issuance/installation still needs operator maintenance. Deliver old+new
trust and confirm target-phone acknowledgement before server identity changes.
Backend revocation is owner-local under the runbook, not MAC binding. Never reset
or revoke the real phone as a diagnostic test; do not bypass TLS validation.

Windows launcher/vault/identity remain fallback. Staged v4 Windows leaf was **not
activated**; revalidate/renew its old active certificates before future use. Never
run both hosts with shared rotating TIDAL authorization. Stop Pi and securely
synchronize latest account tokens under the runbook before rollback. Origin change
is different from same-origin renewal. Check phone clock/network before recovery.

Private locations/evidence are indexed in ignored
`local/closeout-20261207/operator-index.md` in the app checkout. A new machine needs
the owner's secure host/credential backup; Git intentionally cannot reconstruct it.
Never output keys, tokens, raw responses or vault contents into chat or commits.

## Refine AI search without an app release

Read [discovery contract](music-discovery-contract.md),
[live evaluation](music-discovery-live-restoration-2026-12-06.md) and the
[20-query matrix](music-selection-api-evaluation-2026-12-06.md).

- Private prompt: `/app_configs/local_still_water_bridge/private/music-search-prompt.txt`.
  Read each new search, no app release/restart. Atomic edit, mode 0600, dated rollback;
  invalid edits retain last valid in-memory policy. Startup fallback is built-in.
- Accepted [English-prose policy](music-search-policies/2026-12-06-english-prose.txt):
  SHA256 `5c96979cfb79f329ef1d04ef5b739c2780b3df94aa6d39fb377fd36082b9681b`.
- Key is provisioned in Pi private/openai.env, never source. GitHub secrets cannot
  be read back; do not ask for keys in chat or reprovision a working key unnecessarily.
- Exact artist/qualified album/track fast path; conservative ambiguity; GPT-5.4-mini
  for fresh descriptions, full GPT-5.4 for supplied context. Catalogue identity/date
  checks stay mandatory. AI has no playback tool; audio stays on Naim.
- Verified results cache: 32 entries/120 seconds, context/model/policy keyed. Stage
  diagnostics separate model, catalogue, bridge and result-pickup delay.
- Final matrix: 14 pass/6 partial/0 fail under its rubric. Mood/energy/vocal fit is
  not audio-verified. 30 completed jobs plus one preserved unknown network start;
  median 3.1s/max 11.8s. Contextual latency was not universally improved.
- Repeat the matrix after meaningful policy changes; compare quality and latency.
  Phone quality is provisional, not perfect recommendations or unbounded chat memory.

## Build/release and resumption

Windows cannot compile iOS locally. Use generated project and GitHub macOS CI.
Relevant offline checks: Python unittest discovery and
`python tools/generate_ios_project.py --check`, scoped to actual code changes.
No build is needed for this documentation-only closeout.

`.github/workflows/ios-testflight.yml` gates signed upload on native/TLS validation.
`ios-preview-live-*` tags select live beta; other preview tags are silent. Existing
signing inputs are encrypted in GitHub environment apple-testflight. Save What to
Test, assign only the existing group and verify Testing before claiming availability.
No new group/tester, legal acceptance or destructive migration is implied. Apple's
upload warning currently requires iOS 27 SDK from April 2027; recheck when relevant.

On resumption: inspect docs/open work and Git state, then use read-only host health
checks if investigating a live issue. Never replay uncertain commands or issue
unsolicited playback, volume, queue, collection, pairing or certificate changes.

Physical design advanced separately. Do not apply old v1-v6 aperture numbers or
globally shrink the app without the latest hardware contract and assembled-phone
observations. Optics may be covered; mounted voice pickup remains mandatory and
unverified. This closeout changes no CAD or application boundary.
