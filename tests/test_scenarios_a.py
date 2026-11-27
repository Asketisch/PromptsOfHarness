import hashlib
import json
import unittest
from unittest.mock import patch

from prompt_archive import scenarios_a


class CodexBaseInstructionScenarioTests(unittest.TestCase):
    def setUp(self):
        self.evidence_path = 'reviewed/renderer.rs'
        self.evidence = b'unchanged reviewed renderer'
        self.blobs = {self.evidence_path: self.evidence}
        patcher = patch.object(scenarios_a, 'RENDERER_EVIDENCE', {
            self.evidence_path: hashlib.sha256(self.evidence).hexdigest(),
        })
        patcher.start()
        self.addCleanup(patcher.stop)

    def set_models(self, models):
        self.blobs[scenarios_a.CATALOG_PATH] = json.dumps({'models': models}).encode('utf-8')

    def extract(self):
        return scenarios_a.codex_base_instruction_scenarios(self.blobs.get)

    def test_model_variants_preserve_exact_text_and_role(self):
        first = '  请检查。\r\nExamples: plugin://{{plugin_id}} and app://{{connector_id}}.\n'
        second = 'Different model instructions.\n\n'
        self.set_models([
            {'slug': 'test-a', 'model_messages': {'instructions_template': first}},
            {'slug': 'test-b', 'model_messages': {
                'instructions_template': second,
                'instructions_variables': None,
                'persistent_instructions': 'Independent runtime text.',
            }},
        ])

        scenarios = self.extract()

        self.assertEqual([item['model'] for item in scenarios], ['test-a', 'test-b'])
        self.assertEqual([item['content'] for item in scenarios], [first.encode(), second.encode()])
        for item in scenarios:
            self.assertEqual(item['id'], f"bundled-{item['model']}-base-instructions")
            self.assertEqual(item['scope'], 'complete-model-base-message')
            self.assertEqual(item['role'], 'developer')
            self.assertEqual(item['source_path'], scenarios_a.CATALOG_PATH)
            self.assertIn(self.evidence_path, item['evidence_paths'])
            self.assertTrue(item['assumptions'])
            self.assertTrue(item['limitations'])

    def test_missing_or_changed_renderer_evidence_is_rejected(self):
        for evidence in (None, b'modified renderer'):
            with self.subTest(evidence=evidence):
                self.blobs[self.evidence_path] = evidence
                with self.assertRaisesRegex(ValueError, 'renderer evidence needs review'):
                    self.extract()

    def test_missing_catalog_or_models_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'catalog is missing'):
            self.extract()

        self.set_models([])
        with self.assertRaisesRegex(ValueError, 'no model entries'):
            self.extract()

    def test_unknown_template_delimiters_are_rejected(self):
        for template in ('{{custom}}', '{% include %}', '${custom}'):
            with self.subTest(template=template):
                self.set_models([
                    {'slug': 'test-a', 'model_messages': {'instructions_template': template}},
                ])
                with self.assertRaisesRegex(ValueError, 'instruction placeholder for test-a'):
                    self.extract()

    def test_missing_or_unreviewed_model_messages_are_rejected(self):
        for messages in (None, {'instructions_template': 'Text', 'instructions_variables': {}}):
            with self.subTest(messages=messages):
                self.set_models([{'slug': 'test-a', 'model_messages': messages}])
                with self.assertRaisesRegex(ValueError, 'base-instruction representation for test-a'):
                    self.extract()

    def test_missing_empty_or_nonstring_instruction_is_rejected(self):
        for messages in ({}, {'instructions_template': ''}, {'instructions_template': 42}):
            with self.subTest(messages=messages):
                self.set_models([{'slug': 'test-a', 'model_messages': messages}])
                with self.assertRaisesRegex(ValueError, 'nonempty literal base instructions for test-a'):
                    self.extract()

    def test_duplicate_model_slugs_are_rejected(self):
        model = {'slug': 'test-a', 'model_messages': {'instructions_template': 'Text'}}
        self.set_models([model, model])
        with self.assertRaisesRegex(ValueError, 'Duplicate Codex catalog model slug'):
            self.extract()

    def test_invalid_or_missing_model_slug_is_rejected(self):
        for model in ({}, {'slug': '../outside'}):
            with self.subTest(model=model):
                self.set_models([model])
                with self.assertRaisesRegex(ValueError, 'Invalid Codex catalog model slug'):
                    self.extract()
