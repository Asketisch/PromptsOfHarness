"""Tests for DeepSeek's committed prompt fixture adapter."""

import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from prompt_archive.__main__ import ArchiveError, collect
from prompt_archive.scenarios_b import deepseek_scenarios


SESSION = 'snapshots/session'
TEXT_PROMPT = f'{SESSION}/text-turn/system-prompt.expected.md'
WEB_PROMPT = f'{SESSION}/web-fetch/system-prompt.expected.md'
WEB_LOG = f'{SESSION}/web-fetch/session.v4.jsonl'


def fixture_blobs():
    blobs = {
        'snapshots/session/headless.snapshot.ts': b'// synthetic verifier\n',
        'packages/test-support/session-snapshot/src/suite.ts': b'// synthetic formatter\n',
    }
    scenarios = (
        ('text-turn', 'default', 'writer.expected.jsonl', 'deepseek-v4-flash'),
        ('web-fetch', 'web', 'session.v4.jsonl', 'deepseek-v4-pro'),
    )
    for name, composition, recording, model in scenarios:
        base = f'{SESSION}/{name}'
        blobs[f'{base}/snapshot.yml'] = (
            f'version: 1\nscenario: {name}\nprofile: headless\n'
            f'composition: {composition}\nrecording: live\n'
        ).encode()
        blobs[f'{base}/system-prompt.expected.md'] = (
            f'You are a coding assistant powered by the {model} model.\n\n'
            'Use the scenario tools.\n'
        ).encode()
        records = [
            {'type': 'system/message', 'data': {
                'turn': 1,
                'step': 1,
                'message': {
                    'role': 'system',
                    'content': [{'type': 'text', 'text': '{{system}}'}],
                },
            }},
            {'type': 'request/header', 'data': {
                'reason': 'initial',
                'header': {'config': {'provider': 'deepseek-official', 'model': model}},
            }},
        ]
        blobs[f'{base}/{recording}'] = ''.join(
            f'{json.dumps(record)}\n' for record in records
        ).encode()
    return blobs


class DeepSeekScenarioTests(unittest.TestCase):
    def test_exports_initial_fixture_bytes_and_route_metadata(self):
        blobs = fixture_blobs()
        flash, pro = deepseek_scenarios(blobs.get)

        self.assertEqual(
            [(item['id'], item['model'], item['composition']) for item in (flash, pro)],
            [
                ('deepseek-v4-flash-headless-text-turn', 'deepseek-v4-flash', 'default'),
                ('deepseek-v4-pro-headless-web-fetch', 'deepseek-v4-pro', 'web'),
            ],
        )
        for item, path in ((flash, TEXT_PROMPT), (pro, WEB_PROMPT)):
            self.assertEqual(item['source_path'], path)
            self.assertEqual(item['content'], blobs[path])
            self.assertEqual(item['provider'], 'deepseek-official')
            self.assertEqual(item['profile'], 'headless')
            self.assertEqual(item['request_phase'], 'initial')
            self.assertEqual(item['classification'], 'upstream-scenario-fixture')
            self.assertTrue(set(item['evidence_paths']).issubset(blobs))

    def test_rejects_model_mismatch_in_recorded_route(self):
        blobs = fixture_blobs()
        blobs[WEB_LOG] = blobs[WEB_LOG].replace(b'deepseek-v4-pro', b'deepseek-v4-flash')

        self.assertEqual([item['source_path'] for item in deepseek_scenarios(blobs.get)], [TEXT_PROMPT])

    def test_rejects_fixture_without_recording(self):
        blobs = fixture_blobs()
        del blobs[WEB_LOG]

        self.assertEqual([item['source_path'] for item in deepseek_scenarios(blobs.get)], [TEXT_PROMPT])

    def test_rejects_sidecar_with_later_system_message(self):
        blobs = fixture_blobs()
        blobs[TEXT_PROMPT] += b'\n<!-- system/message change 1 -->\n\nLater system text.\n'

        self.assertEqual([item['source_path'] for item in deepseek_scenarios(blobs.get)], [WEB_PROMPT])

    def test_archive_fails_when_one_required_scenario_lacks_evidence(self):
        blobs = fixture_blobs()
        del blobs[WEB_LOG]
        source = {
            'id': 'deepseek-harness',
            'vendor': 'DeepSeek',
            'repo': 'https://github.com/deepseek-ai/deepseek-harness',
            'kind': 'official',
            'license': 'MIT',
            'rules': [{
                'category': 'snapshots',
                'patterns': [f'{SESSION}/*/system-prompt.expected.md'],
                'required': True,
                'classification': 'test-fixture',
                'description': 'Synthetic snapshot sidecars',
            }],
        }
        with TemporaryDirectory() as directory:
            root = Path(directory)
            repo = root / 'repo'
            repo.mkdir()
            for path, content in blobs.items():
                file = repo / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(content)
            for args in (
                ('init', '--initial-branch=main'),
                ('remote', 'add', 'origin', 'https://github.com/deepseek-ai/deepseek-harness'),
                ('-c', 'core.autocrlf=false', 'add', '.'),
                ('-c', 'user.name=Fixture Author', '-c', 'user.email=fixture@example.invalid',
                 '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null',
                 'commit', '-m', 'Synthetic fixtures'),
            ):
                subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True)

            with self.assertRaisesRegex(ArchiveError, 'expected 2 required prompt scenarios'):
                collect(source, repo, root / 'stage')
