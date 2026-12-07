"""Version 1 bounded controller contract. Default adapter is SILENT FIXTURE."""
import argparse
import hashlib
import http.server
import json
import re
import ssl
import threading
import time
import uuid

from controller_service import Bridge
from m2_artwork import ArtworkDelivery, fixture_jpeg, fixture_portrait, SIDE, MAX_SIDE, CHUNK_PIXELS
from m2_security import Pairing, Vault
from m2_discovery import DiscoveryJobs, DiscoveryJobError, FixtureDiscovery

MAX_REQUEST = 8192
from m2_limits import MAX_RESPONSE
PAGE_SIZE = 12
MUTATIONS = {'play', 'amplifier', 'transport', 'library_save'}
FIELDS = {'snapshot': {'trust_generation'}, 'search': {'query', 'kind', 'cursor', 'result_id', 'offset'},
          'discover': {'prompt', 'context'}, 'discovery_status': {'job_id'},
          'artist_bio': {'reference'}, 'browse': {'reference', 'offset'}, 'queue': {'offset'},
          'library_state': {'reference'}, 'library_save': {'reference', 'saved'},
          'play': {'reference'}, 'amplifier': {'direction'}, 'transport': {'command', 'expected_reference', 'expected_state'},
          'voice_review': {'fixture'}, 'suggest': {'prompt'},
          'library_page': {'kind', 'cursor', 'offset'}, 'artwork': {'reference', 'side', 'pixel_offset', 'encoding'},
          'battery_report': {'level', 'charging', 'client_id'}, 'charge?': set()}


def configured_service(vault):
    """Explicit opt-in wiring for a provisioned host; never invoked by fixtures."""
    from naim_client import NaimClient
    from tidal_catalog import TidalCatalog
    from m2_library import PersistentLibrary
    config = vault.data.get('provider_config', {})
    naim = NaimClient(config['ndx_address'])
    catalog = TidalCatalog(config['client_id'], config['client_secret'], config.get('country', 'GB'))
    service = Bridge(naim, catalog)
    service.library = PersistentLibrary(catalog, vault)
    return service


class FixtureNaim:
    """No sockets, audio, physical microphone or inferred amplifier level."""
    def __init__(self):
        self.title = 'A Still Morning'
        self.transport_state = '2'
        self.art_variant = 0
        self.track_index = 0
        self.position_ms = 76000
        self.calls = []
    def status(self):
        return {'title': self.title, 'artist': 'River Stone Ensemble', 'album': 'Listening Studies',
                'transportState': self.transport_state, 'sourceDetail': 'tidal', 'duration': 330000, 'transportPosition': self.position_ms}
    @property
    def reference(self): return f'inputs/tidal/tracks/{101+self.track_index}'
    def queue(self):
        return {'children': [{'ussi': self.reference, 'title': self.title}]}
    def browse(self, reference, offset=0):
        kind = reference.split('/')[2]
        title = ('River Stone Ensemble' if kind == 'artists' else 'A Still Morning' if kind == 'tracks' else
                 'An exceptionally long album title for seated reading and layout trials')
        for i,track_title in enumerate(('A Still Morning','Soft Light','Quiet Hours')):
            if reference==f'inputs/tidal/tracks/{101+i}': title=track_title
        child = 'inputs/tidal/albums/1' if kind == 'artists' else 'inputs/tidal/tracks/101'
        return {'ussi': reference, 'class': {'albums':'object.tidalAlbum', 'tracks':'object.tidalTrack',
                'artists':'object.tidalArtist', 'playlists':'object.tidalPlaylist'}.get(kind),
                'artist': 'River Stone Ensemble', 'title': title,
                'children': [{'ussi': child, 'title': 'Listening Studies' if kind == 'artists' else 'A Still Morning'}], 'totalCount': 1}
    def play(self, reference, placement):
        self.art_variant = 1
        self.calls.append(('play', reference, placement)); self.transport_state = '2'; self.track_index = 0; self.position_ms = 0
        for i in range(3):
            if reference==f'inputs/tidal/tracks/{101+i}': self.track_index=i
        self.title=('A Still Morning','Soft Light','Quiet Hours')[self.track_index]
    def amplifier_nudge(self, direction):
        self.calls.append(('amplifier', direction))
    def transport(self, command):
        self.calls.append(('transport', command))
        if command == 'pause': self.transport_state = '3'
        elif command == 'resume': self.transport_state = '2'
        elif command in ('next','prev'):
            self.track_index=(self.track_index+(1 if command=='next' else -1))%3
            self.title=('A Still Morning','Soft Light','Quiet Hours')[self.track_index]
            self.position_ms=0


