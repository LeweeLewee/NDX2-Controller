# Software chat closeout — 7 December 2026

The current starting point is [continuation-prompt.md](continuation-prompt.md).
The old long continuation was preserved verbatim in
[continuation-history-2026-12-07.md](continuation-history-2026-12-07.md).
Read the current [open work](open-issues.md), not old pending-release statements,
to decide what remains.

## Release checkpoint

- Repository: LeweeLewee/NDX2-Controller, branch **codex/still-water-live-beta**.
- Accepted installed beta: **0.1.0 (47.1.0)**.
- Exact application source: **a474da720b01de6b17e6ebeaba896eef653faa58**.
- Immutable release tag: **ios-preview-live-2026-12-07-voice-pool-r2**.
- [Release run47820749938](https://github.com/LeweeLewee/NDX2-Controller/actions/runs/47820749938):
  133native tests, six additional iOS26 trust tests, unsigned device archive and
  signed live-beta upload passed. Later commits are documentation only.
- Apple build **427f8e60-4f33-415a-b35e-c6577a7cb97a** visibly shows **Testing**.
  What to Test saved; only existing Naim NDX2 Controller TestFlight internal group
  **c397cecc-a632-4ab6-bc5a-395b4d7bc2fc** assigned, one tester.
- Build46 was cancelled before upload; do not look for it on the phone.
- User accepts build47 animation/navigation and confirms saved-status error gone.
  Quiet water accepted; voice quality provisional. User will report ordinary-use
  issues after a couple of days. No immediate release is required.

## Preservation and verification scope

The app checkout was clean at start of this audit. Its source/tag and existing
release documents were already pushed. Source directories ios/tools/tests/.github/
deployment are unchanged from the released commit at closeout.

The original local/river-stone-repo checkout is an older, intentionally dirty
prototype with substantial uncommitted/untracked historical work. It was inspected
read-only and must not be reset, cleaned, staged wholesale or mistaken for the app.
Its local state is not claimed backed up to GitHub. Worktree/source mapping is in
the handover. No Pi, credentials, player, pairing, fallback or hardware was changed.

The separate local/river-stone-shell-repo checkout was clean but had two local
hardware commits ahead of its remote tracking main at audit:13092c1 and d72ef1f
(shellv7/packv5). These are outside this software closeout and were left untouched.
Check its current Git status before continuing hardware work; do not infer that
the earlier chat handover's v6 geometry remains the latest physical design.

Native artifacts were previously downloaded and checksum-verified. They are in
ignored local/voice-refinement/native47 and tls47 within the app checkout; upstream
GitHub artifacts expire14December2026. Durable test counts, digests, source, visual
findings and user acceptance are committed in
[voice-search-refinement.md](still-water/voice-search-refinement.md). Raw captures,
private host evidence and credentials intentionally remain outside Git.

This is a source/documentation closeout, not a fresh live-health check or disaster
recovery exercise. Re-establish read-only Pi/HA/NDX health when work resumes.

Closeout checks passed: archived continuation text identical to its former HEAD
version; all relative links in changed/current Markdown resolve (historical archive
excluded from link revalidation); no source-directory delta from release a474da7;
accepted search-policy SHA256 matches the deployment record; only local/.gitkeep is
tracked under local/; operator index is ignored; no high-confidence API-key/private-key
markers in changed documentation; git diff whitespace check clean. This is scoped
document hygiene, not a comprehensive secret-history or security audit.

README and AGENTS now route app work to the current handover. A documentation-only
pointer is published on main at 9d78cd30a570c32e060744d851debd75d8007881 so a fresh
default checkout selects the correct software branch. No old dirty prototype or
local hardware changes are included in that publication. GitHub artifact expiry does not erase the committed
release provenance and acceptance record, but raw local evidence needs the owner's
normal workspace backup if this computer is replaced.

Final remote check, 8 December 2026: GitHub main points to 9d78cd3 and the software
closeout content is published as 4dca813 on codex/still-water-live-beta. The released
tag still points to a474da7. App and documentation-index checkouts are clean; there
is no application source delta from build 47. The hardware checkout remains clean
at d72ef1f with its two hardware commits not included in GitHub main. Because main
now also contains this documentation-only pointer, reconcile that branch normally
before any later hardware push; never force-push or discard either side.

## Restart in a new chat

Use this request:

> Continue Still Water from LeweeLewee/NDX2-Controller branch
> codex/still-water-live-beta. Read AGENTS.md, docs/continuation-prompt.md and
> docs/open-issues.md. Accepted TestFlight build47.1.0 is the baseline. Inspect
> Git/local state before editing; preserve the existing phone pairing, Pi bridge
> and Windows fallback. Do not use the old dirty prototype checkout or deploy
> speculative changes. I will provide any new test observations.
