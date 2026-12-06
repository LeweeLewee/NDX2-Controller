import copy
import io
import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / 'tools'))
from music_selection_verifier import CatalogueVerifier, BudgetOpener, explicit_years, intent_summary, retained_constraints, base_title
from music_discovery import MusicDiscovery, DiscoveryError, validate_discovery_result
from tidal_catalog import CatalogError


def page(kind, *records):
    result = {'data': [], 'included': []}
    for i, (title, artists, date) in enumerate(records):
        ident = str(i + 1)
        refs = [{'type': 'artists', 'id': str(100 + i * 10 + j)} for j in range(len(artists))]
        resource = {'type': kind, 'id': ident, 'attributes': {'name' if kind == 'artists' else 'title': title},
                    'relationships': {'artists': {'data': refs}}}
        if date: resource['attributes']['releaseDate'] = date
        result['data'].append({'type': kind, 'id': ident})
        result['included'].append(resource)
        result['included'] += [{'type': 'artists', 'id': ref['id'], 'attributes': {'name': name}} for ref, name in zip(refs, artists)]
    return result


def choice(title, artist='', kind='albums'):
    return {'title': title, 'artist': artist, 'query': title, 'kind': kind, 'reason': 'All preferences satisfied in 1990.'}


def plan(*choices):
    return {'summary': 'All music fits the 1990s perfectly.', 'suggestions': list(choices), 'constraints': ['quiet'], 'warnings': []}


class Catalog:
    def __init__(self, responses): self.responses, self.calls = responses, []
    def search(self, query, kind):
        self.calls.append(('search', query, kind))
        value = self.responses[query]
        if isinstance(value, Exception): raise value
        return {'data': {'id': query}}
    def page(self, ident, kind, **kwargs):
        self.calls.append(('page', ident, kind, kwargs))
        return self.responses[ident]


class Opener:
    def __init__(self, answer): self.answer, self.requests, self.timeouts = answer, [], []
    def open(self, request, timeout):
        self.requests.append(request); self.timeouts.append(timeout)
        return io.BytesIO(json.dumps(self.answer).encode())


