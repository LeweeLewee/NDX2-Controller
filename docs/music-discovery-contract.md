# Read-only music discovery jobs

Native Find can send its reviewed typed text or on-device transcript to the existing Responses-based music discovery service. This produces a short listening brief and up to three catalogue search choices with reasons, explicit constraints and warnings. It does not select a track for playback, upload microphone audio, invent catalogue IDs, or treat model suggestions as verified catalogue results. After the user chooses a suggestion, native Find uses the existing `search` action with that query and kind. Literal catalogue search remains available independently.

## Authenticated v1 actions

All calls use the existing `/v1/request` endpoint and normal paired-device authentication. These are read-only actions, not command-journal mutations.

- `discover`: `{ "prompt": "More acoustic", "context": "Female vocals from the 1990s" }`. Prompt must be nonblank, at most 1000 UTF-8 bytes; optional context at most 3000 UTF-8 bytes. Response data is `{ "job_id": "<32 lowercase hex>", "status": "pending", "retry_after_ms": 1000 }`.
- `discovery_status`: `{ "job_id": "<returned id>" }`. Pending data has the same shape. Completed data is `{ "job_id": "...", "status": "completed", "result": { "summary": "...", "suggestions": [{ "query": "Tracy Chapman New Beginning", "kind": "albums", "reason": "A possible acoustic-led album to explore." }], "constraints": ["1990s", "Female vocals", "Acoustic"], "warnings": ["Recording attributes require verification."] } }`.
- Failed data is `{ "job_id": "...", "status": "failed", "error_code": "DISCOVERY_UNAVAILABLE" }`. Other job failure codes are `DISCOVERY_TIMEOUT` and `DISCOVERY_INVALID_RESPONSE`; raw upstream errors are never returned.

Kinds are `artists`, `albums`, `tracks` or `playlists`. There may be zero suggestions when a clarification is needed or the request is not musical; display the summary and invite another input. Reasons express suggestions, not measured audio properties. Keep the previous brief and explicit constraints as the context for a refinement, and discard that context when the user starts a new request. Selecting a query does not authorize autoplay.

Summary is at most 1000 UTF-8 bytes. There are at most three distinct query/kind choices (query 256 bytes, reason 600 bytes), eight constraints (128 bytes each) and four warnings (256 bytes each). The whole sanitized result is at most 24000 serialized bytes, below the existing response envelope limit. Unknown model fields are discarded; malformed fields, duplicate choices, refusal/incomplete output and oversized output are not usable results.

Normal rejected-envelope errors include `NOT_CONFIGURED`, `DISCOVERY_BUSY`, `DISCOVERY_NOT_FOUND`, `INVALID_ARGUMENT` and `REQUEST_ID_CONFLICT`. Do not interpret discovery/provider failure as a bridge disconnection. Offer literal catalogue search. Do not automatically resubmit a failed job. If retrying a potentially lost start response, reuse the same request ID and arguments to avoid a duplicate provider call while the job is retained.

## Responsiveness and lifecycle

The server remains single-worker and retains its existing authentication, revocation and player-command serialization. Starting or polling discovery only performs bounded in-memory work. A separate single daemon worker calls the text provider without accessing the vault, library session, catalogue adapter or Naim. It never holds the HTTPS, vault or transport lock during an upstream request.

The Responses network timeout is 25 seconds; a job stops yielding results after 35 seconds. Native may poll every second using its existing short HTTP timeout, with an overall wait limit above 35 seconds. Discard stale UI responses after navigation/new-input generation changes. Cancellation of UI polling does not start another provider call or cancel the running network operation. If a worker runs past its deadline, a late result is discarded and another worker is not launched until it exits.

Jobs are volatile, owned by the authenticated device, expire 120 seconds after creation, and are limited to eight retained records and one active request globally. No prompt/context is persisted or logged. Revoked devices cannot poll or start jobs because the normal endpoint authenticates every call. A phone cannot read another phone's job. Restart loses jobs; report this without silently resubmitting. Existing pairing and Windows fallback are unchanged.

