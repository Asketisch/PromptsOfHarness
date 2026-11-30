import unittest
from prompt_archive.merge_system import consolidate


def record(category, name, text, path=None, model=None):
    result = {'category': category, 'name': name, 'text': text, 'source_path': path or name,
              'description': 'fixture'}
    if model is not None:
        result['model'] = model
    return result


class MergeSystemTests(unittest.TestCase):
    def test_one_file_per_model_absorbs_included_fragments_and_splits_layers(self):
        inputs = [
            record('assembled-system-prompts', 'bundled-gpt-a-base-instructions', 'header\nSHARED\ntail', 'a', 'gpt-a'),
            record('assembled-system-prompts', 'bundled-gpt-b-base-instructions', 'other\nSHARED\nlast', 'b', 'gpt-b'),
            record('system-prompts', 'shared', 'SHARED', 'shared-source'),
            record('system-prompts', 'review-rubric', 'Review-only text', 'review-source'),
            record('system-prompts', 'approval-policy', 'Approval policy text', 'approval-source'),
            record('tools', 'read', 'Read file', 'tool-source'),
        ]
        out = consolidate('codex', 'official', inputs)
        systems = [r for r in out if r['category'] == 'system-prompts' and not r['rel_path'].startswith('layers/')]
        self.assertEqual([r['rel_path'] for r in systems], ['gpt-a.md', 'gpt-b.md'])
        self.assertTrue(all('shared-source' in r['evidence_paths'] for r in systems))

        layers = [r for r in out if r['category'] == 'system-prompts' and r['rel_path'].startswith('layers/')]
        self.assertEqual(len(layers), 1)
        self.assertIn('Approval policy text', layers[0]['text'])

        extra = [r for r in out if r['category'] == 'other-prompts']
        self.assertEqual(len(extra), 1)
        self.assertIn('Review-only text', extra[0]['text'])
        self.assertEqual(len([r for r in out if r['category'] == 'tools']), 1)

    def test_mutually_exclusive_product_modes_emit_independent_files(self):
        variants = [
            record('assembled-system-prompts', 'mimo-default-assembly', 'Main prompt'),
            record('assembled-system-prompts', 'mimo-codex-assembly', 'Alternate prompt'),
        ]
        result = consolidate('mimo-code', 'official', variants)
        self.assertEqual(len(result), 2)
        self.assertEqual([r['rel_path'] for r in result], ['default.md', 'codex.md'])
        self.assertEqual(result[0]['text'], 'Main prompt')
        self.assertEqual(result[1]['text'], 'Alternate prompt')

    def test_third_party_sources_keep_individual_fragments(self):
        records = [record('system-prompts', 'part-b', 'B'), record('system-prompts', 'part-a', 'A')]
        out = consolidate('claude-code-system-prompts', 'third-party', records)
        self.assertEqual(out, records)
        self.assertEqual(consolidate('system-prompts-leaks', 'third-party', records), records)
