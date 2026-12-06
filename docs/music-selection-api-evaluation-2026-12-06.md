# Music-selection API baseline — 6 December 2026

Actual catalogue lookup is fast and generally finds named music. The current native Find flow does not provide the constrained natural-language selection promised by “the kind of music you want.” Artist metadata is also lost between catalogue results and the phone.

## Scope and method

- 20 distinct search cases against the running Pi HTTPS `/v1/request` contract, using the existing operator enrollment and strict current trust; no re-pairing or new credentials. The same `search` action and query/kind arguments are used by native typed and submitted voice search. This is actual live Pi/TIDAL metadata, not fixtures.
- 20 additional read-only `browse` checks verified selected top-result identities through native Naim metadata. No playback, queue, volume, collection, trust, deployment or enrollment mutation was issued. Browse verification is not proof of playback.
- One search at a time, two-second spacing, seven-second request timeout aligned with the native client. These timings measure desktop-to-Pi contract response, not speech capture or phone rendering. No rate-limit, timeout or API error occurred.
- Expected intents were written in an ignored matrix before requests. Pass means a useful exact target/clean boundary; Partial means relevant results with missing disambiguation or unverified constraints; Fail means intended selection/refinement not fulfilled. A plausible title does not establish genre, era, vocals, acoustics or energy.
- The progress formatter initially mishandled the successful envelope’s null error field. All complete raw replies were retained; the formatter was corrected and the annotation separated from API errors. No request was replayed.

## Results

**13 Pass / 5 Partial / 2 Fail.** All 20 searches and 20 detail reads returned HTTP200 with observed outcomes. All 216 returned search items had an empty artist field, including all 144 album/track results; artist-name rows naturally do not need a separate performer label.

Search latency: median **519ms**, nearest-rank p95 **642ms**, range **332–706ms**. These timings establish catalogue responsiveness only.

| # | Kind | Request | ms | Verdict | Observed result / evaluation |
|---|---|---|---:|---|---|
| 1 | artists | Jeff Buckley | 599 | Pass | Jeff Buckley #1; exact artist. |
| 2 | albums | Grace Jeff Buckley | 455 | Pass | Grace #1; read-only detail confirms Jeff Buckley. Legacy edition #2. |
| 3 | tracks | Jeff Buckley Hallelujah | 617 | Pass | Hallelujah #1; detail confirms Jeff Buckley. Result list repeats title without performer. |
| 4 | artists | jeff buckley | 357 | Pass | Jeff Buckley #1; same primary reference as mixed-case query. |
| 5 | artists | Björk | 473 | Pass | Björk #1; diacritic retained. |
| 6 | artists | Sigur Rós | 463 | Pass | Sigur Rós #1; diacritic retained. |
| 7 | tracks | AC/DC Back in Black | 536 | Pass | Back In Black #1; detail confirms AC/DC. |
| 8 | artists | Radioh | 512 | Pass | Radiohead #1 for partial Radioh; later same-name entries lack disambiguation. |
| 9 | albums | Woman Rhye | 526 | Pass | Woman #1; detail confirms Rhye. |
| 10 | tracks | Rhye Open | 564 | Pass | Open #1; detail confirms Rhye. |
| 11 | albums | Blue | 448 | Partial | Top three are Blue by Joni Mitchell, Double and Pavel Milyakov (detail verified), but search returns all as Blue with blank artist. |
| 12 | tracks | Hello | 543 | Partial | Top three Hello recordings are Adele, Lionel Richie and Erykah Badu (detail verified); search hides all three performers. |
| 13 | albums | Kind of Blue Miles Davis | 620 | Pass | Miles Davis #1 Legacy Edition and #2 Kind Of Blue, both detail verified; original-title edition is rank2. |
| 14 | tracks | Massive Attack Teardrop | 540 | Pass | Teardrop #1; detail confirms Massive Attack. |
| 15 | playlists | quiet piano | 380 | Partial | Soft Piano, Classical Piano, Piano Studio, Christmas Piano, Piano Meditation. Plausible title matches; quietness is not verified. |
| 16 | albums | chilled electronic bass like Bonobo but more upbeat | 642 | Partial | The North Borders and fabric presents Bonobo (DJ Mix), both Bonobo. Reference-artist match, but more-upbeat/energy/bass constraints not represented or verified. |
| 17 | tracks | acoustic female vocals from the 1990s | 413 | Fail | Keyword-heavy titles such as Coffee on the Balcony ... Soft Female Vocals and The Chair You Never Fixed ... Female Vocals. Details identify Taviro Solbay STUDIO and Gravel Saint Music; no1990s evidence or era filter. Acoustic/vocal claims are only title text. |
| 18 | albums | instrumental jazz for a quiet evening | 706 | Partial | Evening Serenity: Jazz for a Quiet Night by Easy Instrumental Jazz and other literal mood-title matches. No verified no-vocals or listening-context constraint; cannot count title as audio proof. |
| 19 | tracks | more danceable fewer vocals | 332 | Fail | Empty result. No previous-brief/context handling or clarification; refinement intent is lost. |
| 20 | albums | zzqv no such music 937421 | 354 | Pass | Empty result for a deliberate nonsense query; clean observed response. |

## Systemic findings and priorities

1. **Central selection feature missing from the native path.** `ControllerModel.submitSearch/loadPage` sends the entire submitted string to `search`. `ConnectedBridge` constructs no AI service. The older desktop `MusicDiscovery.discover` path exists separately; native Find does not call it or carry its previous brief. Mood/era/exclusion/similarity requests and iterative refinements therefore lack explicit interpretation and constraint handling. This is a feature gap, not evidence that speech capture failed.
2. **Search disambiguation is broken by discarded metadata.** `controller_service.py` constructs every search row with `artist: ""`; `ordered_items` retains only ID/title/reference. The live Blue and Hello cases demonstrate different performers behind indistinguishable rows. Named target ranking is good, but users must open each result to identify it. Artist, album/version and appropriate cover/duration metadata should survive the search result path.
3. **Do not treat keyword matches as confirmed recommendation fit.** The 1990s test returns phrase-like titles without release-era evidence. Similarity/energy and instrumental constraints are not independently checked. A future selector must distinguish verified catalogue identities and supported metadata constraints from subjective recommendation reasons or unavailable evidence.
4. **Empty-state meaning needs to match intent.** No-result nonsense is handled correctly, but a context-dependent refinement gets the same empty list, with no request for the missing context. Search errors also currently share the generic Library-unavailable message in the native model.
5. **Keep the fast exact-lookup path.** The present catalogue query is sub-second in this run. The old discovery client permits 45 seconds while native requests expire at 7–8 seconds; wiring those together synchronously would introduce a predictable timeout risk. This is an observed code boundary requiring design before integration, not a measured AI latency result.

## Evidence and limits

- Ignored evidence folder beside the app checkout: `local/ios/music-selection-evaluation-20261206/`: prewritten `matrix.json`, `live-results.json`, `detail-verification.json`, `evaluated-results.json`, and the two bounded read-only harnesses. Raw responses and private connection details stay out of source control.
- No live OpenAI requests were made. No inference about a configured provider key, recommendation model quality, real acoustic properties, playback success or native-phone end-to-end latency follows from these tests.
- Implementation was not changed by this baseline. Natural-language integration is separately authorized by the user; provider credential choice and design coordination remain with the parent agent.
