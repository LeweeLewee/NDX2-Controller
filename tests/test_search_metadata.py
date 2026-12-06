"""Offline compound-document search metadata and paging contract coverage."""
import pathlib
import sys
import unittest
import urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / 'tools'))
from controller_service import Bridge
from tidal_catalog import TidalCatalog, ordered_items
from test_tidal_catalog import Opener, TOKEN


def resource(kind, item_id, **attributes):
    return {'type': kind, 'id': item_id, 'attributes': attributes}


def page(kind='albums'):
    first = resource(kind, '12', title='Blue')
    first['relationships'] = {'artists': {'data': [
        {'type': 'artists', 'id': '2'}, {'type': 'artists', 'id': '1'},
        {'type': 'artists', 'id': '2'}]}}
    second = resource(kind, '13', title='Blue')
    second['relationships'] = {'artists': {'data': [{'type': 'artists', 'id': '3'}]}}
    return {'data': [{'type': kind, 'id': '12'}, {'type': kind, 'id': '13'},
                     {'type': kind, 'id': '12'}],
            'included': [resource('artists', '1', name='Featured Artist'), second,
                         resource('artists', '99', name='Unrelated Artist'),
                         resource('artists', '3', name='Other Artist'), first,
                         resource('artists', '2', name='First Artist')],
            'links': {'next': {'href': 'https://openapi.tidal.com/v2/page?page%5Bcursor%5D=next%2Bpage'}}}


class SearchMetadataTests(unittest.TestCase):
    def test_artist_linkage_order_and_duplicate_results_are_preserved(self):
        for kind in ('albums', 'tracks'):
            with self.subTest(kind=kind):
                items = ordered_items(page(kind), kind)
                self.assertEqual([i['id'] for i in items], ['12', '13', '12'])
                self.assertEqual([i['artist'] for i in items],
                                 ['First Artist, Featured Artist', 'Other Artist', 'First Artist, Featured Artist'])
                self.assertEqual([i['candidate_native_reference'] for i in items],
                                 [f'inputs/tidal/{kind}/{n}' for n in ('12', '13', '12')])

    def test_missing_metadata_never_guesses_from_title_or_other_included_artists(self):
        for linkage in (None, [], [{'type': 'artists', 'id': 'missing'}],
                        [{'type': 'albums', 'id': '2'}], [{'type': 'artists', 'id': '2'}]):
            with self.subTest(linkage=linkage):
                album = resource('albums', '12', title='Artist name in a title')
                album['relationships'] = {'artists': {'data': linkage}}
                data = {'data': [album], 'included': [resource('artists', '99', name='Wrong'),
                        resource('artists', '2', title='Not an artist name')]}
                self.assertEqual(ordered_items(data, 'albums')[0]['artist'], '')
        self.assertEqual(ordered_items({'data': [{'type': 'tracks', 'id': '1'}],
                                       'included': None}, 'tracks')[0]['artist'], '')

    def test_optional_null_or_empty_names_and_single_linkage(self):
        album = resource('albums', '12', title='Album')
        album['relationships'] = {'artists': {'data': {'type': 'artists', 'id': '1'}}}
        for attrs, expected in ((None, ''), ({'name': '  '}, ''), ({'name': 123}, ''),
                                ({'name': ' Björk '}, 'Björk')):
            with self.subTest(attrs=attrs):
                data = {'data': [album], 'included': [{'type': 'artists', 'id': '1', 'attributes': attrs}]}
                self.assertEqual(ordered_items(data, 'albums')[0]['artist'], expected)

    def test_all_categories_include_only_needed_metadata_without_fanout(self):
        for kind in ('albums', 'tracks', 'artists', 'playlists'):
            with self.subTest(kind=kind):
                opener = Opener([TOKEN, page(kind)])
                catalog = TidalCatalog('client', 'secret', opener=opener)
                catalog.page('opaque/id', kind, 'next+page')
                self.assertEqual(len(opener.requests), 2)  # One token POST, one metadata GET.
                request = opener.requests[-1]
                self.assertEqual(request.get_method(), 'GET')
                params = urllib.parse.parse_qs(urllib.parse.urlsplit(request.full_url).query)
                self.assertEqual(params['include'], [kind + '.artists' if kind in ('albums', 'tracks') else kind])
                self.assertEqual(params['page[cursor]'], ['next+page'])
                if kind in ('artists', 'playlists'):
                    self.assertTrue(all(i['artist'] == '' for i in ordered_items(page(kind), kind)))

    def test_bridge_keeps_performers_ids_rank_and_paging_without_native_calls(self):
        next_page = {'data': [{'type': 'albums', 'id': '14'}], 'included': None}
        opener = Opener([TOKEN, {'data': [{'type': 'searchResults', 'id': 'opaque-result'}]},
                         page(), next_page])
        bridge = Bridge(catalog=TidalCatalog('client', 'secret', opener=opener))
        first = bridge.request('search', {'query': 'Blue', 'kind': 'albums'})
        self.assertEqual([i['artist'] for i in first['items']],
                         ['First Artist, Featured Artist', 'Other Artist', 'First Artist, Featured Artist'])
        self.assertEqual([i['reference'] for i in first['items']],
                         ['inputs/tidal/albums/12', 'inputs/tidal/albums/13', 'inputs/tidal/albums/12'])
        self.assertEqual(first['result_id'], 'opaque-result')
        self.assertEqual(first['cursor'], 'next+page')
        second = bridge.request('search', {'kind': 'albums', 'result_id': first['result_id'], 'cursor': first['cursor']})
        self.assertEqual(second['items'], [{'reference': 'inputs/tidal/albums/14', 'title': '14', 'artist': '', 'kind': 'albums'}])
        self.assertIsNone(second['cursor'])
        self.assertEqual(len(opener.requests), 4)  # Auth + initial search/page + one continuation page.
        self.assertFalse(bridge.resolved)  # Metadata grants no native playback authority.


if __name__ == '__main__':
    unittest.main()
