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
