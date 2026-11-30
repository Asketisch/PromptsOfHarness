"""Tests for Skill folder preservation, companion Python/shell script migration, and filtering."""

import json
import unittest
from io import StringIO
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from prompt_archive import __main__ as archive, markdown_a
from prompt_archive.manifest import load_manifest
from prompt_archive.skills import extract_skills
from test_archive import ArchiveFixtures


class SkillMigrationTests(ArchiveFixtures, unittest.TestCase):
    def test_preserves_nested_skill_scripts_and_binary_assets(self):
        blobs = {
            'codex-rs/skills/src/assets/samples/imagegen/SKILL.md': b'---\nname: imagegen\n---\n',
            'codex-rs/skills/src/assets/samples/imagegen/scripts/image_gen.py': b'print("generate")\n',
            'codex-rs/skills/src/assets/samples/imagegen/assets/icon.png': b'\x89PNG\r\n\x1a\n',
            'codex-rs/skills/src/assets/samples/openai-docs/scripts/resolve-latest-model-info': b'#!/bin/sh\necho gpt-6\n',
        }
        recs = extract_skills('codex', blobs.get, sorted(blobs))
        by_rel = {r['rel_path']: r for r in recs}
        self.assertEqual(set(by_rel), {
            'imagegen/SKILL.md',
            'imagegen/scripts/image_gen.py',
            'imagegen/assets/icon.png',
            'openai-docs/scripts/resolve-latest-model-info',
        })
        self.assertEqual(by_rel['imagegen/scripts/image_gen.py']['asset_kind'], 'skill-script')
        self.assertEqual(by_rel['imagegen/assets/icon.png']['content'], b'\x89PNG\r\n\x1a\n')
        self.assertEqual(by_rel['openai-docs/scripts/resolve-latest-model-info']['asset_kind'], 'skill-script')

    def test_filters_test_fixtures_and_non_script_runtime_modules(self):
        blobs = {
            'packages/core/src/skills/bundled/dataviz/SKILL.md': b'# dataviz\n',
            'packages/core/src/skills/bundled/dataviz/scripts/validate_palette.js': b'module.exports = {}\n',
            'packages/core/src/skills/bundled/dataviz/scripts/validate_palette.test.js': b'test("no", () => {})\n',
            'packages/core/src/skills/bundled/loop/autonomous-loop.ts': b'export function run() {}\n',
            'packages/core/src/skills/bundled/loop/SKILL.test.ts': b'test("skip")\n',
            'packages/coding-agent/test/fixtures/skills/invalid-yaml/SKILL.md': b'invalid\n',
            'packages/local-runtime/assets/skills/pdf/scripts/__init__.py': b'',
        }
        q_recs = extract_skills('qwen-code', blobs.get, sorted(blobs))
        self.assertEqual([r['rel_path'] for r in q_recs], [
            'dataviz/SKILL.md',
            'dataviz/scripts/validate_palette.js',
        ])
        s_recs = extract_skills('step-code', blobs.get, sorted(blobs))
        self.assertEqual(s_recs, [])
        m_recs = extract_skills('minimax-code', blobs.get, sorted(blobs))
        self.assertEqual([r['rel_path'] for r in m_recs], ['pdf/scripts/__init__.py'])
        self.assertTrue(m_recs[0]['allow_empty'])

    def test_end_to_end_pipeline_allows_skill_py_but_rejects_non_skill_py(self):
        py_bytes = b'def run():\n    return 42\n'
        self.make_repo('codex', {
            'prompts/system.md': b'System base.\n',
            'codex-rs/skills/src/assets/samples/demo/SKILL.md': b'---\nname: demo\n---\n',
            'codex-rs/skills/src/assets/samples/demo/scripts/helper.py': py_bytes,
            'src/bad_tool.py': b'print("never")\n',
        })
        src = self.source('codex', self.rule('prompts/*'), self.rule('codex-rs/skills/src/assets/samples/**/*', category='skills'))
        (self.config / 'sources-test.json').write_text(json.dumps([src]), encoding='utf-8')

        fake_base = [
            {'category': 'system-prompts', 'name': 'base', 'text': 'System base.\n', 'source_path': 'prompts/system.md', 'description': 'Base'},
            {'category': 'tools', 'name': 'read', 'text': 'Read.', 'source_path': 'prompts/system.md', 'description': 'Tool'},
        ]
        stdout, stderr = StringIO(), StringIO()
        with (
            redirect_stdout(stdout), redirect_stderr(stderr),
            patch.object(markdown_a, 'extract', return_value=list(fake_base)),
        ):
            code = archive.main(['--sources-dir', str(self.sources), '--config-dir', str(self.config), '--output', str(self.output)])
        self.assertEqual(code, 0, stderr.getvalue())
        exported_py = self.output / 'TestVendor' / 'codex' / 'skills' / 'demo' / 'scripts' / 'helper.py'
        self.assertEqual(exported_py.read_bytes(), py_bytes)
        manifest = load_manifest((self.output / 'INDEX.md').read_text(encoding='utf-8'))
        entry = next(f for f in manifest['sources'][0]['files'] if f['rel_path'] == 'demo/scripts/helper.py')
        self.assertEqual(entry['asset_kind'], 'skill-script')

        # Attempting to emit non-Markdown outside `skills/` fails closed.
        bad_records = [*fake_base, {'category': 'tools', 'name': 'bad', 'rel_path': 'bad.py', 'text': 'x=1', 'source_path': 'src/bad_tool.py', 'description': 'Bad'}]
        with (
            redirect_stdout(StringIO()), redirect_stderr(stderr),
            patch.object(markdown_a, 'extract', return_value=bad_records),
        ):
            code_bad = archive.main(['--sources-dir', str(self.sources), '--config-dir', str(self.config), '--output', str(self.output)])
        self.assertEqual(code_bad, 1)
        self.assertIn('non-Markdown file outside skills/', stderr.getvalue())
