# Project instructions

- Current software handover: read docs/current-software.md and docs/open-issues.md before resuming. Active app branch is codex/still-water-live-beta; accepted TestFlight build is 47.1.0 as of 7 December 2026. docs/continuation-prompt.md redirects here; its old chronology is archived. Do not treat historical pending states as current instructions.
- The original local/river-stone-repo checkout contains older uncommitted prototype work; preserve it. App work is in its local/ios/b1-checkout worktree. Main and the separate river-stone-shell-repo carry physical-design history, not the current app. Inspect Git state before choosing a checkout. Do not merge entire experimental branches or hardware work to resume software.
- iPhone 11 and the selected UGREEN bank remain the hardware direction (D030); Waveshare is parked. Current software/quiet-water acceptance supersedes old unapproved-native-UI language. Mounted acoustics, enclosure layout and power/thermal performance remain separate physical acceptance. Check the latest hardware contract; no old aperture proposal grants automatic app-layout changes.

- Read README.md and docs/decisions.md before changing architecture.
- Native Naim TIDAL playback is non-negotiable. Do not substitute Music Assistant-to-DLNA, AirPlay, Chromecast, Roon, a Pi audio relay or generic URL playback. TIDAL Connect is a distinct route, not an automatically accepted replacement.
- Distinguish live observations, reference-code behaviour, hypotheses and untested implementation claims. Computer-side success does not prove ESP32 firmware or battery life.
- Prefer read-only inspection before live mutations. Honour existing user authorization; do not invent additional approval gates. Announce audible tests, inspect existing playback/queue state, and verify the final state after commands. Do not equate an HTTP 200 with completed playback.
- Do not treat /levels/room as confirmed amplifier System Automation control until tested. Avoid arbitrary volume changes.
- Keep live reports, addresses, account information and captures in ignored local/. Never commit service credentials, tokens or raw responses.
- Keep development tools in tools/, tests in tests/, and documentation in docs/. Do not migrate one-off live command scripts into production without review.
- Update docs/evidence.md when a claim becomes proven or disproven, docs/decisions.md for accepted design changes, and docs/roadmap.md for milestone progress.
- Run appropriate offline tests for changes to diagnostics. Live device tests are separate and must not run automatically in unit tests or CI.
