import unittest
from prompt_archive.merge_system import consolidate


def record(category, name, text, path=None, model=None):
    result = {'category':category, 'name':name, 'text':text, 'source_path':path or name,
              'description':'fixture'}
    if model is not None:
        result['model'] = model
    return result


class MergeSystemTests(unittest.TestCase):
    def test_one_file_per_model_absorbs_included_fragments_and_keeps_other_prompts_separate(self):
        inputs = [record('assembled-system-prompts','gpt-a','header\nSHARED\ntail','a','gpt-a'),
                  record('assembled-system-prompts','gpt-b','other\nSHARED\nlast','b','gpt-b'),
                  record('system-prompts','shared','SHARED','shared-source'),
                  record('system-prompts','review','Review-only text','review-source'),
                  record('tools','read','Read file','tool-source')]
        out = consolidate('codex', 'official', inputs)
        systems = [r for r in out if r['category']=='system-prompts']
        self.assertEqual([r['model'] for r in systems], ['gpt-a','gpt-b'])
        self.assertTrue(all('shared-source' in r['evidence_paths'] for r in systems))
        extra = [r for r in out if r['category']=='other-prompts']
        self.assertEqual(len(extra),1)
        self.assertIn('Review-only text', extra[0]['text'])
        self.assertNotIn('Review-only text', systems[0]['text'])
        self.assertIn('不代表运行时顺序',extra[0]['description'])
        self.assertEqual(len([r for r in out if r['category']=='tools']),1)

    def test_mutually_exclusive_product_modes_share_one_markdown_but_not_one_request(self):
        variants=[record('assembled-system-prompts','main','Main prompt'),
                  record('assembled-system-prompts','override','Alternate prompt')]
        result=consolidate('mimo-code','official',variants)
        self.assertEqual(len(result),1)
        self.assertEqual(result[0]['category'],'system-prompts')
        self.assertIn('互斥',result[0]['description'])
        self.assertLess(result[0]['text'].index('Main prompt'),result[0]['text'].index('Alternate prompt'))

    def test_third_party_unordered_claude_fragments_are_not_claimed_complete(self):
        records=[record('system-prompts','part-b','B'),record('system-prompts','part-a','A')]
        [result]=consolidate('claude-code-system-prompts','third-party',records)
        self.assertIn('不代表运行时拼接顺序',result['text'])
        self.assertFalse(result['runtime_order_known'])
        self.assertEqual(result['evidence_paths'],['part-b','part-a'])

    def test_independent_leak_snapshots_are_not_merged(self):
        records=[record('system-prompts','model-a','A'),record('system-prompts','model-b','B')]
        self.assertEqual(consolidate('system-prompts-leaks','third-party',records),records)
