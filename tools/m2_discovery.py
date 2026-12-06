"""Bounded, volatile read-only discovery jobs; workers never access the player/vault."""
import hashlib
import json
import math
import threading
import time
import uuid

from music_discovery import DiscoveryError, validate_discovery_input, validate_discovery_result


class DiscoveryJobError(Exception):
    def __init__(self, code): self.code = code


class FixtureDiscovery:
    """Deterministic text-only fixture; no remote API, microphone or player calls."""
    fixture = True

    def discover(self, prompt, context=''):
        validate_discovery_input(prompt, context)
        return {'summary': 'Quiet instrumental music for a still room.',
                'suggestions': [{'query': name, 'kind': 'artists', 'reason': reason} for name, reason in (
                    ('River Stone Ensemble', 'Soft piano and strings.'),
                    ('Quiet Shore', 'Gentle instrumental textures.'),
                    ('Still Current', 'A little more rhythmic movement.'))],
                'constraints': ['Quiet', 'Instrumental'], 'warnings': ['Silent fixture suggestions.']}


class DiscoveryJobs:
    TTL = 120
    DEADLINE = 35
    MAX_JOBS = 8

    def __init__(self, provider=None, clock=time.monotonic):
        self.provider, self.clock = provider, clock
        self.lock = threading.Lock()
        self.jobs = {}
        self.active = None

    def _prune(self):
        now = self.clock()
        for job_id, job in list(self.jobs.items()):
            if now - job['created'] >= self.TTL:
                del self.jobs[job_id]

    def _public(self, job_id, job):
        if job['status'] == 'pending' and self.clock() - job['created'] >= self.DEADLINE:
            job.update(status='failed', error_code='DISCOVERY_TIMEOUT')
        result = {'job_id': job_id, 'status': job['status']}
        if job['status'] == 'pending': result['retry_after_ms'] = 250 if self.clock() - job['created'] < 2 else 750
        elif job['status'] == 'completed':
            result['result'] = job['result']
            if 'timings_ms' in job:
                result['timings_ms'] = dict(job['timings_ms'], ready_wait_ms=min(120000, max(0, round((self.clock() - job['finished']) * 1000))))
                result['route'] = job['route']
        else: result['error_code'] = job['error_code']
        return result

    def start(self, device, request_id, prompt, context=''):
        validate_discovery_input(prompt, context)
        if self.provider is None: raise DiscoveryJobError('NOT_CONFIGURED')
        fingerprint = hashlib.sha256(json.dumps([prompt, context], ensure_ascii=False).encode()).hexdigest()
        with self.lock:
            self._prune()
            for job_id, job in self.jobs.items():
                if job['device'] == device and job['request_id'] == request_id:
                    if fingerprint != job['fingerprint']: raise DiscoveryJobError('REQUEST_ID_CONFLICT')
                    return self._public(job_id, job)
            if self.active is not None: raise DiscoveryJobError('DISCOVERY_BUSY')
            if len(self.jobs) >= self.MAX_JOBS: raise DiscoveryJobError('DISCOVERY_BUSY')
            job_id = uuid.uuid4().hex
            job = {'device': device, 'request_id': request_id, 'fingerprint': fingerprint,
                   'created': self.clock(), 'status': 'pending'}
            self.jobs[job_id] = job
            self.active = job_id
            if getattr(self.provider, 'fixture', False):
                job.update(status='completed', result=validate_discovery_result(self.provider.discover(prompt, context)))
                self.active = None
            else:
                # Capture only the text/provider. No service, user library or vault in worker.
                threading.Thread(target=self._run, args=(job_id, prompt, context), daemon=True,
                                 name='music-discovery').start()
            return self._public(job_id, job)

    def status(self, device, job_id):
        with self.lock:
            self._prune()
            job = self.jobs.get(job_id)
            if job is None or job['device'] != device: raise DiscoveryJobError('DISCOVERY_NOT_FOUND')
            return self._public(job_id, job)

    def _run(self, job_id, prompt, context):
        try:
            result = validate_discovery_result(self.provider.discover(prompt, context))
            update = {'status': 'completed', 'result': result}
            measured = getattr(self.provider, 'last_timings_ms', None)
            if isinstance(measured, dict):
                timings = {}
                for key in ('model_ms', 'catalogue_ms', 'fast_path_ms', 'provider_total_ms'):
                    value = measured.get(key)
                    if type(value) in (int, float) and math.isfinite(value) and 0 <= value <= 60000:
                        timings[key] = round(value)  # Native wire accepts integer numbers only.
                if timings:
                    update['timings_ms'] = timings
                    route = getattr(self.provider, 'last_route', '')
                    update['route'] = route if route in ('ai', 'catalogue', 'cache') else 'ai'
        except DiscoveryError as exc:
            code = exc.code if exc.code in ('DISCOVERY_TIMEOUT', 'DISCOVERY_INVALID_RESPONSE') else 'DISCOVERY_UNAVAILABLE'
            update = {'status': 'failed', 'error_code': code}
        except Exception:
            update = {'status': 'failed', 'error_code': 'DISCOVERY_UNAVAILABLE'}
        with self.lock:
            job = self.jobs.get(job_id)
            if job is not None and job['status'] == 'pending':
                if self.clock() - job['created'] >= self.DEADLINE:
                    job.update(status='failed', error_code='DISCOVERY_TIMEOUT')
                else:
                    if 'timings_ms' in update:
                        elapsed = max(0, round((self.clock() - job['created']) * 1000))
                        update['finished'] = self.clock()
                        update['timings_ms']['job_total_ms'] = elapsed
                        update['timings_ms']['bridge_overhead_ms'] = max(0, elapsed - update['timings_ms'].get('provider_total_ms', elapsed))
                    job.update(update)
            if self.active == job_id: self.active = None
