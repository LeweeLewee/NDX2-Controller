# Current software lives on the live-beta branch

Software closeout: 7 December 2026. **Still Water 0.1.0 (47.1.0)** is released to
the existing internal TestFlight group and user-tested. The active iPhone/Pi source
is on **codex/still-water-live-beta**, not this main/physical-design checkout.

Start here:
- [Current software handover](https://github.com/LeweeLewee/NDX2-Controller/blob/codex/still-water-live-beta/docs/current-software.md)
- [Open issues and acceptance](https://github.com/LeweeLewee/NDX2-Controller/blob/codex/still-water-live-beta/docs/open-issues.md)
- [Closeout audit and new-chat starter](https://github.com/LeweeLewee/NDX2-Controller/blob/codex/still-water-live-beta/docs/software-closeout-2026-12-07.md)

Released source a474da720b01de6b17e6ebeaba896eef653faa58, tag
`ios-preview-live-2026-12-07-voice-pool-r2`. 133 native tests and six iOS26 TLS
checks passed. Animation/navigation, quiet water and saved-status correction are
user-accepted; music selection quality is provisional. Ordinary use is underway.
Play-triangle optical alignment is explicitly low priority; mic/rings are centred.

A new software chat should fetch/select codex/still-water-live-beta and read its
AGENTS.md and handover before editing. Do not merge main or old experimental water
branches wholesale into the app. Preserve existing phone pairing, Pi identity,
Windows fallback and any dirty historical prototype checkout. Private credentials
and host evidence intentionally are not in Git.

This pointer changes documentation only. Physical-design work remains separate;
follow its latest contract and assembled-device checks. No app/CAD deployment,
printer operation, credential change or new software release is implied here.
