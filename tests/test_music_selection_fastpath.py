import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / 'tools'))
from music_selection_fastpath import ExactCatalogueLookup, literal_target
from music_selection_verifier import CatalogueVerifier
from music_discovery import MusicDiscovery, DEFAULT_SEARCH_PROMPT, missing_refinement_context
from tidal_catalog import CatalogError
from test_music_selection_verifier import page, choice, plan, Opener


class Catalog:
    def __init__(self, responses): self.responses, self.calls = responses, []
    def search(self, query, kind):
        self.calls.append(('search', query, kind))
        if isinstance(self.responses.get(query), Exception): raise self.responses[query]
        return {'data': {'id': query}}
    def page(self, ident, kind, **kwargs):
        self.calls.append(('page', ident, kind, kwargs))
        return self.responses.get((ident, kind), {'data': [], 'included': []})


class FastPathTests(unittest.TestCase):
    def provider(self, responses, answer=None, **kwargs):
        catalog = Catalog(responses)
        response = {'status': 'completed', 'output': [{'type': 'message', 'content': [{'type': 'output_text', 'text': json.dumps(answer or plan())}]}]}
        opener = Opener(response)
        provider = MusicDiscovery('fixture', opener=opener, verifier=CatalogueVerifier(catalog=catalog), **kwargs)
        return provider, catalog, opener

    def test_explicit_artist_album_track_skip_model_and_validate_exact_identity(self):
        for request, query, kind, title, artist in (
            ('artist Björk', 'Björk', 'artists', 'Björk', ''),
            ('album Grace by Jeff Buckley', 'Grace Jeff Buckley', 'albums', 'Grace', 'Jeff Buckley'),
            ('track Open by Rhye', 'Open Rhye', 'tracks', 'Open', 'Rhye')):
            with self.subTest(request=request):
                p, c, o = self.provider({(query, kind): page(kind, (title, [artist] if artist else [], None))})
                result = p.discover(request)
                self.assertEqual(result['suggestions'][0]['query'], query)
                self.assertEqual(p.last_route, 'catalogue'); self.assertEqual(o.requests, [])
                self.assertEqual(len(c.calls), 2)
                self.assertEqual(p.last_timings_ms['model_ms'], 0)
                self.assertEqual(p.last_timings_ms['catalogue_ms'], 0)

    def test_bare_names_check_other_categories_and_both_artist_work_orders(self):
        p, c, o = self.provider({('Jeff Buckley', 'artists'): page('artists', ('Jeff Buckley', [], None))})
        self.assertEqual(p.discover('Jeff Buckley')['suggestions'][0]['kind'], 'artists')
        self.assertEqual(len(c.calls), 4)
        self.assertEqual(o.requests, [])
        p, c, o = self.provider({('Rhye Open', 'tracks'): page('tracks', ('Open', ['Rhye'], None))})
        self.assertEqual(p.discover('Rhye Open')['suggestions'][0]['query'], 'Open Rhye')
        self.assertEqual(o.requests, [])

    def test_ambiguity_uses_intent_step_instead_of_choosing_first_hit(self):
        clarification = {'summary': 'Which work type do you mean?', 'suggestions': [], 'constraints': [], 'warnings': []}
        p, c, o = self.provider({('Grace Jeff Buckley', 'albums'): page('albums', ('Grace', ['Jeff Buckley'], None)),
                                ('Grace Jeff Buckley', 'tracks'): page('tracks', ('Grace', ['Jeff Buckley'], None))}, clarification)
        result = p.discover('Grace Jeff Buckley')
        self.assertEqual(result['suggestions'], [])
        self.assertIn('work type', result['summary'])
        self.assertEqual(len(o.requests), 1)
        self.assertEqual(p.last_route, 'ai')
        for artist, other_artist in (('Jeff Buckley', 'Alan Getto'), ('Blue', 'Joni Mitchell')):
            p, c, o = self.provider({(artist, 'artists'): page('artists', (artist, [], None)),
                                     (artist, 'albums'): page('albums', (artist, [other_artist], None))}, clarification)
            self.assertEqual(p.discover(artist)['suggestions'], [])
            self.assertEqual(len(o.requests), 1)

    def test_mood_and_contextual_requests_are_not_interpreted_as_literal_names(self):
        for prompt in ('quiet piano', 'chilled electronic bass like Bonobo but more upbeat',
                       'acoustic female vocals from the 1990s', 'more danceable fewer vocals'):
            self.assertIsNone(literal_target(prompt, ''))
        self.assertIsNone(literal_target('Joni Mitchell', 'Which artist for Blue?'))
        self.assertIsNotNone(literal_target('album Blue by Joni Mitchell', 'Previous request'))

    def test_wrong_artist_or_partial_match_falls_back_to_ai(self):
        clarification = {'summary': 'Did you mean Radiohead?', 'suggestions': [], 'constraints': [], 'warnings': []}
        p, c, o = self.provider({('Radioh', 'artists'): page('artists', ('Radiohead', [], None))}, clarification)
        result = p.discover('Radioh')
        self.assertEqual(result['summary'], clarification['summary'])
        self.assertEqual(p.last_route, 'ai'); self.assertEqual(len(o.requests), 1)
        p, c, o = self.provider({('Radioh', 'artists'): page('artists', ('Radiohead', [], None), ('RadioH', [], None))}, clarification)
        self.assertEqual(p.discover('Radioh')['summary'], clarification['summary'])
        self.assertEqual(len(o.requests), 1)
        p, c, o = self.provider({('RadioH', 'artists'): page('artists', ('Radiohead', [], None), ('RadioH', [], None))})
        self.assertEqual(p.discover('artist RadioH')['suggestions'][0]['query'], 'RadioH')
        self.assertEqual(o.requests, [])

    def test_inherited_era_is_enforced_even_for_explicit_named_work(self):
        p, c, o = self.provider({('Come Away with Me Norah Jones', 'albums'): page('albums', ('Come Away with Me', ['Norah Jones'], '2002-02-26'))})
        result = p.discover('album Come Away with Me by Norah Jones', 'Some music\nKeep these preferences: acoustic; 1990-1999')
        self.assertEqual(result['suggestions'], [])
        self.assertIn('1990-1999', result['constraints']); self.assertIn('acoustic', result['constraints'])
        self.assertEqual(o.requests, [])

    def test_verified_cache_handles_case_variants_expiry_model_and_policy_changes(self):
        with tempfile.TemporaryDirectory() as root:
            policy = pathlib.Path(root) / 'prompt.txt'; policy.write_text(DEFAULT_SEARCH_PROMPT, encoding='utf-8')
            p, c, o = self.provider({('Jeff Buckley', 'artists'): page('artists', ('Jeff Buckley', [], None)),
                                    ('jeff buckley', 'artists'): page('artists', ('Jeff Buckley', [], None))}, prompt_path=policy)
            p.discover('Jeff Buckley'); calls = len(c.calls)
            p.discover('jeff buckley')
            self.assertEqual(p.last_route, 'cache'); self.assertEqual(len(c.calls), calls)
            self.assertEqual(p.last_timings_ms['fast_path_ms'], 0)
            policy.write_text(DEFAULT_SEARCH_PROMPT + '\nPrefer concise wording.', encoding='utf-8')
            p.discover('Jeff Buckley'); self.assertGreater(len(c.calls), calls)
            calls = len(c.calls); p.model = 'gpt-5.4-2026-03-05'
            p.discover('Jeff Buckley'); self.assertGreater(len(c.calls), calls)
            for key, (_, value) in list(p._verified_cache.items()): p._verified_cache[key] = (0, value)
            calls = len(c.calls); p.discover('Jeff Buckley'); self.assertGreater(len(c.calls), calls)

    def test_cache_uses_full_context_and_never_caches_empty_or_unverified_output(self):
        p, c, o = self.provider({('Jeff Buckley', 'artists'): page('artists', ('Jeff Buckley', [], None))})
        p.discover('artist Jeff Buckley', 'First brief')
        calls = len(c.calls); p.discover('artist Jeff Buckley', 'Other brief')
        self.assertGreater(len(c.calls), calls)
        empty = plan(); p._remember(b'empty', empty)
        self.assertNotIn(b'empty', p._verified_cache)
        for i in range(40): p._remember(str(i).encode(), {'summary': 'Observed', 'suggestions': [{'query': 'X', 'kind': 'artists', 'reason': 'Matched'}], 'constraints': [], 'warnings': []})
        self.assertEqual(len(p._verified_cache), 32)

    def test_rate_limited_fast_lookup_does_not_retry_through_model(self):
        p, c, o = self.provider({'Jeff Buckley': CatalogError('rate', 429)})
        result = p.discover('artist Jeff Buckley')
        self.assertEqual(result['suggestions'], [])
        self.assertEqual(len(c.calls), 1); self.assertEqual(o.requests, [])
        self.assertEqual(p.last_route, 'catalogue')

    def test_budget_boundary_never_accepts_partly_checked_bare_identity(self):
        p, c, o = self.provider({('Blue', 'artists'): page('artists', ('Blue', [], None))})
        now = [0]
        p.verifier.clock = lambda: now[0]
        original = c.page
        def slow_page(*args, **kwargs):
            result = original(*args, **kwargs)
            now[0] = 4
            return result
        c.page = slow_page
        self.assertIsNone(p.fast_lookup.lookup('Blue', '', 32))
        self.assertEqual(len(c.calls), 2)

    def test_mixed_performance_suffix_is_not_collapsed_to_original(self):
        p, c, o = self.provider({('Open Rhye', 'tracks'): page('tracks', ('Open (Live Remastered)', ['Rhye'], None))})
        self.assertIsNone(p.fast_lookup.lookup('track Open by Rhye', '', float('inf')))

    def test_same_work_edition_duplicates_do_not_force_clarification(self):
        p, c, o = self.provider({('Grace Jeff Buckley', 'albums'): page('albums',
            ('Grace', ['Jeff Buckley'], None), ('Grace (Deluxe Edition)', ['Jeff Buckley'], None))})
        result = p.discover('album Grace by Jeff Buckley')
        self.assertEqual(len(result['suggestions']), 1)
        self.assertEqual(result['suggestions'][0]['query'], 'Grace Jeff Buckley')

    def test_pure_comparative_request_requires_context_without_model_call(self):
        p, c, o = self.provider({})
        result = p.discover('More danceable, fewer vocals')
        self.assertEqual(result['suggestions'], [])
        self.assertEqual(result['constraints'], ['more danceable', 'fewer vocals'])
        self.assertEqual(c.calls, []); self.assertEqual(o.requests, [])
        self.assertEqual(p.last_timings_ms['model_ms'], 0)
        for text in ('More Than Words', 'Fewer Ghosts', 'artist More', 'track More by Usher',
                     'quiet piano', 'more upbeat like Bonobo', 'more danceable jazz'):
            self.assertIsNone(missing_refinement_context(text, ''))
        self.assertIsNone(missing_refinement_context('more danceable fewer vocals', 'A Bonobo-like brief'))

    def test_context_uses_full_model_and_cache_tracks_effective_model(self):
        p, c, o = self.provider({}, enable_fast_path=False)
        p.discover('quiet piano')
        self.assertEqual(json.loads(o.requests[-1].data)['model'], 'gpt-5.4-mini-2026-03-17')
        p.discover('more danceable fewer vocals', 'A Bonobo-like brief')
        self.assertEqual(json.loads(o.requests[-1].data)['model'], 'gpt-5.4-2026-03-05')
        self.assertEqual(json.loads(o.requests[-1].data)['reasoning'], {'effort': 'low'})
        p, c, o = self.provider({('Jeff Buckley', 'artists'): page('artists', ('Jeff Buckley', [], None))})
        p.discover('artist Jeff Buckley', 'Existing brief')
        count = len(c.calls)
        p.model = 'gpt-5.4-2026-03-05'
        p.discover('artist Jeff Buckley', 'Existing brief')
        self.assertEqual(p.last_route, 'cache')
        self.assertEqual(len(c.calls), count)


if __name__ == '__main__': unittest.main()