class FixtureService(Bridge):
    fixture = True
    def __init__(self):
        super().__init__(FixtureNaim())
        self.ai = FixtureDiscovery()
        self.fixture_images = {self.cover('https://resources.tidal.com/images/fixture/a.jpg'): fixture_jpeg(),
                               self.cover('https://resources.tidal.com/images/fixture/b.jpg'): fixture_jpeg(True),
                               self.cover('https://resources.tidal.com/images/fixture/portrait.jpg'): fixture_portrait()}
        self.saved = {'inputs/tidal/artists/1': False, 'inputs/tidal/tracks/101': False}
    def image(self, path):
        return self.fixture_images[path]
    def request(self, action, args):
        if action == 'status':
            data = super().request(action, args)
            data['artwork'] = list(self.fixture_images)[self.naim.art_variant]
            return data
        if action == 'browse':
            data = super().request(action, args)
            data['item']['artwork'] = list(self.fixture_images)[0]
            return data
        if action in ('search', 'library_page'):
            kind = args.get('kind', 'albums')
            items = [{'reference': 'inputs/tidal/' + kind + '/' + str(i), 'title':
                      'An exceptionally long album title for seated reading' if i == 1 else 'Silent ' + kind[:-1] + ' ' + str(i),
                      'artist': 'River Stone Ensemble', 'kind': kind, 'artwork': None,
                      'saved': {1: 'saved', 2: 'unsaved'}.get(i, 'unknown')} for i in range(1, 30)]
            if action == 'library_page':
                items = [i for i in items if self.saved.get(i['reference'], i['saved'] == 'saved')]
            return {'items': items, 'cursor': None, 'result_id': 'fixture'}
        if action == 'artist_bio':
            if not re.fullmatch(r'inputs/tidal/artists/[0-9]{1,32}', args.get('reference', '')): raise ValueError('Expected artist')
            return {'reference': args['reference'], 'available': True, 'biography': 'A fictional ensemble for this silent preview. Piano, strings and soft electronic textures trace the changing light of a quiet room. Explore four imagined albums and six tracks.', 'artwork': list(self.fixture_images)[2]}
        if action == 'current_item':
            return {'reference':self.naim.reference, 'title':self.naim.title, 'kind':'tracks'}
        if action == 'related':
            return {'items':[{'reference':'inputs/tidal/albums/1','title':'Listening Studies','kind':'albums'},
                             {'reference':'inputs/tidal/artists/1','title':'River Stone Ensemble','kind':'artists'}]}
        if action == 'library_state': return {'saved': self.saved.get(args['reference'])}
        if action == 'library_save':
            self.saved[args['reference']] = args['saved']
            return {'saved': args['saved']}
        return super().request(action, args)


class ContractError(Exception):
    def __init__(self, code): self.code = code


