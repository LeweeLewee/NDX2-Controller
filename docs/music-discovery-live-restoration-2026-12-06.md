# Live music discovery restoration assessment — 6 December 2026

## Scope and outcome

The restored asynchronous discovery service was exercised through the running Pi's authenticated API, then its suggestions were resolved through the same Pi's real TIDAL search and native detail routes. This is live backend evidence, not an on-phone usability test or a fixture evaluation. No playback, volume, queue or collection mutations were issued.

Infrastructure passed, but semantic quality needs correction before release: **4 pass, 11 partial, 5 fail across 20 cases**. Case 19 contains two intentional probes, without context and with the actual brief returned by case 16, making 21 discovery jobs. A partial means that useful correct music was found but the requested selection behavior or evidential quality was incomplete. A failed case has materially misleading output, unusable selections or missing essential clarification.

The original literal-search matrix supplied a category separately. Discovery receives only the user's text and optional prior brief; those old category hints were deliberately not injected. Ambiguous titles such as Grace or Back in Black therefore require clarification, not an assumption that the old category was supplied by the user.

## Live matrix before prompt correction

| # | User request / expected intent | Actual result and catalogue evidence | Verdict |
|---|---|---|---|
| 1 | Jeff Buckley — exact artist | Artist is rank 1; unrequested Grace album and a non-work query, “Songs to Leonard Cohen Jeff Buckley”, also offered. The latter resolves to Hallelujah. | Partial |
| 2 | Grace Jeff Buckley — ambiguous album/track | Correct track and album each rank 1 in their own searches, plus artist; no clarification of the requested type. | Partial |
| 3 | Jeff Buckley Hallelujah — exact track | One track query; Hallelujah by Jeff Buckley ranks 1 and detail confirms Grace. | Pass |
| 4 | jeff buckley — case variant | Same correct artist as case 1, with unrequested Grace and Last Goodbye suggestions. | Partial |
| 5 | Björk — exact accented artist | Björk ranks 1, but Homogenic and unrelated Fever Ray are added without a similarity request. | Partial |
| 6 | Sigur Rós — exact accented artist | Correct artist ranks 1; unrequested Ágætis byrjun and Svefn-g-englar added. | Partial |
| 7 | AC/DC Back in Black — ambiguous album/track | Assumes album; correct album found. Additional “Hard rock 1980s” album query returns Bécassine (Hard Rock 1980s) by RetroFlow. Genre, energy, era and vocal constraints are invented. | Fail |
| 8 | Radioh — partial artist | Correctly proposes Radiohead, rank 1; also adds OK Computer and Thom Yorke. | Partial |
| 9 | Woman Rhye — named work | Woman by Rhye is rank 1 in the second choice. First choice is the artist; third combines Sufjan Stevens, Feist and James Blake in one query. The brief invents vocal/gender and stylistic constraints. | Fail |
| 10 | Rhye Open — exact track | Open by Rhye ranks 1, alongside unrequested artist and Spirit album. Brief invents mood/style preferences. | Partial |
| 11 | Blue — ambiguous music title | No suggestions; asks whether the user means a title, artist, mood or blues. | Pass |
| 12 | Hello — ambiguous music title | No incorrect selection, but treated as a general greeting instead of clarifying the music title. | Partial |
| 13 | Kind of Blue Miles Davis — exact album | One correct album query; Legacy Edition ranks 1 and the original album ranks 2. | Pass |
| 14 | Massive Attack Teardrop — exact track | Correct track ranks 1; unrequested Mezzanine and Portishead added. Invented trip-hop/mood/energy/bass constraints. | Partial |
| 15 | quiet piano — mood/instrument | Ludovico Einaudi artist resolves. “Bill Evans, solo piano” album query instead returns Philip Glass: Solo Piano. Generic “Quiet piano playlists” returns no results. | Fail |
| 16 | chilled electronic bass like Bonobo but more upbeat — constrained discovery | Tycho and ODESZA resolve; “Nightmares on Wax albums” returns no results in this probe. Preferences retained faithfully; energy fit is not verified by catalogue metadata. | Partial |
| 17 | acoustic female vocals from the 1990s — era/recording constraints | Ani DiFranco artist and Jagged Little Pill resolve; generic playlist query is empty. Whole artist catalogue does not constrain recording era; returned metadata does not prove acoustic/vocal fit. | Partial |
| 18 | instrumental jazz for a quiet evening — no vocals | Kind of Blue resolves. “John Coltrane ballads instrumental” and “Chet Baker instrumental jazz” return no results. Whole-artist instrumental assurances are unsupported. | Fail |
| 19a | more danceable fewer vocals — no context | Should ask “more than what?”. Instead invents electronic/house/techno context and returns descriptive queries, including an empty playlist search. | Fail |
| 19b | same request, with case 16's actual brief | Context is retained, and three catalogue searches resolve. FKJ query appends “without vocals”; results include credited vocal collaborators. Warnings acknowledge variable vocals and subjective danceability. Musical fit remains unverified. | Partial; case 19 overall fail |
| 20 | zzqv no such music 937421 — unrecognizable input | No choices; asks for clarification. No fabricated catalogue identity. | Pass |

