# Artist labels in music search

Album and track search results previously discarded performer names, so titles such as “Blue” and “Hello” were indistinguishable. The catalogue page request now includes `albums.artists` or `tracks.artists`, and the bridge retains the credited names in its existing `artist` field. No native UI or protocol field changes are required.

Names come only from each result's artist relationship and the corresponding included artist's `attributes.name`. Relationship order is preserved, repeated artist IDs are omitted from the label, and missing metadata remains empty. Search result order, duplicate results, native candidate references and pagination are unchanged. Artist and playlist searches keep their previous includes. Metadata does not grant playback capability.

TIDAL documents nested include paths as relative to the root resource, including relationship endpoints, and automatically includes intermediate resources. See the **Relationships and includes** section of the [official TIDAL OpenAPI specification](https://tidal-music.github.io/tidal-api-reference/tidal-api-oas.json), version 2026.12.04.1, inspected 6 December 2026. Initial searches still use two catalogue GETs; continuation pages use one. There is no per-result request fanout.

## Validation

Five focused offline tests cover album/track artist linkage, multiple artists, duplicate result/artist IDs, missing and null metadata, irrelevant included resources, artist/playlist compatibility, identity/rank preservation, pagination, request counts and unchanged native playback authority.

The complete Python discovery suite passed: **184 tests**, including existing catalogue, related-item, library, native bridge and protocol checks. The first run exposed CRLF conversion of generated Xcode files in the new Windows worktree; regenerating their canonical bytes produced no semantic Git diff and allowed the byte-exact project check to pass. No native project changes are included in this fix.

On 6 December 2026, four **direct live TIDAL catalogue** comparisons used the corrected local adapter and existing application credentials. They did not change the Pi, use its active user refresh session, or issue playback/library mutations.

| Search | Kind | Names before → after | First three performer labels |
|---|---|---|---|
| Blue | Albums | 0/20 → 20/20 | Joni Mitchell; Double; Pavel Milyakov, Yana Pavlova |
| Hello | Tracks | 0/20 → 20/20 | Adele; Lionel Richie; Erykah Badu |
| Woman Rhye | Albums | 0/20 → 20/20 | Rhye; Justice; Angel Olsen |
| Jeff Buckley Hallelujah | Tracks | 0/20 → 20/20 | Jeff Buckley for all three editions |

All four paired comparisons retained identical result IDs and order. Corrected page GETs took 178–273 ms in this small sample; these are catalogue-page timings, not phone/Pi end-to-end measurements or a load benchmark. Private evidence is retained in ignored `local/ios/music-selection-evaluation-20261206/live-metadata-verification.json`.

Deployment and physical-phone rendering remain unverified. This change identifies results; natural-language interpretation, mood/era constraints and contextual refinement remain separate work.