class VerificationTests(unittest.TestCase):
    def verify(self, source, responses, prompt='quiet', context=''):
        catalog = Catalog(responses)
        result = CatalogueVerifier(catalog=catalog, clock=lambda: 0).verify(source, prompt, context, 30)
        validate_discovery_result(result)
        return result, catalog

    def test_rejects_wrong_work_and_artist_instead_of_first_search_hit(self):
        source = plan(choice('Time Out', 'Dave Brubeck'), choice('Come Away with Me', 'Jane Siberry'), choice('Imaginary Work', 'Real Artist'))
        result, catalog = self.verify(source, {
            'Time Out Dave Brubeck': page('albums', ('Time Further Out', ['Dave Brubeck'], None), ('Time Out', ['Dave Brubeck'], None)),
            'Come Away with Me Jane Siberry': page('albums', ('Come Away with Me', ['Norah Jones'], None)),
            'Imaginary Work Real Artist': page('albums', ('Other Work', ['Real Artist'], None))})
        self.assertEqual([x['query'] for x in result['suggestions']], ['Time Out Dave Brubeck'])
        self.assertEqual(len(catalog.calls), 6)
        self.assertNotIn('1990', result['summary'])
        self.assertNotIn('1990', result['suggestions'][0]['reason'])

    def test_dates_reject_wrong_era_accept_observed_remaster_date_and_omit_missing(self):
        result, _ = self.verify(plan(choice('Come Away with Me', 'Norah Jones'), choice('Jagged Little Pill', 'Alanis Morissette'), choice('Unknown Date', 'A')),
            {'Come Away with Me Norah Jones': page('albums', ('Come Away with Me', ['Norah Jones'], '2002-02-26')),
             'Jagged Little Pill Alanis Morissette': page('albums', ('Jagged Little Pill (2015 Remaster)', ['Alanis Morissette'], '1995-06-13')),
             'Unknown Date A': page('albums', ('Unknown Date', ['A'], None))}, prompt='acoustic female vocals from the 1990s')
        self.assertEqual([x['query'] for x in result['suggestions']], ['Jagged Little Pill Alanis Morissette'])
        self.assertIn('1995-06-13', result['suggestions'][0]['reason'])
        self.assertTrue(any('Missing' in x for x in result['warnings']))
        self.assertTrue(any('edition' in x for x in result['warnings']))

    def test_unicode_multiple_credits_and_deduplication(self):
        result, _ = self.verify(plan(choice('Ingenue', 'k.d. lang'), choice('Ingénue', 'K.D. LANG')),
                               {'Ingenue k.d. lang': page('albums', ('Ingénue (25th Anniversary Edition)', ['Guest', 'k.d. lang'], '1992-03-17')),
                                'Ingénue K.D. LANG': page('albums', ('Ingénue', ['k.d. lang'], '1992-03-17'))})
        self.assertEqual(len(result['suggestions']), 1)
        self.assertEqual(result['suggestions'][0]['query'], 'Ingénue k.d. lang')

    def test_does_not_equate_live_or_acoustic_versions_or_wrong_explicit_edition(self):
        result, _ = self.verify(plan(choice('Song', 'Artist'), choice('Album (Deluxe)', 'Artist')),
                               {'Song Artist': page('albums', ('Song (Live)', ['Artist'], None)),
                                'Album (Deluxe) Artist': page('albums', ('Album', ['Artist'], None))})
        self.assertEqual(result['suggestions'], [])
        for suffix in ('Live Remastered', 'Acoustic Deluxe Edition', 'Instrumental Remaster', 'Remixed Anniversary Edition', 'Re-recorded Legacy Edition'):
            title = 'Song (' + suffix + ')'
            self.assertEqual(base_title(title), title)
            result, _ = self.verify(plan(choice('Song', 'Artist')), {'Song Artist': page('albums', (title, ['Artist'], None))})
            self.assertEqual(result['suggestions'], [])
        self.assertEqual(base_title('Song (2015 Remaster)'), 'Song')

    def test_track_uses_only_its_included_album_date_without_detail_fanout(self):
        data = page('tracks', ('Song', ['Artist'], None))
        data['included'][0]['relationships']['albums'] = {'data': [{'type': 'albums', 'id': 'album'}]}
        data['included'].append({'type': 'albums', 'id': 'album', 'attributes': {'releaseDate': '1997-01-01'}})
        result, catalog = self.verify(plan(choice('Song', 'Artist', 'tracks')), {'Song Artist': data}, prompt='from 1990 to 1999')
        self.assertEqual(len(result['suggestions']), 1)
        self.assertEqual(catalog.calls[-1][-1], {'include_albums': True})
        self.assertEqual(len(catalog.calls), 2)

    def test_context_only_inherits_preference_segment_current_request_overrides(self):
        context = 'Suggested an album released in 2002.\nKeep these preferences: acoustic; 1990s'
        self.assertEqual(explicit_years('more acoustic', context), (1990, 1999))
        self.assertEqual(explicit_years('actually 2000s', context), (2000, 2009))
        self.assertIsNone(explicit_years('any era', context))
        self.assertIsNone(explicit_years('more acoustic', 'Try an album released in 2002'))
        self.assertIsNone(explicit_years('The 1975'))
        self.assertEqual(explicit_years('not the 1990s'), 'ambiguous')
        self.assertEqual(explicit_years('1990s or 2000s'), 'ambiguous')

    def test_verified_summary_retains_reference_for_successive_refinement_and_utf8_bounds(self):
        first = intent_summary('chilled electronic like Bonobo but more upbeat', '')
        second = intent_summary('more danceable fewer vocals', first + '\nKeep these preferences: chilled')
        third = intent_summary('more acoustic', second + '\nKeep these preferences: fewer vocals')
        for text in (second, third):
            self.assertIn('Bonobo', text)
            self.assertIn('more danceable fewer vocals', text)
        self.assertLessEqual(len(intent_summary('é'*500, 'ø'*1000).encode('utf-8')), 1000)

    def test_era_persists_even_when_model_omits_it_and_current_request_overrides(self):
        first = retained_constraints(['acoustic'], (1990, 1999), 'acoustic from the 1990s')
        context = 'Some music\nKeep these preferences: ' + '; '.join(first)
        self.assertEqual(explicit_years('more relaxed', context), (1990, 1999))
        updated = retained_constraints(first, explicit_years('actually 2000s', context), 'actually 2000s')
        self.assertEqual(updated, ['2000-2009', 'acoustic'])
        self.assertEqual(retained_constraints(updated, None, 'any era'), ['acoustic'])
        self.assertEqual(retained_constraints(['acoustic from 1990s'], (2000, 2009), '2000s'), ['2000-2009', 'acoustic'])
        self.assertEqual(len(retained_constraints(['x'+str(i) for i in range(8)], (1990, 1999), '1990s')), 8)

    def test_clarification_question_survives_without_network(self):
        source = plan(); source['summary'] = 'Which artist did you mean for Blue?'
        result, catalog = self.verify(source, {})
        self.assertEqual(result, source)
        self.assertEqual(catalog.calls, [])
        result, catalog = self.verify(source, {}, prompt='Blue from the 1990s')
        self.assertEqual(result['summary'], source['summary'])
        self.assertIn('1990-1999', result['constraints'])
        self.assertEqual(catalog.calls, [])

    def test_rate_limit_stops_without_retry_and_no_unverified_choices_escape(self):
        result, catalog = self.verify(plan(choice('One', 'A'), choice('Two', 'B')), {'One A': CatalogError('rate', 429)})
        self.assertEqual(result['suggestions'], [])
        self.assertEqual(len(catalog.calls), 1)
        self.assertTrue(any('unavailable' in x for x in result['warnings']))

    def test_total_budget_and_per_call_timeout(self):
        fake = Opener({}); budget = BudgetOpener(fake, clock=lambda: 10)
        budget.deadline = 11.5
        budget.open(object(), timeout=10)
        self.assertEqual(fake.timeouts, [1.5])
        budget.deadline = 9
        with self.assertRaises(TimeoutError): budget.open(object(), timeout=10)
        catalog = Catalog({})
        result = CatalogueVerifier(catalog=catalog, clock=lambda: 10).verify(plan(choice('A', kind='artists')), 'music', '', 9)
        self.assertEqual(result['suggestions'], [])
        self.assertEqual(catalog.calls, [])

    def test_internal_schema_low_reasoning_and_public_fields_remain_compatible(self):
        answer = plan(choice('Blue', 'Joni Mitchell'))
        response = {'status': 'completed', 'output': [{'type': 'message', 'content': [{'type': 'output_text', 'text': json.dumps(answer)}]}]}
        opener = Opener(response)
        catalog = Catalog({'Blue Joni Mitchell': page('albums', ('Blue', ['Joni Mitchell'], '1971-06-22'))})
        provider = MusicDiscovery('fixture', opener=opener, verifier=CatalogueVerifier(catalog=catalog), enable_fast_path=False)
        result = provider.discover('album Blue by Joni Mitchell')
        body = json.loads(opener.requests[0].data)
        self.assertEqual(body['reasoning'], {'effort': 'low'})
        self.assertEqual(body['max_output_tokens'], 3000)
        self.assertIn('title', body['text']['format']['schema']['properties']['suggestions']['items']['required'])
        self.assertIn('CATALOGUE VALIDATION', body['instructions'])
        self.assertEqual(body['text']['format']['schema']['properties']['suggestions']['items']['properties']['kind']['enum'], ['artists', 'albums', 'tracks'])
        self.assertIn('playlist catalogue search is available', body['instructions'])
        self.assertNotIn('title', result['suggestions'][0])
        self.assertNotIn('artist', result['suggestions'][0])
        self.assertFalse(body['store']); self.assertNotIn('tools', body)
        self.assertEqual(opener.timeouts, [25])
        self.assertEqual(provider.last_route, 'ai')
        self.assertEqual(set(provider.last_timings_ms), {'model_ms', 'catalogue_ms', 'fast_path_ms', 'provider_total_ms'})
        self.assertTrue(all(isinstance(x, (int, float)) and x >= 0 for x in provider.last_timings_ms.values()))
        self.assertEqual(provider.last_timings_ms['fast_path_ms'], 0)
        self.assertGreaterEqual(provider.last_timings_ms['provider_total_ms'] + .05, provider.last_timings_ms['model_ms'] + provider.last_timings_ms['catalogue_ms'])
        with self.assertRaises(ValueError): provider.discover('')
        self.assertEqual(provider.last_timings_ms['catalogue_ms'], 0)
        self.assertEqual(provider.last_timings_ms['model_ms'], 0)

    def test_missing_structured_identity_is_rejected_before_catalogue(self):
        answer = plan(choice('Blue', 'Joni Mitchell')); del answer['suggestions'][0]['artist']
        response = {'status': 'completed', 'output': [{'type': 'message', 'content': [{'type': 'output_text', 'text': json.dumps(answer)}]}]}
        catalog = Catalog({})
        with self.assertRaises(DiscoveryError):
            MusicDiscovery('fixture', opener=Opener(response), verifier=CatalogueVerifier(catalog=catalog), enable_fast_path=False).discover('Blue')
        self.assertEqual(catalog.calls, [])

    def test_unsupported_playlist_plan_is_explicit_without_catalogue_calls(self):
        result, catalog = self.verify(plan(choice('Quiet Playlist', 'Curator', 'playlists')), {})
        self.assertEqual(result['suggestions'], [])
        self.assertTrue(any('playlist discovery is not supported' in x for x in result['warnings']))
        self.assertEqual(catalog.calls, [])


if __name__ == '__main__': unittest.main()
