import json
import sys
import tempfile
import threading
import unittest
import urllib.error
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from m2_security import Vault, Pairing
from m2_bridge import Contract, FixtureService, server
from m2_client import Client
from m2_certificates import create
from m2_trust import load_trust_update
from pi_bridge import process_revocation


class TrustRenewalTests(unittest.TestCase):
    def test_authenticated_transition_revocation_and_restart(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp); create(path / 'tls')
            vault = Vault(path / 'vault'); pair = Pairing(vault)
            contract = Contract(FixtureService(), vault)
            contract.trust_update = {'generation': 1, 'trust_pem': 'synthetic', 'sha256': '0' * 64}
            host = server(contract, pair, path / 'tls/trust.pem', path / 'tls/key.pem', port=0)
            threading.Thread(target=host.serve_forever, daemon=True).start()
            try:
                client = Client('https://127.0.0.1:' + str(host.server_port), path / 'tls/trust.pem')
                with self.assertRaises(urllib.error.HTTPError) as error:
                    client.request('snapshot', {'trust_generation': 0})
                self.assertEqual(error.exception.code, 401)
                enrollment = client.pair(pair.issue())
                self.assertEqual(client.request('snapshot', {'trust_generation': 0})['data']['trust_update']['generation'], 1)
                self.assertNotIn('trust_update', client.request('snapshot', {'trust_generation': 1})['data'])
                self.assertNotIn('trust_update', client.request('snapshot')['data'])
                for bad in (-1, True, '1', 2147483648):
                    self.assertEqual(client.request('snapshot', {'trust_generation': bad})['outcome'], 'rejected')
                (path / 'revoke-device.json').write_text(json.dumps({'device': enrollment['device']}))
                process_revocation(path, pair)
                self.assertTrue(json.loads((path / 'revocation-result.json').read_text())['revoked'])
                with self.assertRaises(urllib.error.HTTPError) as error:
                    client.request('snapshot', {'trust_generation': 0})
                self.assertEqual(error.exception.code, 401)
                self.assertEqual(contract.service.naim.calls, [])
            finally:
                host.shutdown(); host.server_close(); vault.close()
            vault = Vault(path / 'vault')
            try:
                with self.assertRaises(PermissionError): Pairing(vault).authenticate(enrollment['credential'])
                (path / 'revoke-device.json').write_text('{"device":"../bad"}')
                process_revocation(path, Pairing(vault))
                self.assertFalse(json.loads((path / 'revocation-result.json').read_text())['revoked'])
            finally: vault.close()

    def test_manifest_rejects_malformed_and_oversized_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'trust-update.json'
            self.assertIsNone(load_trust_update(path))
            for value in ({'generation': True, 'trust_pem': 'bad'},
                          {'generation': 1, 'trust_pem': 'x' * 8193},
                          {'generation': 1, 'trust_pem': 'invalid'}):
                path.write_text(json.dumps(value))
                with self.assertRaises(ValueError): load_trust_update(path)