class Contract:
    def __init__(self, service, vault, clock=time.monotonic):
        self.service, self.vault, self.clock = service, vault, clock
        self.boot = uuid.uuid4().hex
        self.lock = threading.Lock()
        self.fresh = {}
        self.revision = 0
        self.artwork = ArtworkDelivery(service, clock)
        self.last_battery_report = None
        self.trust_update = None
        self.trust_seen = {}
        self.discovery = DiscoveryJobs(getattr(service, 'ai', None), clock)

    def detail_links(self, item):
        # Only exact provider relationships; absence never becomes a search guess.
        item = dict(item)
        if item.get('kind') not in ('albums', 'tracks'): return item
        try: related = self.service.request('related', {'reference': item['reference']})['items']
        except Exception: return item
        for kind, field in (('artists', 'artist'), ('albums', 'album')):
            link = next((i for i in related if i.get('kind') == kind), None)
            if link and not (kind == 'albums' and item.get('kind') == 'albums'):
                item[field] = link['title']; item[field + '_reference'] = link['reference']
        return item

    def envelope(self, request_id, state, data=None, error=None):
        response = {'version': 1, 'request_id': request_id, 'boot_id': self.boot,
                    'outcome': state, 'fixture': bool(getattr(self.service, 'fixture', False)),
                    'data': data, 'error': {'code': error} if error else None}
        if len(json.dumps(response).encode()) > MAX_RESPONSE: raise ContractError('RESPONSE_TOO_LARGE')
        return response

    def validate(self, request):
        if not isinstance(request, dict) or set(request) != {'version', 'request_id', 'action', 'args'}:
            raise ContractError('INVALID_REQUEST')
        rid, action, args = request['request_id'], request['action'], request['args']
        if type(request['version']) is not int or request['version'] != 1: raise ContractError('VERSION_UNSUPPORTED')
        if not isinstance(rid, str) or not re.fullmatch(r'[a-zA-Z0-9_-]{16,64}', rid): raise ContractError('INVALID_REQUEST_ID')
        if not isinstance(action, str) or action not in FIELDS or not isinstance(args, dict) or set(args) - FIELDS[action]:
            raise ContractError('INVALID_ACTION')
        for key, value in args.items():
            if key in ('saved', 'charging'):
                if type(value) is not bool: raise ContractError('INVALID_ARGUMENT')
            elif key == 'trust_generation':
                if type(value) is not int or not 0 <= value <= 2147483647: raise ContractError('INVALID_ARGUMENT')
            elif key in ('level', 'side', 'pixel_offset'):
                upper = {'level': 100, 'side': MAX_SIDE, 'pixel_offset': MAX_SIDE * MAX_SIDE - 1}[key]
                if type(value) is not int or not 0 <= value <= upper: raise ContractError('INVALID_ARGUMENT')
            elif key == 'client_id':
                if not isinstance(value, str) or not re.fullmatch(r'[a-zA-Z0-9_-]{1,64}', value):
                    raise ContractError('INVALID_ARGUMENT')
            elif key == 'offset':
                if type(value) is not int or not 0 <= value <= 10000: raise ContractError('INVALID_ARGUMENT')
            elif not isinstance(value, str) or len(value.encode()) > (
                    1000 if action == 'discover' and key == 'prompt' else
                    3000 if action == 'discover' and key == 'context' else 4096 if key == 'cursor' else 256):
                raise ContractError('INVALID_ARGUMENT')
        required = {'discover': {'prompt'}, 'discovery_status': {'job_id'}, 'artist_bio': {'reference'}, 'battery_report': {'level', 'charging', 'client_id'}, 'play': {'reference'}, 'browse': {'reference'}, 'artwork': {'reference'}, 'library_state': {'reference'},
                    'library_save': {'reference', 'saved'}, 'amplifier': {'direction'}, 'transport': {'command'}}
        if not required.get(action, set()).issubset(args): raise ContractError('INVALID_ARGUMENT')
        if action == 'discover' and not args['prompt'].strip(): raise ContractError('INVALID_ARGUMENT')
        if action == 'discovery_status' and not re.fullmatch(r'[0-9a-f]{32}', args['job_id']): raise ContractError('INVALID_ARGUMENT')
        if action == 'amplifier' and args['direction'] not in ('up', 'down'): raise ContractError('INVALID_ARGUMENT')
        if ('expected_reference' in args) != ('expected_state' in args): raise ContractError('INVALID_ARGUMENT')
        if 'expected_state' in args and args['expected_state'] not in ('playing', 'paused', 'stopped'): raise ContractError('INVALID_ARGUMENT')
        if action == 'transport' and args['command'] not in ('pause', 'resume', 'stop', 'next', 'prev'): raise ContractError('INVALID_ARGUMENT')
        if action in ('search', 'library_page') and args.get('kind', 'albums') not in ('albums','tracks','artists','playlists'):
            raise ContractError('INVALID_ARGUMENT')
        if action == 'artist_bio' and not re.fullmatch(r'inputs/tidal/artists/[0-9]{1,32}', args['reference']):
            raise ContractError('INVALID_ARGUMENT')
        if action == 'artwork':
            side, offset = args.get('side', SIDE), args.get('pixel_offset', 0)
            if args.get('encoding', 'rgb565be-hex') not in ('rgb565be-hex', 'jpeg-base64'): raise ContractError('INVALID_ARGUMENT')
            if args.get('encoding') == 'jpeg-base64' and offset != 0: raise ContractError('INVALID_ARGUMENT')
            if side < 1 or offset >= side * side or offset % CHUNK_PIXELS:
                raise ContractError('INVALID_ARGUMENT')
        return rid, action, args

    def handle(self, device, request):
        rid = request.get('request_id') if isinstance(request, dict) else None
        if not isinstance(rid, str) or not re.fullmatch(r'[a-zA-Z0-9_-]{16,64}', rid): rid = None
        try:
            rid, action, args = self.validate(request)
            if not self.lock.acquire(blocking=False): raise ContractError('BUSY')
            try: return self._execute(device, rid, action, args)
            finally: self.lock.release()
        except ContractError as exc: return self.envelope(rid, 'rejected', error=exc.code)
        except Exception: return self.envelope(rid, 'rejected', error='SERVICE_UNAVAILABLE')

    def _execute(self, device, rid, action, args):
        # Starting/polling is immediate. The independent worker never holds the
        # HTTPS/vault/transport lock and cannot change freshness or command state.
        if action in ('discover', 'discovery_status'):
            try:
                data = (self.discovery.start(device, rid, args['prompt'], args.get('context', ''))
                        if action == 'discover' else self.discovery.status(device, args['job_id']))
                return self.envelope(rid, 'observed', data)
            except DiscoveryJobError as exc:
                raise ContractError(exc.code) from None
        mutation = action in MUTATIONS
        key = device + ':' + rid
        fingerprint = hashlib.sha256(json.dumps([action, args], sort_keys=True).encode()).hexdigest()
        if mutation:
            previous = self.vault.data['commands'].get(key)
            if previous:
                if previous['fingerprint'] != fingerprint: raise ContractError('REQUEST_ID_CONFLICT')
                return self.envelope(rid, previous['outcome'], error='OUTCOME_UNKNOWN' if previous['outcome'] == 'unknown' else None)
            if self.clock() - self.fresh.get(device, float('-inf')) > 5: raise ContractError('STATE_STALE')
            # Read-only preflight failures cannot create uncertain mutations.
            if action == 'transport' and 'expected_reference' in args:
                current = self.service.request('current_item', {})
                player = self.service.request('status', {})
                if current.get('reference') != args['expected_reference'] or player.get('state') != args['expected_state']:
                    raise ContractError('STATE_CHANGED')
            if action == 'play':
                reference = args['reference']
                if re.fullmatch(r'inputs/playqueue/[0-9]+', reference):
                    items = self.service.request('queue', {}).get('items', [])
                    if not any(i.get('reference') == reference for i in items): raise ContractError('NATIVE_UNRESOLVED')
                else:
                    detail = self.service.request('browse', {'reference': reference})
                    if not detail['playable']: raise ContractError('NATIVE_UNRESOLVED')
            if self.clock() - self.fresh.get(device, float('-inf')) > 5: raise ContractError('STATE_STALE')
            # Fail closed when full; never evict an ID and accidentally re-execute it.
            if len(self.vault.data['commands']) >= 10000: raise ContractError('JOURNAL_FULL')
            self.vault.update(lambda d: d['commands'].update({key: {'fingerprint': fingerprint, 'outcome': 'unknown'}}))
        try:
            if action == 'artwork':
                if args.get('encoding') == 'jpeg-base64':
                    data = self.artwork.get_jpeg(args['reference'], args.get('side', SIDE))
                else:
                    data = self.artwork.get(args['reference'], args.get('side', SIDE), args.get('pixel_offset', 0))
            elif action == 'artist_bio':
                data = self.service.request(action, args)
                self.artwork.register(data.get('artwork'))
            elif action == 'battery_report':
                # One volatile observation, receipt time owned by the bridge. No journal or NDX I/O.
                self.last_battery_report = dict(args, received_at=self.clock())
                data = {'accepted': True}
            elif action == 'charge?':
                report = self.last_battery_report
                fresh = report is not None and 0 <= self.clock() - report['received_at'] < 3600
                charge = fresh and (report['level'] < 35 or (report['level'] < 75 and report['charging']))
                reason = 'none' if report is None else 'window' if fresh else 'stale'
                data = {'charge': 'yes' if charge else 'no', 'reason': reason}
            elif action == 'snapshot':
                sampled_at = self.clock()
                player = self.service.request('status', {})
                self.artwork.register(player.get('artwork'))
                queue = self.service.request('queue', {'artwork_limit': PAGE_SIZE})
                for item in queue.get('items', [])[:PAGE_SIZE]:
                    self.artwork.register(item.get('artwork'))
                try: current = self.detail_links(self.service.request('current_item', {}))
                except Exception: current = None
                age_ms = max(0, int((self.clock() - sampled_at) * 1000))
                self.revision += 1
                data = {'player': player, 'current_item': current, 'queue': queue.get('items', [])[:PAGE_SIZE],
                        'queue_total': len(queue.get('items', [])), 'revision': self.revision,
                        'age_ms': age_ms, 'valid_for_ms': max(0, 5000 - age_ms), 'account':
                        'fixture' if getattr(self.service, 'fixture', False) else
                        ('connected' if self.service.library and self.service.library.connected else 'disconnected'),
                        'collection_writable': bool(getattr(self.service, 'fixture', False) or
                            (self.service.library and self.service.library.connected and not getattr(self.service.library, 'read_only', False)))}
                if self.trust_update is not None and 'trust_generation' in args:
                    self.trust_seen[device] = args['trust_generation']
                    if args['trust_generation'] < self.trust_update['generation']:
                        data['trust_update'] = self.trust_update
                self.fresh[device] = sampled_at
            elif action in ('voice_review', 'suggest'):
                if not getattr(self.service, 'fixture', False): raise ContractError('NOT_CONFIGURED')
                data = {'transcript': 'Find quiet instrumental albums', 'queries': ['quiet instrumental'], 'fixture': True}
            else:
                offset = args.get('offset', 0)
                passed = {k: v for k, v in args.items() if k not in ('offset','expected_reference','expected_state')}
                if action == 'browse': passed['offset'] = offset
                if action == 'queue': passed.update(artwork_offset=offset, artwork_limit=PAGE_SIZE)
                if action == 'library_page': passed['artwork_offset'] = offset
                # Read-only trial membership is a bounded positive observation, not a
                # write preflight. Preserve expiry and never infer absence from a page.
                if action == 'library_state':
                    passed['fresh'] = not getattr(self.service.library, 'read_only', False)
                data = self.service.request(action, passed)
                if action == 'browse':
                    data = {**data, 'item': self.detail_links(data['item'])}
                    self.artwork.register(data['item'].get('artwork'))
                if 'items' in data:
                    items = data['items']
                    start = 0 if action == 'browse' else offset
                    data = {**data, 'items': items[start:start + PAGE_SIZE],
                            'next_offset': offset + PAGE_SIZE if len(items) > start + PAGE_SIZE else None}
                    if action in ('queue', 'library_page'):
                        for item in data['items']: self.artwork.register(item.get('artwork'))
                    if action == 'browse' and data.get('total', 0) and offset + PAGE_SIZE < data['total']:
                        data['next_offset'] = offset + PAGE_SIZE
                if action in ('library_state', 'library_save'):
                    data['saved_state'] = {True: 'saved', False: 'unsaved', None: 'unknown'}[data.get('saved')]
            outcome = 'submitted' if mutation else 'observed'
            response = self.envelope(rid, outcome, data)
            if mutation:
                self.vault.update(lambda d: d['commands'][key].update(outcome=outcome))
                self.fresh.pop(device, None)
            return response
        except Exception as exc:
            # Optional collection membership cannot invalidate a recent player observation.
            # Keep its original timestamp: this fallback never renews freshness.
            if action == 'library_state': return self.envelope(rid, 'observed', {'saved_state': 'unknown'})
            self.fresh.pop(device, None)
            if mutation: return self.envelope(rid, 'unknown', error='OUTCOME_UNKNOWN')
            raise ContractError(exc.code if isinstance(exc, ContractError) else 'SERVICE_UNAVAILABLE') from None