## Pi configuration and fixtures

The Pi entry point optionally reads `OPENAI_API_KEY` from `openai.env` in the existing private state directory. The operator must provision this outside Git/package artifacts with owner-only access. Missing configuration leaves discovery unavailable while ordinary catalogue search and control continue. No key is created, copied, or rotated by this code. The current candidate uses pinned `gpt-5.4-2026-03-05` with reasoning disabled, `store: false`, strict JSON schema, no tools and no automatic retry.

FixtureService supplies deterministic completed suggestions, with `fixture: true` in the normal envelope. Fixture results are not evidence of live music relevance. The old desktop transcription helper is not exposed by either new action; microphone audio remains on the iPhone.

## Validation and remaining acceptance

Offline tests cover strict result/input bounds, exact-target and refinement instructions, request-id reuse/conflict, ownership, expiry, capacity, timeouts, late-result handling, sanitized failures, optional Pi provider injection, deterministic fixtures and unchanged playback authority. A local synthetic TLS test holds the provider blocked while snapshot and status succeed, then revokes the paired client and verifies polling is denied.

The full offline Python suite passed **199 tests**, including ten discovery job/contract tests and the focused recommendation policy checks. Native validation at e6d7df0 passed 112 simulator tests, six iOS 26 TLS tests and the unsigned device archive check in run 47680799788. Discovery ready, clarification, error and refinement screenshots were inspected. These results do not establish phone acceptance or live model compliance.

Initial implementation was offline-only. On 6 December the user-authorized replacement key was provisioned on the Pi and the service was deployed; live quality evaluation is recorded separately in music-discovery-live-restoration-2026-12-06.md. The [20-query baseline](music-selection-api-evaluation-2026-12-06.md) remains the live acceptance matrix: repeat exact targets and artist qualifiers, punctuation/diacritics, ambiguity, mood/era/acoustic/instrumental constraints, contextual refinements and no-result handling. Evaluate model plans separately from catalogue resolution; returned titles alone cannot prove constraint satisfaction. Phone rendering and usability require the native integration build.

The implementation keeps the existing Responses integration and uses the documented [structured output format](https://developers.openai.com/api/docs/guides/structured-outputs) and [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create), checked 6 December 2026.

## Editing the search policy without a release

The Pi reads optional `music-search-prompt.txt` from its private state directory at
**each new search**. In Home Assistant Terminal this is
`/app_configs/local_still_water_bridge/private/music-search-prompt.txt`; inside the
bridge it is `/config/private/music-search-prompt.txt`. It contains plain UTF-8
instructions, never credentials. The deployed initial file matches the reviewed
built-in policy. Editing it requires neither a TestFlight release nor a bridge
rebuild/restart. A search already running finishes with its original policy.

Keep a dated copy before editing. Write the replacement as `music-search-prompt.txt.next`,
then rename it over the live file in the same directory after reviewing the complete
text. Keep mode 0600. Atomic replacement prevents a partial save being read as a valid
short policy. Evaluate the standard 20-query matrix after meaningful changes; save
both the policy revision and results before promoting it. Restore the dated copy
atomically to roll back. Syntax validation cannot establish recommendation quality.

The file must be a regular, non-symlink UTF-8 file of 1–16384 bytes with nonblank
content and no control characters except tab/newlines. Missing, unreadable or invalid
edits retain the last valid policy in memory. At process startup, when no valid file
has yet been loaded, the built-in policy is the fallback. A restart does not preserve
an earlier in-memory version, so dated backup files remain the rollback mechanism.

The response schema, input/output limits, model, credentials, timeouts, authentication
and playback authority remain application code/configuration. Prompt changes cannot
add a playback tool or bypass paired-device checks. New UI or protocol capabilities
may still require an app update; musical wording and recommendation policy do not.
