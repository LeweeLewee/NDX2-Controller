# Read-only music discovery jobs

Native Find can send typed text or an on-device transcript to the existing Responses-based music discovery service. This produces a short listening brief and up to three catalogue search choices with reasons, explicit constraints and warnings. It does not select a track for playback, upload microphone audio, invent catalogue IDs, or treat model suggestions as verified catalogue results. After the user chooses a suggestion, native Find uses the existing `search` action with that query and kind. Literal catalogue search remains available independently.

## Authenticated v1 actions

All calls use the existing `/v1/request` endpoint and normal paired-device authentication. These are read-only actions, not command-journal mutations.

- `discover`: `{ "prompt": "More acoustic", "context": "Female vocals from the 1990s" }`. Prompt must be nonblank, at most 1000 UTF-8 bytes; optional context at most 3000 UTF-8 bytes. Response data is `{ "job_id": "<32 lowercase hex>", "status": "pending", "retry_after_ms": 1000 }`.
- `discovery_status`: `{ "job_id": "<returned id>" }`. Pending data has the same shape. Completed data is `{ "job_id": "...", "status": "completed", "result": { "summary": "...", "suggestions": [{ "query": "Tracy Chapman New Beginning", "kind": "albums", "reason": "A possible acoustic-led album to explore." }], "constraints": ["1990s", "Female vocals", "Acoustic"], "warnings": ["Recording attributes require verification."] } }`.
- Failed data is `{ "job_id": "...", "status": "failed", "error_code": "DISCOVERY_UNAVAILABLE" }`. Other job failure codes are `DISCOVERY_TIMEOUT` and `DISCOVERY_INVALID_RESPONSE`; raw upstream errors are never returned.

Kinds are `artists`, `albums`, `tracks` or `playlists`. There may be zero suggestions when a clarification is needed or the request is not musical; display the summary and invite another input. Reasons express suggestions, not measured audio properties. Keep the previous brief and explicit constraints as the context for a refinement, and discard that context when the user starts a new request. Selecting a query does not authorize autoplay.

Summary is at most 1000 UTF-8 bytes. There are at most three distinct query/kind choices (query 256 bytes, reason 600 bytes), eight constraints (128 bytes each) and four warnings (256 bytes each). The whole sanitized result is at most 24000 serialized bytes, below the existing response envelope limit. Unknown model fields are discarded; malformed fields, duplicate choices, refusal/incomplete output and oversized output are not usable results.

Normal rejected-envelope errors include `NOT_CONFIGURED`, `DISCOVERY_BUSY`, `DISCOVERY_NOT_FOUND`, `INVALID_ARGUMENT` and `REQUEST_ID_CONFLICT`. Do not interpret discovery/provider failure as a bridge disconnection. Offer literal catalogue search. Do not automatically resubmit a failed job. If retrying a potentially lost start response, reuse the same request ID and arguments to avoid a duplicate provider call while the job is retained.

## Responsiveness and lifecycle

The server remains single-worker and retains its existing authentication, revocation and player-command serialization. Starting or polling discovery only performs bounded in-memory work. A separate single daemon worker calls the text provider and an independently owned public-catalogue client without accessing the vault, user library session, shared catalogue adapter or Naim. It never holds the HTTPS, vault or transport lock during an upstream request.

The Responses network timeout is 25 seconds; a job stops yielding results after 35 seconds. Native follows the bounded server hint (250–2000 ms, default 1000 ms), using its existing short HTTP timeout and unchanged 40-second overall limit. The current bridge hints 250 ms for the first two seconds and 750 ms thereafter. Discard stale UI responses after navigation/new-input generation changes. Cancellation of UI polling does not start another provider call or cancel the running network operation. If a worker runs past its deadline, a late result is discarded and another worker is not launched until it exits.

Jobs are volatile, owned by the authenticated device, expire 120 seconds after creation, and are limited to eight retained records and one active request globally. No prompt/context is persisted or logged. Revoked devices cannot poll or start jobs because the normal endpoint authenticates every call. A phone cannot read another phone's job. Restart loses jobs; report this without silently resubmitting. Existing pairing and Windows fallback are unchanged.

## Pi configuration and fixtures

The Pi entry point optionally reads `OPENAI_API_KEY` from `openai.env` in the existing private state directory. The operator must provision this outside Git/package artifacts with owner-only access. Missing configuration leaves discovery unavailable while ordinary catalogue search and control continue. No key is created, copied, or rotated by this code. The performance candidate uses pinned `gpt-5.4-mini-2026-03-17` for new requests and `gpt-5.4-2026-03-05` whenever a previous brief is supplied, with low reasoning when catalogue validation is configured, `store: false`, strict JSON schema, no tools and no automatic retry.

FixtureService supplies deterministic completed suggestions, with `fixture: true` in the normal envelope. Fixture results are not evidence of live music relevance. The old desktop transcription helper is not exposed by either new action; microphone audio remains on the iPhone.

## Validation and remaining acceptance

Offline tests cover strict result/input bounds, exact-target and refinement instructions, request-id reuse/conflict, ownership, expiry, capacity, timeouts, late-result handling, sanitized failures, optional Pi provider injection, deterministic fixtures and unchanged playback authority. A local synthetic TLS test holds the provider blocked while snapshot and status succeed, then revokes the paired client and verifies polling is denied.