def handler_for(contract, pairing):
    class Handler(http.server.BaseHTTPRequestHandler):
        def setup(self):
            super().setup(); self.connection.settimeout(5)
        def log_message(self, *args): pass
        def do_POST(self):
            status = 200
            try:
                if self.headers.get('Origin') or self.headers.get('Transfer-Encoding'):
                    raise PermissionError()
                if self.headers.get('Content-Type') != 'application/json': raise ValueError()
                length = int(self.headers.get('Content-Length', '0'))
                if not 0 < length <= MAX_REQUEST: raise ValueError()
                if self.path == '/v1/pair':
                    data = json.loads(self.rfile.read(length))
                    result = pairing.pair(data.get('code'))
                elif self.path == '/v1/request':
                    auth = self.headers.get('Authorization', '')
                    if not auth.startswith('Bearer ') or len(auth) > 128: raise PermissionError()
                    request = json.loads(self.rfile.read(length))
                    # Serialize local revocation with authentication/execution.
                    with pairing.vault.lock:
                        device = pairing.authenticate(auth[7:])
                        result = contract.handle(device, request)
                else: raise ValueError()
            except PermissionError:
                status, result = 401, {'error': {'code': 'AUTHENTICATION_REQUIRED'}}
            except Exception:
                status, result = 400, {'error': {'code': 'INVALID_REQUEST'}}
            raw = json.dumps(result).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Connection', 'close')
            self.end_headers(); self.wfile.write(raw)
    return Handler


