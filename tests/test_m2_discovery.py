"""Offline discovery jobs and local synthetic TLS; never uses provider/player networks."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parents[1] / 'tools'))
from m2_bridge import Contract, FixtureService, server
from m2_discovery import DiscoveryJobs, DiscoveryJobError, FixtureDiscovery
from m2_security import Vault, Pairing
from m2_certificates import create
from m2_client import Client
from pi_bridge import TrialContract, ConnectedBridge, allowed
from music_discovery import DiscoveryError, MusicDiscovery, validate_discovery_result
from test_music_discovery import Opener


RESULT = {'summary': 'Acoustic women singers from the 1990s',
          'suggestions': [{'query': 'Tracy Chapman New Beginning', 'kind': 'albums',
                           'reason': 'A possible acoustic-led album to explore.'}],
          'constraints': ['1990s', 'Female vocals', 'Acoustic'],
          'warnings': ['Catalogue availability and recording attributes require verification.']}


class BlockingProvider:
    def __init__(self, error=None):
        self.started, self.release = threading.Event(), threading.Event()
        self.calls, self.error = [], error
    def discover(self, prompt, context=''):
        self.calls.append((prompt, context))
        self.started.set()
        if not self.release.wait(3): raise AssertionError('Test did not release provider')
        if self.error: raise self.error
        return copy.deepcopy(RESULT)


def finish(jobs, device, job_id):
    for _ in range(100):
        data = jobs.status(device, job_id)
        if data['status'] != 'pending': return data
        threading.Event().wait(.005)
    raise AssertionError('Discovery worker did not finish')


class DiscoveryJobTests(unittest.TestCase):
    def test_async_owner_idempotency_conflict_and_busy(self):
        provider = BlockingProvider()
        jobs = DiscoveryJobs(provider)
        first = jobs.start('phone', 'request', 'Music', 'Earlier brief')
        try:
            self.assertTrue(provider.started.wait(1))
            self.assertEqual(first['status'], 'pending')
            self.assertEqual(jobs.start('phone', 'request', 'Music', 'Earlier brief')['job_id'], first['job_id'])
            for call, code in ((lambda: jobs.start('phone', 'request', 'Different'), 'REQUEST_ID_CONFLICT'),
                               (lambda: jobs.start('phone', 'another', 'Music'), 'DISCOVERY_BUSY'),
                               (lambda: jobs.status('other-phone', first['job_id']), 'DISCOVERY_NOT_FOUND')):
                with self.assertRaises(DiscoveryJobError) as caught: call()
                self.assertEqual(caught.exception.code, code)
            self.assertEqual(len(provider.calls), 1)
        finally: provider.release.set()
        done = finish(jobs, 'phone', first['job_id'])
        self.assertEqual(done['result'], RESULT)
        self.assertEqual(jobs.start('phone', 'request', 'Music', 'Earlier brief'), done)

    def test_stage_metrics_are_integer_bounded_and_pickup_wait_is_separate(self):
        now = [0.0]
        provider = BlockingProvider()
        provider.last_timings_ms = {'model_ms': 100.4, 'catalogue_ms': 200.6,
            'fast_path_ms': float('nan'), 'provider_total_ms': 350.1, 'private_prompt': 'never expose'}
        provider.last_route = 'secret-route'
        jobs = DiscoveryJobs(provider, lambda: now[0])
        first = jobs.start('phone', 'one', 'Music')
        self.assertEqual(first['retry_after_ms'], 250)
        self.assertTrue(provider.started.wait(1))
        now[0] = 0.4; provider.release.set()
        done = finish(jobs, 'phone', first['job_id'])
        self.assertEqual(done['timings_ms'], {'model_ms': 100, 'catalogue_ms': 201,
            'provider_total_ms': 350, 'job_total_ms': 400, 'bridge_overhead_ms': 50, 'ready_wait_ms': 0})
        self.assertEqual(done['route'], 'ai')
        now[0] = 0.65
        self.assertEqual(jobs.status('phone', first['job_id'])['timings_ms']['ready_wait_ms'], 250)
        self.assertNotIn('private_prompt', str(done)); self.assertNotIn('secret-route', str(done))

    def test_timeout_late_result_expiry_and_bounded_retention(self):
        now = [0]
        provider = BlockingProvider()
        jobs = DiscoveryJobs(provider, lambda: now[0])
        first = jobs.start('phone', 'one', 'Music')
        self.assertTrue(provider.started.wait(1))
        now[0] = 36
        self.assertEqual(jobs.status('phone', first['job_id'])['error_code'], 'DISCOVERY_TIMEOUT')
        now[0] = 121
        with self.assertRaises(DiscoveryJobError): jobs.status('phone', first['job_id'])
        # Expiring a still-running worker does not permit another chargeable call.
        with self.assertRaises(DiscoveryJobError): jobs.start('phone', 'two', 'Music')
        provider.release.set()
        fixture = DiscoveryJobs(FixtureDiscovery(), lambda: now[0])
        for i in range(8): fixture.start('phone', str(i), 'Music')
        with self.assertRaises(DiscoveryJobError): fixture.start('phone', 'nine', 'Music')
        now[0] += 121
        self.assertEqual(fixture.start('phone', 'new', 'Music')['status'], 'completed')

    def test_provider_errors_are_sanitized_without_retry(self):
        for error, code in ((RuntimeError('secret-text'), 'DISCOVERY_UNAVAILABLE'),
                            (DiscoveryError('secret', 'DISCOVERY_INVALID_RESPONSE'), 'DISCOVERY_INVALID_RESPONSE'),
                            (DiscoveryError('secret', 'DISCOVERY_TIMEOUT'), 'DISCOVERY_TIMEOUT')):
            with self.subTest(code=code):
                provider = BlockingProvider(error)
                jobs = DiscoveryJobs(provider)
                first = jobs.start('phone', 'one', 'Music')
                provider.release.set()
                done = finish(jobs, 'phone', first['job_id'])
                self.assertEqual(done['error_code'], code)
                self.assertNotIn('secret', json.dumps(done))
                self.assertEqual(len(provider.calls), 1)

    def test_not_configured_and_invalid_input_do_not_start(self):
        with self.assertRaises(DiscoveryJobError) as caught: DiscoveryJobs().start('p', 'r', 'Music')
        self.assertEqual(caught.exception.code, 'NOT_CONFIGURED')
        provider = BlockingProvider()
        jobs = DiscoveryJobs(provider)
        for prompt, context in (('', ''), (' ', ''), ('é'*501, ''), ('Music', 'é'*1501)):
            with self.assertRaises(ValueError): jobs.start('p', 'r', prompt, context)
        self.assertEqual(provider.calls, [])


class DiscoveryContractTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.vault = Vault(Path(self.temp.name) / 'vault')
    def tearDown(self):
        self.vault.close()
        self.temp.cleanup()
    def request(self, contract, action, args, rid='a'*32, device='phone'):
        return contract.handle(device, {'version': 1, 'request_id': rid, 'action': action, 'args': args})

    def test_fixture_shape_limits_and_no_player_mutation(self):
        service = FixtureService()
        contract = TrialContract(service, self.vault)
        self.assertTrue(allowed('discover', {'prompt': 'Music'}, False))
        self.assertTrue(allowed('discovery_status', {'job_id': 'a'*32}, False))
        reply = self.request(contract, 'discover', {'prompt': 'Music'})
        self.assertTrue(reply['fixture'])
        self.assertEqual(reply['data']['status'], 'completed')
        self.assertEqual(len(reply['data']['result']['suggestions']), 3)
        self.assertLess(len(json.dumps(reply).encode()), 32768)
        for args in ({}, {'prompt': ' '}, {'prompt': 'é'*501}, {'prompt': 'Music', 'context': 'é'*1501}, {'prompt': 'Music', 'audio': 'no'}):
            self.assertEqual(self.request(contract, 'discover', args)['outcome'], 'rejected')
        self.assertEqual(self.request(contract, 'discovery_status', {'job_id': '../secret'})['error']['code'], 'INVALID_ARGUMENT')
        self.assertEqual(service.naim.calls, [])
        self.assertEqual(self.vault.data['commands'], {})

    def test_pending_and_error_leave_snapshot_freshness_and_vault_unmodified(self):
        service = FixtureService()
        service.ai = BlockingProvider(RuntimeError('private'))
        contract = TrialContract(service, self.vault)
        self.request(contract, 'snapshot', {})
        before = dict(contract.fresh)
        reply = self.request(contract, 'discover', {'prompt': 'Music'})
        try:
            self.assertTrue(service.ai.started.wait(1))
            self.assertTrue(contract.lock.acquire(False)); contract.lock.release()
            self.assertTrue(self.vault.lock.acquire(False)); self.vault.lock.release()
            self.assertEqual(self.request(contract, 'snapshot', {})['outcome'], 'observed')
            self.assertEqual(self.request(contract, 'search', {'query': 'Blue'})['outcome'], 'observed')
        finally: service.ai.release.set()
        finish(contract.discovery, 'phone', reply['data']['job_id'])
        fresh = dict(contract.fresh)
        self.assertEqual(self.request(contract, 'discovery_status', {'job_id': reply['data']['job_id']})['data']['status'], 'failed')
        self.assertEqual(contract.fresh, fresh)
        self.assertEqual(set(contract.fresh), set(before))
        self.assertEqual(self.vault.data['commands'], {})
        self.assertEqual(service.naim.calls, [])

    def test_pi_injection_is_optional_and_does_not_read_library_in_worker(self):
        self.vault.update(lambda d: d.update(tidal={'client_id': 'fixture', 'client_secret': 'fixture'}))
        self.assertIsNone(ConnectedBridge(object(), self.vault).ai)
        provider = FixtureDiscovery()
        service = ConnectedBridge(object(), self.vault, ai=provider)
        contract = TrialContract(service, self.vault)
        with patch.object(service, 'request', side_effect=AssertionError('worker accessed shared service')):
            self.assertEqual(self.request(contract, 'discover', {'prompt': 'Music'})['data']['status'], 'completed')

    def test_actual_single_worker_tls_remains_responsive_and_revocation_blocks_poll(self):
        root = Path(self.temp.name)
        create(root / 'tls')
        service = FixtureService()
        service.ai = BlockingProvider()
        contract = TrialContract(service, self.vault)
        pairing = Pairing(self.vault)
        httpd = server(contract, pairing, root / 'tls/trust.pem', root / 'tls/key.pem', port=0)
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            client = Client(f'https://127.0.0.1:{httpd.server_port}', root / 'tls/trust.pem')
            with self.assertRaises(urllib.error.HTTPError): client.request('discover', {'prompt': 'Music'})
            auth = client.pair(pairing.issue())
            first = client.request('discover', {'prompt': 'Music'})['data']
            self.assertTrue(service.ai.started.wait(1))
            # These finish while provider remains blocked, on the original single worker.
            self.assertEqual(client.request('snapshot')['outcome'], 'observed')
            self.assertEqual(client.request('discovery_status', {'job_id': first['job_id']})['data']['status'], 'pending')
            pairing.revoke(auth['device'])
            with self.assertRaises(urllib.error.HTTPError) as caught:
                client.request('discovery_status', {'job_id': first['job_id']})
            self.assertEqual(caught.exception.code, 401)
            self.assertEqual(service.naim.calls, [])
        finally:
            service.ai.release.set()
            httpd.shutdown(); httpd.server_close(); thread.join(2)


class DiscoveryPlanTests(unittest.TestCase):
    def test_schema_and_prompt_keep_exact_targets_constraints_and_no_model_ids(self):
        output = copy.deepcopy(RESULT)
        output['suggestions'][0]['reference'] = 'invented'
        opener = Opener({'status': 'completed', 'output': [{'type': 'message', 'content': [{'type': 'output_text', 'text': json.dumps(output)}]}]})
        result = MusicDiscovery('fixture', opener=opener).discover('More acoustic', 'Female vocals from the 1990s')
        self.assertEqual(result, RESULT)
        sent = json.loads(opener.requests[0].data)
        self.assertEqual(sent['text']['format']['schema']['properties']['suggestions']['items']['properties']['kind']['enum'], ['artists', 'albums', 'tracks', 'playlists'])
        self.assertIn('preserving constraints', sent['instructions'])
        self.assertIn('preserve the named target', sent['instructions'])
        self.assertFalse(sent['store'])
        self.assertNotIn('tools', sent)

    def test_empty_clarification_and_adversarial_output_bounds(self):
        clarification = {'summary': 'Which music should be more danceable?', 'suggestions': [], 'constraints': [], 'warnings': []}
        self.assertEqual(validate_discovery_result(clarification), clarification)
        bad = []
        for field, value in (('summary', 'é'*501), ('suggestions', {}), ('warnings', ['x']*5), ('constraints', ['x']*9)):
            item = copy.deepcopy(RESULT); item[field] = value; bad.append(item)
        for field, value in (('kind', 'audio'), ('query', 'é'*129), ('reason', 'é'*301)):
            item = copy.deepcopy(RESULT); item['suggestions'][0][field] = value; bad.append(item)
        duplicate = copy.deepcopy(RESULT); duplicate['suggestions'] *= 2; bad.append(duplicate)
        bad.extend([None, [], {}, {'summary': 'Missing other fields'}])
        for item in bad:
            with self.subTest(item=item), self.assertRaises(DiscoveryError): validate_discovery_result(item)
        for output in (None, [None], [{'type': 'message', 'content': [None]}]):
            with self.assertRaises(DiscoveryError):
                MusicDiscovery('fixture', opener=Opener({'status': 'completed', 'output': output})).discover('Music')


if __name__ == '__main__': unittest.main()