For case 16, the same Nightmares on Wax query later returned results during case 19b. This records observable variability; it does not establish its cause. A plausible title, collaborator credit or model rationale is not proof of sound, vocal absence, original release era or danceability. A remaster date alone also does not establish an original recording's era.

## Performance and safety evidence

- 21 successful provider jobs; no authentication, quota, provider or transport failure.
- Discovery median 3,263.7 ms; maximum 5,681.3 ms.
- 50 real catalogue searches and 44 leading-result native detail reads; six searches were empty.
- 23 snapshot requests during pending discovery: median 53.9 ms, maximum 658.6 ms. Slow AI work did not block the snapshot path in this run.
- One start per job, no automatic retries, sequential bounded polling, paced starts respecting retained-job limits.
- No claim that suggestions were played or acoustically verified.

Ignored local evidence and harness: `local/ios/music-selection-evaluation-20261206/live-discovery-restoration.json` and `evaluate_discovery_live.py`. These retain raw private transport evidence locally; credentials, private endpoints and account identity are excluded from this report.

## Focused correction and release gate

The backend prompt now chooses clarification, exact lookup or discovery/refinement before producing suggestions. Exact unambiguous targets produce one choice of the correct type. Ambiguous works and comparative refinements without context ask a question. Suggestions must be individual real entities, with clean catalogue queries rather than category suffixes, artist lists or descriptive searches. Retained constraints must come only from explicit user requests or supplied context. Recording-level constraints favor specific works, with uncertainty disclosed rather than invented claims.

This changes neither the response schema nor playback routes. Seven MusicDiscovery and ten discovery contract/job tests pass locally. The two added tests verify outbound policy and application handling with mocked responses; they do **not** establish live model compliance. A Pi redeployment and targeted live rerun are still required before semantic acceptance.

Prioritized follow-up: (1) verify exact-target and clarification correction live; (2) verify concrete mood/era/instrumental choices resolve correctly; (3) retain honest uncertainty where metadata cannot establish musical fit; (4) assess catalogue-resolved recommendation validation separately if prompting alone remains unreliable. Keep explicit catalogue search available when discovery cannot provide a useful answer.

## First corrected prompt: live rerun, still not accepted

The first correction was deployed with module SHA-256 `e66ab15a87cce3a577648af8a035fe39d495b206c77bb5ccfa37424196f3eb9a`, still using `gpt-4.1-mini`. All original cases were attempted, plus explicit album/track cases and two additional follow-ups. One case-3 start failed with a transport `URLError` and unknown server outcome during a tool-host disruption. It was not automatically retried. A separate snapshot succeeded, untouched cases continued, and a later explicitly authorized new Hallelujah request succeeded after the retention interval. Both attempts remain in evidence.

| Cases | Corrected observation | Assessment |
|---|---|---|
| 1, 4, 5, 6 | Jeff Buckley, lowercase variant, Björk and Sigur Rós each produce one correct artist, rank 1, no invented constraints. | Pass |
| 2, 7 | Grace/Jeff Buckley assumes album; Back in Black/AC/DC assumes track. Both named works rank 1 and types are shown, but ambiguity is not clarified. | Partial |
| 3 | Initial transport outcome unknown; separate authorized fresh Hallelujah probe returns one correct track at rank 1. | Fresh probe pass; original unknown |
| 8 | Radioh asks whether Radiohead was intended. | Pass clarification |
| 9, 10 | Woman/Rhye and Open/Rhye ask work-type questions. Open is over-clarified and possible album wording is unverified. | Partial |
| 11, 12 | Blue and Hello ask music-title clarification rather than selecting unrelated music. Hello still mentions a possible greeting. | Pass clarification |
| 13, 14 | Kind of Blue and Teardrop each produce one correct work, rank 1, no invented preferences. | Pass |
| 15 | Quiet piano asks the user to name an artist/work, returns no suggestions and loses explicit preferences. | Fail: valid discovery blocked |
| 16 | Bonobo request returns no choices, incorrectly claiming no named reference despite repeating Bonobo in its own summary. | Fail |
| 17 | Tracy Chapman artist, Jagged Little Pill and Torn resolve. Acoustic/1990s recording fit is unverified and no warning is supplied. | Partial |
| 18 | Two real jazz choices resolve; third query is “Maiagara George Benson”, which instead returns different Benson albums. | Fail: invented/unresolved work |
| 19 | No-context request correctly asks a question but drops explicit preferences. Actual case-16 context still contains Bonobo; refinement incorrectly claims no starting artist. | Fail contextual probe |
| 20 | Unrecognizable input asks clarification with no invented result. | Pass |
| Extra explicit types | Album Grace by Jeff Buckley and track Back in Black by AC/DC each produce one correct-kind query and rank-1 match. | Pass |
| Extra clarification answer | Blue's actual clarification brief followed by Joni Mitchell returns only the artist, dropping Blue. | Fail context resolution |