def server(contract, pairing, cert, key, host='127.0.0.1', port=8991):
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(cert, key)
    # Bounded single-worker service: concurrent commands cannot overlap bursts.
    class TLSServer(http.server.HTTPServer):
        request_queue_size = 8
        def get_request(self):
            connection, address = self.socket.accept()
            connection.settimeout(5)
            try: return context.wrap_socket(connection, server_side=True), address
            except Exception:
                connection.close()
                raise
    httpd = TLSServer((host, port), handler_for(contract, pairing))
    return httpd


def main():
    parser = argparse.ArgumentParser(description='Authenticated SILENT FIXTURE bridge; no live commands')
    parser.add_argument('--state', default='local/m2/bridge')
    parser.add_argument('--trust-update', type=__import__('pathlib').Path)
    parser.add_argument('--cert', required=True); parser.add_argument('--key', required=True)
    parser.add_argument('--host', default='127.0.0.1'); parser.add_argument('--port', type=int, default=8991)
    parser.add_argument('--live', action='store_true', help='Use explicitly provisioned protected configuration; can control real playback')
    args = parser.parse_args()
    vault = Vault(args.state); pairing = Pairing(vault)
    service = configured_service(vault) if args.live else FixtureService()
    contract = Contract(service, vault)
    if args.trust_update:
        from m2_trust import load_trust_update
        contract.trust_update = load_trust_update(args.trust_update)
    httpd = server(contract, pairing, args.cert, args.key, args.host, args.port)
    def console():
        while True:
            try: command = input('Local admin: pair | cancel | devices | revoke DEVICE | quit\n').split()
            except EOFError: return
            try:
                if command == ['pair']: print('Single-use setup code (120 s):', pairing.issue())
                elif command == ['cancel']: pairing.cancel(); print('Setup code cancelled.')
                elif command == ['devices']: print('Controller IDs:', ', '.join(pairing.devices()) or 'none')
                elif len(command) == 2 and command[0] == 'revoke':
                    pairing.revoke(command[1]); print('Controller authorization removed.')
                elif command == ['quit']: httpd.shutdown(); return
            except Exception:
                print('Administration failed; inspect protected storage before retrying.')
    threading.Thread(target=console, daemon=True).start()
    print('LIVE native bridge ready.' if args.live else 'SILENT FIXTURE HTTPS bridge ready; provider credentials are not needed.')
    try: httpd.serve_forever()
    finally: httpd.server_close(); vault.close()


if __name__ == '__main__': main()
