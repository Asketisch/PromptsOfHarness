"""Load complete, normalized initial system messages from DeepSeek fixtures."""

from __future__ import annotations

from collections.abc import Callable
import json
import re


def deepseek_scenarios(read_blob: Callable[[str], bytes | None]) -> list[dict]:
    """Return verified fixture records with byte-exact prompt content.

    The reader resolves a repository-relative path in one upstream commit and
    returns None for missing or nonregular files. Only these reviewed scenario
    layouts are supported. Missing or inconsistent evidence skips the fixture.
    """
    fixtures = (
        ('text-turn', 'default', 'writer.expected.jsonl', 'deepseek-v4-flash'),
        ('web-fetch', 'web', 'session.v4.jsonl', 'deepseek-v4-pro'),
    )
    verifier = 'snapshots/session/headless.snapshot.ts'
    formatter = 'packages/test-support/session-snapshot/src/suite.ts'
    if not read_blob(verifier) or not read_blob(formatter):
        return []

    results = []
    for scenario, composition, recording, model in fixtures:
        base = f'snapshots/session/{scenario}'
        source_path = f'{base}/system-prompt.expected.md'
        manifest_path = f'{base}/snapshot.yml'
        recording_path = f'{base}/{recording}'
        prompt = read_blob(source_path)
        manifest = read_blob(manifest_path)
        events = read_blob(recording_path)
        if not prompt or not manifest or not events:
            continue

        if not _valid_fixture(prompt, manifest, events, scenario, composition, model):
            continue

        results.append({
            'id': f'{model}-headless-{scenario}',
            'scenario': scenario,
            'model': model,
            'provider': 'deepseek-official',
            'profile': 'headless',
            'composition': composition,
            'request_phase': 'initial',
            'classification': 'upstream-scenario-fixture',
            'description': (
                'Complete normalized initial system message from the named upstream '
                'headless replay fixture. The sidecar serialization can add a final newline.'
            ),
            'source_path': source_path,
            'evidence_paths': [manifest_path, recording_path, verifier, formatter],
            'content': prompt,
        })
    return results


def _valid_fixture(
    prompt: bytes, manifest: bytes, events: bytes, scenario: str, composition: str, model: str,
) -> bool:
    try:
        prompt_text = prompt.decode('utf-8')
        manifest_lines = manifest.decode('utf-8').splitlines()
        records = [json.loads(line) for line in events.splitlines() if line.strip()]
        expected_fields = {
            'version': '1',
            'scenario': scenario,
            'profile': 'headless',
            'composition': composition,
            'recording': 'live',
        }
        for key, value in expected_fields.items():
            entries = [line for line in manifest_lines if line.startswith(f'{key}:')]
            if entries != [f'{key}: {value}']:
                return False
        # The upstream formatter joins later system changes to the same file
        # with an HTML marker. These fixtures each pin one initial message.
        if (
            not prompt_text.endswith('\n')
            or '\n<!-- system/message change ' in prompt_text
            or '{{system}}' in prompt_text
            or not re.search(rf'powered by the {re.escape(model)} model\b', prompt_text)
        ):
            return False

        system_index, system = _one_event(records, 'system/message')
        header_index, header = _one_event(records, 'request/header')
        if system_index >= header_index or system['turn'] != 1 or system['step'] != 1:
            return False
        message = system['message']
        blocks = message['content']
        if message['role'] != 'system' or not blocks:
            return False
        if any(block != {'type': 'text', 'text': '{{system}}'} for block in blocks):
            return False
        route = header['header']['config']
        return (
            header['reason'] == 'initial'
            and route['provider'] == 'deepseek-official'
            and route['model'] == model
        )
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        return False


def _one_event(records: list[dict], event_type: str) -> tuple[int, dict]:
    [(index, event)] = [
        (index, event) for index, event in enumerate(records) if event.get('type') == event_type
    ]
    return index, event['data']