The full offline Python suite passed **213 tests**, including ten discovery job/contract tests and the focused recommendation policy checks. Native validation at e6d7df0 passed 112 simulator tests, six iOS 26 TLS tests and the unsigned device archive check in run 47680799788. Discovery ready, clarification, error and refinement screenshots were inspected. These results do not establish phone acceptance or live model compliance.

Initial implementation was offline-only. On 6 December the user-authorized replacement key was provisioned on the Pi and the service was deployed; live quality evaluation is recorded separately in music-discovery-live-restoration-2026-12-06.md. The [20-query baseline](music-selection-api-evaluation-2026-12-06.md) remains the live acceptance matrix: repeat exact targets and artist qualifiers, punctuation/diacritics, ambiguity, mood/era/acoustic/instrumental constraints, contextual refinements and no-result handling. Evaluate model plans separately from catalogue resolution; returned titles alone cannot prove constraint satisfaction. Phone rendering and usability require the native integration build.

The implementation keeps the existing Responses integration and uses the documented [structured output format](https://developers.openai.com/api/docs/guides/structured-outputs) and [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create), checked 6 December 2026.

## Editing the search policy without a release

The Pi reads optional `music-search-prompt.txt` from its private state directory at
**each new search**. In Home Assistant Terminal this is
`/app_configs/local_still_water_bridge/private/music-search-prompt.txt`; inside the
bridge it is `/config/private/music-search-prompt.txt`. It contains plain UTF-8
instructions, never credentials. The deployed initial file matches the reviewed
built-in policy. The accepted 6 December English-prose refinement is versioned in
`docs/music-search-policies/2026-12-06-english-prose.txt`; it preserves music names
in their original language. Its live SHA256 is
`5c96979cfb79f329ef1d04ef5b739c2780b3df94aa6d39fb377fd36082b9681b`. The live prompt-only constraint candidate was rolled back after
quality evaluation; changing a file safely does not guarantee good recommendations. Editing it requires neither a TestFlight release nor a bridge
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

## Catalogue validation before presenting a suggestion

The Pi additionally requests structured work-title and artist fields from the model.
These internal fields and any model-supplied identifiers are not sent to the phone.
A separately owned TIDAL client uses application credentials only to resolve at most
three candidates. It matches normalized title and credited artist; the first nonempty
search result is not sufficient. Harmless punctuation/diacritics and recognized edition
suffixes can match, while unrelated works, performers and live/acoustic variants are
not silently substituted. Accepted search queries derive from observed metadata.

Supported explicit numeric year/decade ranges are checked against catalogue release
dates. Current user wording takes precedence over inherited preferences; incidental
dates in an earlier assistant summary are not user constraints. Missing dates do not
prove era compatibility. Catalogue release dates may describe editions, so the result
does not claim universal original-release verification. Mood, energy, acoustic character
and vocal content remain suggestions without audio verification.

Validation has an eight-second budget within the existing overall job lifetime, with
short capped catalogue reads and no retries. The model has a bounded 3,000-token budget
for reasoning and its internal plan. Rejected or unavailable candidates are omitted
with a concise explanation. Clarification questions retain their context. Neither the
model nor this metadata verifier can issue playback, collection or queue commands.

Verified AI recommendations currently support artists, albums and tracks. Playlist
Library browsing and literal playlist catalogue search remain available; the model
is told to direct playlist requests there rather than invent a verified playlist.


## Search-stage diagnostics

Completed job status may include integer `timings_ms`: `model_ms`, `catalogue_ms`,
`fast_path_ms`, `provider_total_ms`, `job_total_ms`, `bridge_overhead_ms`, and
`ready_wait_ms`. The last measures completion-to-status-pickup delay, not time
spent polling while the provider was still working. Route is bounded to `ai`,
`catalogue` or `cache`. No request text or credentials are included. Older clients
may ignore these additive fields.

The native Connection page records the last completed search's elapsed time and
stages. Its client/connection remainder subtracts job duration and completed-result
pickup from elapsed time; overlapping poll sleeps must not be added to model time.
These are diagnostics, not a claim of independently synchronized distributed clocks.
Desktop test timings and native simulator checks do not establish physical-phone
latency. Failed/cancelled jobs do not replace the last completed diagnostic.


## Exact names, refinements and reuse

The deployed implementation first checks explicit artist names and album/track titles
with credited artists against the catalogue. Bare names qualify only when the
identity is unambiguous; lower-ranked artist collisions and ambiguous works go to
intent interpretation. Live/acoustic/performance variants are not silently treated
as an original recording. Exact checks have a three-second budget; no partially
checked multi-category result is accepted. Existing identity and era checks remain.

A narrow wholly comparative request without any previous brief or named starting
point is clarified before either model is called. Titles such as More Than Words,
explicit artist/track requests, genre/named references and standalone descriptions
are not intercepted. The diagnostic route remains `ai` for this interpretation
pipeline; `model_ms: 0` correctly distinguishes local preflight clarification.

Verified nonempty results may be reused for120seconds, bounded to32 entries in
memory. The key includes full context, normalized request, effective model and
current policy text; policy edits invalidate reuse. No failed/unverified/empty plan
is cached. This does not authorize reuse of player freshness, IDs or mutations.

The deployed hybrid responds to observed smaller-model context loss by retaining
the full model for every supplied brief. The final 6 December comparison is recorded
in [the live evaluation](music-discovery-live-restoration-2026-12-06.md); phone voice
quality is provisionally accepted. Faster timings alone do not establish musical
fit. See [current status](current-software.md) for the released native integration.
