import io
import json
import pathlib
import sys
import tempfile
from unittest.mock import patch
import unittest
import urllib.error

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / 'tools'))
from music_discovery import MusicDiscovery, DiscoveryError, DEFAULT_SEARCH_PROMPT, SCHEMA
from prototype_ui import Bridge


class Opener:
    def __init__(self, data):
        self.data, self.requests = data, []

    def open(self, request, timeout):
        self.requests.append(request)
        if isinstance(self.data, Exception):
            raise self.data
        return io.BytesIO(json.dumps(self.data).encode())


class DiscoveryTests(unittest.TestCase):
    def test_external_prompt_reloads_without_changing_protocol_or_credentials(self):
        answer = {'summary': 'Music.', 'suggestions': [], 'constraints': [], 'warnings': []}
        opener = Opener({'status': 'completed', 'output': [{'type': 'message', 'content': [
            {'type': 'output_text', 'text': json.dumps(answer)}]}]})
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / 'prompt.txt'
            ai = MusicDiscovery('fixture', opener=opener, prompt_path=path)
            ai.discover('quiet piano')
            self.assertEqual(json.loads(opener.requests[-1].data)['instructions'], DEFAULT_SEARCH_PROMPT)
            for text in ('Recommend known music.', 'Prefer specific recordings.\nPreserve Björk.'):
                temporary = path.with_suffix('.next')
                temporary.write_text(text, encoding='utf-8', newline='\n')
                temporary.replace(path)
                ai.discover('quiet piano')
                payload = json.loads(opener.requests[-1].data)
                self.assertEqual(payload['instructions'], text)
                self.assertEqual(payload['text']['format']['schema'], SCHEMA)
                self.assertFalse(payload['store'])
                self.assertNotIn('tools', payload)
                self.assertEqual(opener.requests[-1].get_header('Authorization'), 'Bearer fixture')
                self.assertEqual(payload['model'], 'gpt-5.4-mini-2026-03-17')

    def test_bad_prompt_edits_and_missing_file_preserve_last_valid_policy(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / 'prompt.txt'
            ai = MusicDiscovery('fixture', prompt_path=path)
            self.assertEqual(ai._search_prompt(), DEFAULT_SEARCH_PROMPT)
            path.write_text('Known good policy', encoding='utf-8')
            self.assertEqual(ai._search_prompt(), 'Known good policy')
            for raw in (b'', b'  \n', b'\xff', b'bad\x00text', b'x' * 16385):
                path.write_bytes(raw)
                self.assertEqual(ai._search_prompt(), 'Known good policy')
            path.unlink()
            self.assertEqual(ai._search_prompt(), 'Known good policy')
            path.write_text('Different policy', encoding='utf-8')
            with patch.object(pathlib.Path, 'open', side_effect=PermissionError):
                self.assertEqual(ai._search_prompt(), 'Known good policy')
            with patch.object(pathlib.Path, 'is_symlink', return_value=True):
                self.assertEqual(ai._search_prompt(), 'Known good policy')
            # A new process cannot recover an in-memory previous policy.
            path.write_bytes(b'\xff')
            self.assertEqual(MusicDiscovery('fixture', prompt_path=path)._search_prompt(), DEFAULT_SEARCH_PROMPT)

    def test_pinned_model_and_context_policy_keep_bounded_request(self):
        answer = {'summary': 'Explore quiet piano.', 'suggestions': [], 'constraints': ['quiet', 'piano'], 'warnings': []}
        response = {'status': 'completed', 'output': [{'type': 'message', 'content': [
            {'type': 'output_text', 'text': json.dumps(answer)}]}]}
        opener = Opener(response)
        MusicDiscovery('fixture', opener=opener).discover('Joni Mitchell', 'Which artist did you mean for Blue?')
        payload = json.loads(opener.requests[0].data)
        self.assertEqual(payload['model'], 'gpt-5.4-2026-03-05')
        self.assertEqual(payload['reasoning'], {'effort': 'none'})
        self.assertEqual(payload['max_output_tokens'], 1500)
        self.assertTrue(payload['text']['format']['strict'])
        self.assertFalse(payload['store'])
        self.assertEqual(json.loads(payload['input']), {'request': 'Joni Mitchell', 'previous_brief': 'Which artist did you mean for Blue?'})
        for policy in ('First combine a short answer', 'A named artist is NOT required',
                       'current request is sufficient', 'Preserve explicit preferences even when asking a question'):
            self.assertIn(policy, payload['instructions'])
        # Explicit older model overrides must not receive an unsupported parameter.
        legacy = Opener(response)
        MusicDiscovery('fixture', model='gpt-4.1-mini', opener=legacy).discover('quiet piano')
        self.assertNotIn('reasoning', json.loads(legacy.requests[0].data))

    def test_lookup_policy_is_sent_and_single_exact_choices_are_not_expanded(self):
        # Guards the outbound policy and application mapping, not live model quality.
        # The provider must still pass the recorded live acceptance matrix.
        for prompt, query, kind in [('Björk', 'Björk', 'artists'),
                                    ('album Grace by Jeff Buckley', 'Grace Jeff Buckley', 'albums'),
                                    ('track Back in Black by AC/DC', 'Back in Black AC/DC', 'tracks')]:
            with self.subTest(prompt=prompt):
                answer = {'summary': 'Find the requested music.', 'suggestions': [
                    {'query': query, 'kind': kind, 'reason': 'The named artist or work.'}], 'constraints': [], 'warnings': []}
                opener = Opener({'status': 'completed', 'output': [{'type': 'message', 'content': [
                    {'type': 'output_text', 'text': json.dumps(answer)}]}]})
                self.assertEqual(MusicDiscovery('fixture', opener=opener).discover(prompt), answer)
                payload = json.loads(opener.requests[0].data)
                self.assertEqual(json.loads(payload['input']), {'previous_brief': '', 'request': prompt})
                instructions = payload['instructions']
                for rule in ('return exactly one suggestion', 'Artist', 'include only preferences explicitly stated',
                             'Never return an artist list', 'Do not append category words', 'not greetings'):
                    self.assertIn(rule.casefold(), instructions.casefold())
                self.assertFalse(payload['store']); self.assertNotIn('tools', payload)
                self.assertEqual(len(opener.requests), 1)

    def test_broader_refinement_provider_clarification_is_preserved(self):
        answer = {'summary': 'Which artist or music should have more intricate rhythms?', 'suggestions': [],
                  'constraints': ['More intricate rhythms', 'Fewer vocals'], 'warnings': []}
        opener = Opener({'status': 'completed', 'output': [{'type': 'message', 'content': [
            {'type': 'output_text', 'text': json.dumps(answer)}]}]})
        result = MusicDiscovery('fixture', opener=opener).discover('more intricate rhythms fewer vocals')
        self.assertEqual(result, answer)
        payload = json.loads(opener.requests[0].data)
        self.assertEqual(json.loads(payload['input'])['previous_brief'], '')
        self.assertIn('If neither exists, return no suggestions', payload['instructions'])
        self.assertEqual(len(opener.requests), 1)

    def test_refinement_is_metadata_only_and_drops_extra_model_fields(self):
        answer = {'summary': 'Brighter bass grooves', 'suggestions': [{'query': 'Four Tet', 'kind': 'artists', 'reason': 'Rhythmic textures', 'reference': 'fake'}],
                  'constraints': ['More upbeat'], 'warnings': ['Suggestions require catalogue verification.']}
        opener = Opener({'status': 'completed', 'output': [{'type': 'message', 'content': [{'type': 'output_text', 'text': json.dumps(answer)}]}]})
        result = Bridge(ai=MusicDiscovery('test-secret', opener=opener)).request('discover', {'prompt': 'More upbeat', 'context': 'Like Bonobo'})
        payload = json.loads(opener.requests[0].data)
        self.assertFalse(payload['store'])
        self.assertEqual(json.loads(payload['input'])['previous_brief'], 'Like Bonobo')
        self.assertNotIn('reference', result['suggestions'][0])
        self.assertNotIn('tools', payload)
        self.assertEqual(opener.requests[0].full_url, 'https://api.openai.com/v1/responses')

    def test_input_limits_prevent_requests(self):
        opener = Opener({})
        ai = MusicDiscovery('test-secret', opener=opener)
        for prompt, context in [('', ''), ('x'*1001, ''), ('fine', 'x'*3001)]:
            with self.assertRaises(ValueError):
                ai.discover(prompt, context)
        for data, mime in [(b'x', 'text/html'), (b'', 'audio/webm'), (b'x'*(3*1024*1024+1), 'audio/webm')]:
            with self.assertRaises(ValueError):
                ai.transcribe(data, mime)
        self.assertEqual(opener.requests, [])

    def test_refusal_incomplete_and_malformed_output_are_not_results(self):
        for reply in [{'status': 'incomplete'}, {'status': 'completed', 'output': []},
                      {'status': 'completed', 'output': [{'type': 'message', 'content': [{'type': 'refusal', 'refusal': 'no'}]}]}]:
            with self.assertRaises(DiscoveryError):
                MusicDiscovery('test-secret', opener=Opener(reply)).discover('Music')

    def test_transcription_uses_fixed_endpoint_and_memory_upload(self):
        opener = Opener({'text': 'More upbeat please'})
        result = MusicDiscovery('test-secret', opener=opener).transcribe(b'synthetic-audio', 'audio/webm;codecs=opus')
        self.assertEqual(result['text'], 'More upbeat please')
        request = opener.requests[0]
        self.assertEqual(request.full_url, 'https://api.openai.com/v1/audio/transcriptions')
        self.assertIn(b'synthetic-audio', request.data)
        self.assertNotIn(b'test-secret', request.data)

    def test_errors_never_echo_credentials(self):
        error = urllib.error.HTTPError('https://api.openai.com/test-secret', 429, 'test-secret', {}, io.BytesIO(b'test-secret'))
        with self.assertRaises(DiscoveryError) as caught:
            MusicDiscovery('test-secret', opener=Opener(error)).discover('Music')
        self.assertNotIn('test-secret', str(caught.exception))
        self.assertIn('quota', str(caught.exception))
