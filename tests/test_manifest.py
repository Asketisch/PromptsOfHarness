import unittest
from prompt_archive.manifest import dump_manifest, load_manifest


class ManifestTests(unittest.TestCase):
    def test_markdown_manifest_round_trips_and_is_deterministic(self):
        manifest = {'format_version': 1, 'sources': [{'id':'demo','vendor':'厂商','kind':'official',
                    'commit':'abc','files':[{'path':'x.md','description':'<!-- -->'}],
                    'unclassified_candidates':[]}]}
        document = dump_manifest(manifest)
        self.assertIn('| 厂商 / demo |', document)
        self.assertEqual(load_manifest(document), manifest)
        self.assertEqual(dump_manifest(load_manifest(document)), document)

    def test_invalid_or_ambiguous_manifest_is_rejected(self):
        for markdown in ('# No index', '<!-- prompt-archive-manifest-v1:not-base64 -->',
                         '<!-- prompt-archive-manifest-v1:e30= -->'):
            with self.subTest(markdown=markdown):
                with self.assertRaises(ValueError):
                    load_manifest(markdown)