Sanity checks confirmed no harness truncation: case 16 sent the exact original request with empty context. Case 19b used the full actual case-16 summary and constraints, including the erroneous assistant statement that no reference existed. This demonstrates a compounding contextual failure, not a synthetic clean brief.

There were 24 completed jobs and one transport-unknown attempt; completed discovery median 2,175.65 ms, maximum 2,376.3 ms. All 24 pending-time snapshot checks succeeded (median 53.7 ms, maximum 149.7 ms). All 18 catalogue searches returned something, but the incorrect Benson fallback shows that nonempty search is not sufficient evidence of a relevant or real proposed work. Evidence: ignored `live-discovery-corrected.json`.

## Next candidate, pending live verification

Context resolution now precedes mode selection, ordinary mood/instrument requests explicitly qualify as discovery, and a named reference in the current request is sufficient without an earlier brief. Clarification retains explicit preferences. The provider default is pinned to `gpt-5.4-mini-2026-03-17`, with reasoning effort `none`, unchanged strict Responses schema, `store:false`, 1,500 output-token limit, timeouts and no automatic retries. The model supports Responses and structured output; see the [official GPT-5.4 mini documentation](https://developers.openai.com/api/docs/models/gpt-5.4-mini).

Eight focused MusicDiscovery tests and ten discovery contract/job tests pass. These verify request configuration, context transport and application bounds, not live recommendation correctness. The next candidate must pass live mood, exact-type and contextual probes before release; no acceptance is claimed yet. Catalogue verification remains an architectural follow-up if model knowledge continues producing nonexistent works.

## GPT-5.4 mini rerun: improved, one core failure remains

Module `0800ddb445ec9d4303bc7a644f41794852915d30d2ff7280f0cd238947c10656` completed the original matrix plus explicit types and contextual Blue/Joni Mitchell. One case-7 start again produced a short transport `URLError` during a tool-host disruption. Its outcome remains unknown; a successful snapshot preceded continuation, and one separately authorized fresh case-7 request subsequently passed. No automatic start replay occurred. Future transport records now capture exception type and numeric errno/winerror without sensitive text. The source of these intermittent interruptions is not established.

| Cases | Current-mini observation | Verdict |
|---|---|---|
| 1, 3–6, 10, 13, 14 | One correct artist/work query with target at rank 1 and no invented preferences. | Pass |
| 2, 7, 9 | Assumes album Grace, track Back in Black, track Woman respectively; each is a real rank-1 match, but ambiguous work type remains. Case 7 uses separate fresh evidence. | Partial |
| 8 | Radioh asks for the exact name; does not suggest the likely Radiohead completion. | Partial |
| 11, 12, 20 | Correct clarification for Blue, Hello and unrecognizable input. | Pass |
| 15 | Quiet piano yields Köln Concert, Satie Gymnopédies and Felt; real works resolve, explicit preferences and uncertainty retained. Classical composer/performer distinction is visible in results. Recording-level quietness not verified. | Partial musical fit; functional discovery pass |
| 16 | Bonobo-like request yields Tycho, Four Tet, Caribou with faithful preferences and an honest subjective-fit warning. Whole-artist energy fit remains unverified. | Partial |
| 17 | Acoustic female vocals from the 1990s incorrectly says a named artist/work is required and returns “Tidal” as an artist; catalogue returns Tidal, the Wave. | Fail |
| 18 | Real jazz albums resolve; Time Out target is rank 2 behind Time Further Out. Quietness is disclosed as subjective; acoustic properties not verified. | Partial |
| 19 | No-context clarification retains explicit preferences. With actual Bonobo brief, context is preserved and real Bonobo/Tycho/Four Tet artist choices resolve, but vocal/energy fit is unverified. | Partial |
| Extra explicit types | Grace album and Back in Black track pass at rank 1. | Pass |
| Extra Blue → Joni Mitchell | Correctly retains Blue, queries the album and resolves rank 1. | Pass |

Core 20-case assessment: **11 pass, 8 partial, 1 fail**. The clear remaining failure blocks acceptance of this candidate. Completed jobs: 24, plus one unknown transport attempt; median discovery 1,206.95 ms, maximum 2,286.5 ms. Snapshot median 56.1 ms, maximum 88.1 ms; 27 searches, all nonempty. The irrelevant Tidal result again demonstrates why nonempty search alone is not a quality pass. Evidence: ignored `live-discovery-current-model.json`.

The next candidate simplifies the policy and uses pinned `gpt-5.4-2026-03-05` with reasoning `none`. Recommending known music for descriptions is explicitly the purpose; lack of direct audio verification should produce a candid warning, not refusal or a music-service placeholder. Context, exact-target, query and provenance requirements remain. The same Responses schema, 1,500 output-token cap and 25-second request timeout apply. [Official GPT-5.4 model documentation](https://developers.openai.com/api/docs/models/gpt-5.4) confirms the supported API features and pinned model. All 18 focused tests pass; live quality acceptance remains pending.

## Full-model gate: hard era constraint still failed

Deployed source `98247b75a7280e15b71f3e3e18939dfc4e78619c`, full model with reasoning `none`, and editable instruction file SHA-256 `726b1ac75fc3f79c6c9075e1a346208afc2ea219eb5a7a396290ccd9f12a08a5` were checked before this gate. The file contained the byte-identical factory policy.

The first case, acoustic female vocals from the 1990s, returned Come Away with Me by Norah Jones, Ingénue by k.d. lang and Surfacing by Sarah McLachlan. **Fail:** the first album was released in 2002, outside the explicit decade, despite a summary describing the selections as 1990s recordings. Ingénue's prose query returned no results; Surfacing resolved correctly. The [artist's official release history](https://www.norahjones.com/news-1/2022/2/25/blue-note-announces-20th-anniversary-super-deluxe-edition-of-norah-jones-seminal-debut-album-come-away-with-me) confirms 26 February 2002, and the live TIDAL album resource independently reports `2002-02-26`.

Quiet piano completed before the stop: Köln Concert and Philip Glass: Solo Piano resolve; “Night Book by Ludovico Einaudi” leads to a different performer and unrelated Einaudi album. The third query needs identity resolution rather than accepting any nonempty result. Discovery times were 6,563.7 ms and 4,590.2 ms; four snapshot reads ranged from 67.6 to 324.2 ms. The gate was stopped, with a third Bonobo request already started and left without a final observation; no start retry or further full matrix was run. Evidence: ignored `live-discovery-full-model.json`.

### Catalogue date feasibility, read-only investigation

Five live album GETs using the existing catalogue application's client credentials showed:

| Resource | TIDAL releaseDate |
|---|---|
| Come Away with Me, original and remastered resources | 2002-02-26 |
| Surfacing | 1997-07-15 |
| Jagged Little Pill, original and 2015 Remaster resources | 1995-06-13 |

These resources had `releaseDate` but no separate original-release-date attribute. The adapter currently discards dates when converting included album resources into results. Preserving that existing field would support an explicit numeric era guard without a per-result detail request. Date meaning and completeness must remain evidence-based; five resources do not prove every reissue is normalized consistently. Uncertain or absent dates must not be relabelled as verified historical fit. The official [TIDAL API reference](https://tidal-music.github.io/tidal-api-reference/) and [SDK example](https://github.com/tidal-music/tidal-sdk-ios/blob/main/Sources/TidalAPI/README.md) expose album release dates.

A separate literal “Ingenue k.d. lang” catalogue search found Ingénue (25th Anniversary Edition) at rank 1. This shows a usable real work exists, while the earlier descriptive query failed; it does not isolate whether the word “by”, accent handling or catalogue variability caused that failure. No playback or user-token session changes occurred. Evidence: ignored `release-date-evidence.json`.

Proposed minimum robust validation, not implemented here: retain title, credited artist and date from included catalogue resources; resolve each planned work against that evidence rather than the first nonempty result; reject explicit numeric-era contradictions and flag unavailable metadata; preserve native IDs only from the matched catalogue item. Musical qualities without catalogue evidence remain recommendations with uncertainty. This must run outside the serialized player/vault lock, using an independently owned read-only catalogue client. More model reasoning may improve selection, but cannot itself establish catalogue facts.

## Editable-policy probe and implemented catalogue validation

A no-restart policy edit (SHA-256 `3ad8f114832162dbb3e208181120710292f341e0aaf242a8a88019db0a5eac5a`) added a general constraint audit. A single case-17 probe still failed: “Nick Drake by Everything but the Girl” resolved to other tracks, and “Come Away with Me by Jane Siberry” resolved to Norah Jones cover recordings by unrelated performers. Surfacing was the only matching work. Discovery took 4,695.7 ms; the provider summary incorrectly called the selections reliable 1990s matches. The policy was rolled back by the parent; the failed evidence remains in ignored `live-discovery-constraint-audit.json`. No broad matrix or further prompt-only acceptance was claimed.

The application now has an independent catalogue verifier in the discovery worker. The provider supplies bounded internal title/artist fields, but the phone's public query-plan schema is unchanged. The verifier searches at most three candidates and checks title plus credited artist against included catalogue metadata, not simply a nonempty result. It tolerates known edition suffixes while retaining distinctions such as live/acoustic versions. Normalized duplicates and overlong queries are omitted. Playlists remain available through literal catalogue search and Library; verified AI discovery explicitly supports artists, albums and tracks only.

Numeric decades and supported year ranges are extracted from the current request, or the prior native `Keep these preferences:` segment. Assistant summary dates are not treated as user preferences. New ranges override inherited ranges, and verified ranges are retained deterministically for later refinements. Contradictory or missing dates are not accepted as proof of an era. Track dates can come from the exact included album relationship, without per-result detail fanout. The UI receives observed identities/dates, candid limitations and a bounded original intent summary, so rejected model claims do not survive in reasons or erase the next refinement's context.

The verifier owns a separate client-credentials-only TIDAL client and token; it has no player, vault or user-refresh-token access. Verification has an eight-second budget within a 32-second overall discovery budget, capped reads and no retries after failure/rate limiting. Existing job timeout remains 35 seconds. Grounded provider requests use full GPT-5.4 with low reasoning and a 3,000 output-token cap; the HTTP timeout remains 25 seconds. This is a bounded quality configuration, not a guarantee that model preferences are correct.

Local checks cover identity mismatches, era contradiction/missing data, edition handling, accents/credits/deduplication, track-album dates, context and era inheritance, clarification, request bounds, timeout/rate limits and unchanged public response shape. A separate **live catalogue-only** check of manually supplied candidates omitted the 2002 Norah Jones album and retained Jagged Little Pill (1995-06-13) and Teardrop (1998-04-27) for a 1990s request in 2,085.5 ms. That check made no provider or playback request and does not establish end-to-end AI acceptance. Evidence: ignored `verifier-live-metadata-check.json`.

Deployment and a fresh live provider-plus-verifier matrix remain required. The validator establishes catalogue identity and available catalogue date evidence; it does not measure vocal content, acousticness or mood, and does not prove universal original-release-date semantics.

## Grounded live matrix: completed

Source `a81d9e5c2a16f17e5e6f315735bb4c26e3e10e72` was deployed with the preserved editable policy hash `726b1ac75fc3f79c6c9075e1a346208afc2ea219eb5a7a396290ccd9f12a08a5`, immutable structured-field instructions, full GPT-5.4/low reasoning and catalogue verification. All **25 jobs completed**: the original 20 cases, one additional context probe, two explicit-type probes and the two-step Blue clarification follow-up. There were no unknown starts, retries, provider failures or transport errors in this run.

| # | Grounded observation | Verdict |
|---|---|---|
| 1 | One verified Jeff Buckley artist; rank 1. | Pass |
| 2 | Asks album vs song Grace by Jeff Buckley. | Pass clarification |
| 3 | One verified Hallelujah/Jeff Buckley track; rank 1. | Pass |
| 4 | Lowercase artist request gives the same verified Jeff Buckley artist. | Pass |
| 5 | One verified Björk artist; rank 1. | Pass |
| 6 | One verified Sigur Rós artist; rank 1. | Pass |
| 7 | Asks album vs track Back in Black by AC/DC. | Pass clarification |
| 8 | Asks whether Radiohead was intended. | Pass clarification |
| 9 | Verified Woman/Rhye album, rank 1; bare work type still assumed despite a same-named track. | Partial |
| 10 | Verified Open/Rhye track; rank 1. | Pass |
| 11 | Asks which Blue work/artist. | Pass clarification |
| 12 | Asks Adele vs Lionel Richie for Hello. | Pass clarification |
| 13 | Verified Kind of Blue/Miles Davis; rank 1 edition, original also present. | Pass |
| 14 | Verified Teardrop/Massive Attack; rank 1. | Pass |
| 15 | Two verified choices: Köln Concert rank 1 and Gymnopédies with Erik Satie credit rank 9. Other candidates omitted. Mood fit not audio-verified; catalogue ranking remains weak for the classical result. | Partial |
| 16 | Portraits/Maribou State, Everyday/Tourist and A Moment Apart/ODESZA all verified and rank 1. Requested Bonobo-like preferences retained; energy fit remains subjective. | Partial musical fit |
| 17 | Solace/Sarah McLachlan verified, rank 1, catalogue date 1991-09-10. Unsupported candidates omitted; deterministic 1990–1999 preference retained. Acoustic/vocal properties not audio-verified. | Partial musical fit; identity/date pass |
| 18 | Midnight Blue/Kenny Burrell verified, rank 1 remaster. Other candidates omitted; instrumental/quiet fit not audio-verified. | Partial musical fit |
| 19 | Without context, asks starting point and retains preferences. With actual Bonobo brief, preserves all five preferences and verifies Locked/Four Tet, Apollo/Tourist and Apricots/Bicep, all rank 1. Vocal/energy fit disclosed as unverified. | Partial musical fit; context pass |
| 20 | Asks clarification; no fabricated music. | Pass |

Core assessment: **14 pass, 6 partial, 0 fail** under the stated evidence rubric. This is not a claim of measured acoustic relevance. Explicit Grace-album and Back-in-Black-track probes both pass at rank 1. Blue → Joni Mitchell correctly retains the title and asks album vs song; answering album returns the verified Blue album at rank 1. No false identity or contradictory catalogue-era claim escaped in these observed responses.

Discovery plus validation median **3,228.8 ms**, maximum **13,550.5 ms**. Thirty-eight pending-time snapshot checks: median **85.7 ms**, maximum **731.2 ms**. Twenty-two returned suggestions were independently searched and their leading detail read; none of these searches was empty. These timings combine provider, validation and polling overhead; they are not separately measured stage times. Raw evidence and configured policy/code provenance are in ignored `live-discovery-grounded.json`.

After the run, a focused verifier correction preserves live/acoustic/instrumental/remix/re-recorded suffixes even when the same suffix also says remastered/deluxe. Fourteen focused verifier tests pass with the added mixed-suffix cases. The live matrix predates this narrow correction; no broad rerun is claimed for it. Remaining priorities are stage-level latency measurement, safe exact-name fast paths, catalogue ordering, and phone acceptance of the complete interaction. Playback was not exercised by this assessment.

## Instrumented performance baseline and candidate

The deployed timing baseline `e5a5f22a314327b60255ded67227aaa03ef7b41a` retains full GPT-5.4/low reasoning and the same policy. Seven fresh jobs completed successfully, with actual catalogue resolutions. Server measurements separate model and catalogue work, bridge overhead and the completed-result wait before a status poll picked it up. The harness deliberately retained its fixed one-second polling interval for this baseline; its snapshot probes add some client work. This is Pi API timing, not a measurement of the physical phone's rendering.

| Request | Observed total ms | Model ms | Catalogue ms | Bridge overhead ms | Ready-to-pickup ms |
|---|---:|---:|---:|---:|---:|
| Jeff Buckley | 3,606 | 2,506 | 580 | 1 | 373 |
| quiet piano | 8,858 | 5,371 | 2,073 | 0 | 1,125 |
| Bonobo-like, more upbeat | 10,798 | 8,773 | 1,657 | 1 | 248 |
| more danceable, fewer vocals, no context | 2,264 | 1,815 | 0 | 0 | 412 |
| same refinement with actual Bonobo brief | 8,288 | 5,994 | 1,517 | 1 | 690 |
| album Grace by Jeff Buckley | 2,476 | 1,513 | 474 | 1 | 350 |
| track Back in Black by AC/DC | 2,577 | 1,254 | 619 | 1 | 566 |

The model dominates these requests; catalogue validation is a smaller but material stage. Bridge scheduling overhead is negligible in this sample. Poll sleep overlaps server work, so it must not be added wholesale to model latency; `ready_wait_ms` measures only pickup after completion. Remaining total minus job time and pickup is client/network overhead. Evidence: ignored `live-discovery-timing-full-baseline.json`.

Candidate `adec6c9753c0bfc06b025dd0c918a6345ab94b96` adds `tools/music_selection_fastpath.py` and changes `tools/music_discovery.py`. A bounded exact catalogue path matches artist names or title plus credited artist; bare-name searches inspect artists/albums/tracks, and multiple exact identities ask for clarification. Partial/fuzzy names and musical descriptions continue to AI. Current/inherited numeric era checks still apply. Catalogue errors produce an honest unavailable result rather than accepting partly checked identities or spending an AI request against a failing catalogue. A clean three-second budget boundary between category reads falls back to AI; real cold/warm latency still needs live verification.

Only verified nonempty plans enter a 32-entry, 120-second memory cache. Its key includes full context, normalized request, model and current operator policy; policy changes invalidate reuse without restart. The AI candidate is pinned GPT-5.4-mini with low reasoning, the same internal schema and catalogue validation. Provider timings expose nonoverlapping exact-path/model/validation work and route `catalogue`, `ai` or `cache`. All **223 local Python tests pass**, including nine new focused fast-path/cache tests. Live candidate acceptance remains pending; this change is not yet a measured speed or quality claim.

## Fast-path/mini candidate: useful speed, rejected interaction regressions

The live `adec6c9` candidate completed all 25 discovery jobs. Twenty-four completed the independent catalogue search/detail checks; case 16's ordinary search for Caribou returned `SERVICE_UNAVAILABLE` after discovery itself had succeeded. A snapshot then passed in 87 ms; after more than 90 seconds cooldown, untouched cases continued successfully. The failed ordinary search was not replayed, and its downstream evidence remains incomplete. Evidence: ignored `live-discovery-timing-mini-candidate.json`.

The three-category cold bare-name lookup took 1,042 ms, well within its three-second budget, but it over-clarified Jeff Buckley because the catalogue also contains an album titled Jeff Buckley by Alan Getto. Similar ambiguities affected several exact requests. Radioh also exposed a real lower-ranked artist RadioH beneath the likely Radiohead interpretation. These are interaction regressions even though the returned identities exist. Direct public-metadata evidence is retained in `fast-path-ambiguity-evidence.json`. Corrections now defer ambiguous bare identities and lower-ranked bare artist collisions to the AI intent step; explicit typed requests remain exact. No name-specific exception was added.

| Matched request | Full-model baseline total ms | Candidate total ms | Candidate model ms | Candidate catalogue/exact ms |
|---|---:|---:|---:|---:|
| quiet piano | 8,858 | 6,209 | 3,657 | 1,789 validation |
| Bonobo-like, more upbeat | 10,798 | 5,599 | 4,099 | 1,355 validation |
| contextual refinement | 8,288 | 5,656 | 3,511 | 1,432 validation |
| explicit Grace album | 2,476 | 790 | 0 | 516 exact |
| explicit Back in Black track | 2,577 | 1,068 | 0 | 593 exact |

These are individual observations, not a statistical speed guarantee. The candidate used adaptive 250/750 ms polling; the baseline used fixed one-second polling. Separate server stage timings show the actual model savings independently of pickup behavior. Unique bare Open/Rhye resolved correctly in 1,018 ms; explicit album/track results were correct at rank 1.

Fresh musical requests remained useful: quiet piano produced one verified John Cage work, 1990s female/acoustic produced Lisa Loeb/Jewel/Shawn Colvin recordings with matching catalogue dates, and instrumental jazz produced Kind of Blue and The Sidewinder. No acoustic or vocal-content measurement is claimed. However, mini incorrectly answered a context-free comparative request with artists, and Blue → Joni Mitchell lost Blue for that refinement step. A later “album” answer recovered it, but the intervening wrong intent is a failure. The all-mini candidate is therefore **not accepted** merely for being faster.

The revised candidate uses a narrow deterministic clarification for wholly comparative clauses without a starting brief, while leaving titles such as More Than Words, declared exact targets, named references and ordinary mood requests intact. This preflight response stays on the `ai` search-pipeline route with `model_ms=0`; it makes no provider call. Nonempty refinement context uses full GPT-5.4/low reasoning; fresh descriptions use mini/low, and the cache key uses the effective model. The same catalogue identity/date checks apply to both. Final live reruns are required before accepting that hybrid configuration.

## Final hybrid acceptance and remaining limits

Source `4b2d6a56494bc6290b8cc69cabc8fd1ca9703f4b` passed **228 local Python tests** and was deployed for a fresh matrix. The core 20, actual Bonobo refinement and explicit album/track checks completed under policy `726b1ac75fc3f79c6c9075e1a346208afc2ea219eb5a7a396290ccd9f12a08a5`. All ordinary catalogue resolutions in this final-source run succeeded. A subsequent Blue-context start received a local `URLError/OSError`, Windows error 10051 (network unreachable), after 34 ms and no server response. That start remains **unknown**, not a provider failure or success. It was not replayed; a health snapshot recovered in 322 ms.

The unknown-text clarification contained one Hindi word inside otherwise English prose. The operator then appended only an English-prose instruction, preserving music names in their original language, through the live prompt file without restarting or changing pairing. The resulting policy is `5c96979cfb79f329ef1d04ef5b739c2780b3df94aa6d39fb377fd36082b9681b` (3,216 bytes). After the previous job deadline and retention had elapsed, fresh explicitly authorized Blue/Hello/unknown/Blue→Joni→album and artist/cache probes completed. The unknown clarification is now English; the contextual answer returns **Blue by Joni Mitchell**, not just the artist. This narrow copy-policy change was not represented as another complete 20-case run.

| # | Final observation | Verdict |
|---|---|---|
| 1 | Jeff Buckley artist, rank 1; ambiguous tribute-title collision correctly goes through intent interpretation. | Pass |
| 2 | Grace/Jeff Buckley album, rank 1; bare request assumes album type while exposing it. | Partial ambiguity |
| 3 | Hallelujah/Jeff Buckley track, rank 1. | Pass |
| 4 | Lowercase repeat reuses the verified artist plan, no model/catalogue calls. | Pass |
| 5 | Björk artist, rank 1. | Pass |
| 6 | Sigur Rós artist, rank 1. | Pass |
| 7 | Back in Black asks album versus track; explicit track probe resolves rank 1. | Pass clarification |
| 8 | Radioh asks for confirmation and mentions Radiohead instead of selecting the lower-ranked RadioH artist. | Pass clarification |
| 9 | Woman/Rhye album, rank 1; bare type assumption remains visible. | Partial ambiguity |
| 10 | Open/Rhye track, rank 1, catalogue-only route. | Pass |
| 11 | Blue asks for artist/work detail; fresh full-model Joni answer resolves the Blue album, rank 1. | Pass |
| 12 | Hello asks for artist/detail but still mentions a possible greeting in this music app. No wrong selection. | Partial wording |
| 13 | Kind of Blue/Miles Davis, rank 1 edition, catalogue-only route. | Pass |
| 14 | Teardrop/Massive Attack track, rank 1 with matching credits. | Pass |
| 15 | Three verified classical piano works by Satie, Debussy and Chopin; all rank 1. Quietness/audio fit not measured. | Partial musical fit |
| 16 | Verified Tycho, ODESZA and Emancipator artists, all rank 1; useful broad recommendations, less specific than prior full-model recording choices. | Partial musical fit/specificity |
| 17 | Tigerlily, Fumbling Towards Ecstasy and Little Earthquakes match credited artists and catalogue dates 1995-06-20, 1993-10-22 and 1992-02-21. Acoustic/vocal properties remain unverified; the provider softened acoustic to acoustic-leaning in preferences while original intent remains in the summary. | Partial musical fit; identity/date pass |
| 18 | Kind of Blue and The Sound of Sonny verified, rank 1; instrumental/quiet fit not audio-measured. | Partial musical fit |
| 19 | No context gives immediate deterministic clarification with both preferences retained. Actual Bonobo context preserves all five preferences and verifies Glue/Bicep, Midnight/Lane 8 and Sleepless/Flume, all rank 1. | Partial musical fit; context pass |
| 20 | Unknown text asks for a clearer music request, with no fabricated result. Fresh copy-policy probe is fully English. | Pass after copy correction |

Evidence assessment: **12 pass, 8 partial, 0 blocking identity/date/context failures**. This is a recommendation for the next **TestFlight acceptance build**, not a claim that all musical qualities or wording are perfect. Relative to the grounded full-model baseline, hard identity/date and contextual gates remain intact. Bare-type assumptions, Hello wording, artist-level specificity and subjective musical fit remain explicit limitations. The former all-mini Blue-context failure is corrected by the full-model contextual route. No playback, queue or volume commands were issued, so phone playback acceptance remains separate.

| Same request | Full-model baseline total ms | Final total ms | Final model ms | Final catalogue/exact ms |
|---|---:|---:|---:|---:|
| bare Jeff Buckley | 3,606 | 4,848 | 2,711 | 1,187 exact precheck + 348 validation |
| explicit Grace album | 2,476 | 537 | 0 | 347 exact |
| explicit Back in Black track | 2,577 | 764 | 0 | 520 exact |
| quiet piano | 8,858 | 5,888 | 2,955 | 2,024 validation |
| Bonobo-like, more upbeat | 10,798 | 4,863 | 3,068 | 1,254 validation |
| contextual refinement | 8,288 | 11,828 | 9,542 | 1,504 validation |

The exact album/track paths and fresh descriptive samples improved materially. Ambiguous bare names can be slower because the conservative precheck precedes AI. Full-model refinement is retained for quality and remains variable; it did **not** improve in this sample. The native polling update can reduce result-pickup delay but cannot remove model time. The explicit artist probe took 736 ms; its case-insensitive warm repeat took 415 ms with **2 ms server provider time** and no model/catalogue work. The remaining warm latency was mostly status pickup, not recomputation.

Across the final source's completed matrix and targeted probes: **30 completed jobs plus one preserved unknown start**, median observed discovery **3,107.5 ms**, maximum **11,828.3 ms**. Eighty-two snapshot probes had median **82.6 ms**, maximum **354.1 ms**. Thirty returned queries were independently searched and their leading details read; zero searches were empty. Bridge scheduling overhead was 0–1 ms. These are PC-observed Pi API timings including polling, not physical-phone rendering measurements. Evidence files: ignored `live-discovery-final-hybrid.json` and `live-discovery-final-english-policy.json`; earlier rejected runs remain separate. No further live request is pending.
