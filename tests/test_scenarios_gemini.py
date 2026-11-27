from hashlib import sha256
import unittest
from unittest.mock import patch

from prompt_archive import scenarios_gemini


class GeminiSystemInstructionScenariosTests(unittest.TestCase):
    def setUp(self):
        self.evidence_path = 'mock/test.ts'
        self.evidence_blob = b'reviewed test evidence'
        self.blobs = {
            self.evidence_path: self.evidence_blob,
        }
        evidence = {self.evidence_path: sha256(self.evidence_blob).hexdigest()}
        patcher = patch.object(scenarios_gemini, 'TEST_EVIDENCE', evidence)
        patcher.start()
        self.addCleanup(patcher.stop)

    def set_snapshot(self, entries):
        self.blobs[scenarios_gemini.SNAPSHOT_PATH] = (
            '// Vitest Snapshot v1, mock\n'
            + ''.join(
                f'\nexports[`{scenarios_gemini.SNAPSHOT_GROUP}{name} 1`] = `\n"{body}"\n`;\n'
                for name, body in entries
            )
        ).encode('utf-8')

    def extract(self):
        return scenarios_gemini.gemini_system_instruction_scenarios(self.blobs.get)

    def test_extracts_all_reviewed_models_without_trimming(self):
        entries = {
            'should use chatty system prompt for preview model': '第一段\n  \\`code\\` "quote"\n',
            'should use chatty system prompt for preview flash model': ' second ',
            'should use legacy system prompt for non-preview model': '\nthird\n',
        }
        self.set_snapshot(entries.items())

        items = self.extract()

        self.assertEqual([item['model'] for item in items], [
            'gemini-3-pro-preview', 'gemini-3-flash-preview', 'gemini-2.5-pro',
        ])
        self.assertEqual([item['content'] for item in items], [
            '第一段\n  `code` "quote"\n'.encode(), b' second ', b'\nthird\n',
        ])
        for item in items:
            self.assertEqual(item['role'], 'system')
            self.assertEqual(item['scope'], 'complete-fixture-system-instruction')
            self.assertEqual(item['evidence_paths'], [self.evidence_path])

    def test_rejects_drifted_evidence(self):
        self.blobs[self.evidence_path] = b'new unreviewed test evidence'
        with self.assertRaisesRegex(ValueError, 'snapshot test evidence needs review'):
            self.extract()

    def test_rejects_missing_or_duplicate_commit_fixtures(self):
        self.set_snapshot([])
        with self.assertRaisesRegex(ValueError, 'Expected one Gemini CLI snapshot'):
            self.extract()

        name = 'should use chatty system prompt for preview model'
        self.set_snapshot([(name, 'first'), (name, 'duplicate')])
        with self.assertRaisesRegex(ValueError, 'Expected one Gemini CLI snapshot'):
            self.extract()

    def test_rejects_interpolation_and_unreviewed_escape_syntax(self):
        name = 'should use chatty system prompt for preview model'
        for body in ('${invoke()}', r'unknown \n escape', '`premature close`'):
            with self.subTest(body=body):
                self.set_snapshot([(name, body)])
                with self.assertRaisesRegex(ValueError, 'snapshot string syntax'):
                    self.extract()

    def test_rejects_non_vitest_snapshot(self):
        self.blobs[scenarios_gemini.SNAPSHOT_PATH] = b'unsupported format'
        with self.assertRaisesRegex(ValueError, 'snapshot format needs review'):
            self.extract()
