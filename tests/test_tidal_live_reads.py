import pathlib
import sys
import threading
import unittest
from unittest.mock import patch
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / 'tools'))
from tidal_live_reads import DeferredRelated, ObservedReadOnlyLibrary
from tidal_library import TidalLibrary, LibraryError

class LiveReadsTests(unittest.TestCase):
    def test_slow_lookup_never_waits_or_accumulates_work(self):
        entered, release, done = threading.Event(), threading.Event(), threading.Event()
        class Source:
            calls = 0
            def related(self, reference):
                self.calls += 1
                entered.set()
                release.wait(2)
                return [{'reference': reference, 'kind': 'albums'}]
        source = Source()
        links = DeferredRelated(source)
        original = links._load
        def load(reference):
            try: original(reference)
            finally: done.set()
        links._load = load
        try:
            self.assertEqual(links.related('one'), [])
            self.assertTrue(entered.wait(1))
            for n in range(100): self.assertEqual(links.related(str(n)), [])
            self.assertEqual(source.calls, 1)
        finally: release.set()
        self.assertTrue(done.wait(1))
        self.assertEqual(links.related('one')[0]['reference'], 'one')
        result = links.related('one'); result[0]['reference'] = 'altered'
        self.assertEqual(links.related('one')[0]['reference'], 'one')

    def test_cache_bound_expiry_and_error_backoff(self):
        class Source:
            def related(self, ref):
                if ref == 'error': raise RuntimeError('unavailable')
                return [{'reference': ref}]
        now = [0]
        links = DeferredRelated(Source(), clock=lambda: now[0])
        for n in range(40): links._load(str(n))
        self.assertEqual(len(links.cache), 32)
        self.assertNotIn('0', links.cache)
        links._load('error')
        self.assertEqual(links.cache['error'], (10, []))
        now[0] = 60
        links.busy = True
        self.assertEqual(links.related('39'), [])

    def test_membership_does_not_scan_or_guess_absence(self):
        now = [100]
        lib = ObservedReadOnlyLibrary(object(), clock=lambda: now[0])
        lib.token, lib.expires = 'test', 1000
        ref = 'inputs/tidal/albums/1'
        with patch.object(TidalLibrary, 'page', return_value={'items':[{'reference':ref}], 'cursor':'more'}) as page:
            self.assertIsNone(lib.contains(ref, fresh=True))
            self.assertIsNone(lib.contains(ref))
            page.assert_not_called()
            lib.page('albums')
            self.assertTrue(lib.contains(ref))
            self.assertIsNone(lib.contains(ref, fresh=True))
            self.assertIsNone(lib.contains('inputs/tidal/albums/2'))
            now[0] = 160
            self.assertIsNone(lib.contains(ref))
            self.assertEqual(page.call_count, 1)
        with self.assertRaises(LibraryError): lib.save(ref, True)
        lib.disconnect()
        self.assertFalse(lib.observed)

    def test_native_string_count_survives_authenticated_browse(self):
        from controller_service import Bridge
        from m2_bridge import Contract
        class Naim:
            def browse(self, ref, offset):
                return {'id': ref, 'class': 'object.tidalAlbum', 'totalCount': '24', 'children': []}
        class Vault:
            data = {'commands': {}}
        contract = Contract(Bridge(Naim()), Vault())
        reply = contract.handle('test', {'version': 1, 'request_id': 'a'*32,
            'action': 'browse', 'args': {'reference':'inputs/tidal/albums/1'}})
        self.assertEqual(reply['outcome'], 'observed')
        self.assertEqual(reply['data']['total'], 24)
        self.assertEqual(reply['data']['next_offset'], 12)

    def test_readonly_contract_uses_recent_positive_observation_without_scanning(self):
        from controller_service import Bridge
        from m2_bridge import Contract
        now = [100]
        library = ObservedReadOnlyLibrary(object(), clock=lambda: now[0])
        library.token, library.expires = 'synthetic', 1000
        service = Bridge(object())
        service.library = library
        class Vault:
            data = {'commands': {}}
        contract = Contract(service, Vault())
        def state(ref):
            return contract.handle('test', {'version': 1, 'request_id': 'b'*32,
                'action': 'library_state', 'args': {'reference': ref}})['data']
        for kind in ('albums', 'tracks', 'artists', 'playlists'):
            ref = 'inputs/tidal/' + kind + '/1'
            with patch.object(TidalLibrary, 'page', return_value={'items':[{'reference':ref}], 'cursor':'more'}) as page:
                library.page(kind)
                self.assertEqual(state(ref)['saved_state'], 'saved')
                self.assertFalse(state(ref)['collection_writable'])
                self.assertEqual(state('inputs/tidal/' + kind + '/2')['saved_state'], 'unknown')
                self.assertEqual(page.call_count, 1)
        now[0] = 160
        self.assertEqual(state(ref)['saved_state'], 'unknown')
        library.disconnect()
        self.assertEqual(state(ref)['saved_state'], 'unknown')

    def test_writable_contract_still_requires_fresh_membership(self):
        from controller_service import Bridge
        from m2_bridge import Contract
        service = Bridge(object())
        service.library = TidalLibrary(object())
        class Vault:
            data = {'commands': {}}
        with patch.object(service.library, 'contains', return_value=False) as contains:
            Contract(service, Vault()).handle('test', {'version':1, 'request_id':'c'*32,
                'action':'library_state', 'args':{'reference':'inputs/tidal/albums/1'}})
            contains.assert_called_once_with('inputs/tidal/albums/1', True)
