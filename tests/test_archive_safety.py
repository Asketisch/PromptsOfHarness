"""End-to-end safety checks for the prompt archive CLI."""

import unittest

from test_archive import ArchiveFixtures


class ArchiveSafetyTests(ArchiveFixtures, unittest.TestCase):
    def commit_links(self, repo, links):
        for path, target in links.items():
            link = repo / path
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(target)
        self.git(repo, "add", "--all")
        self.git(repo, "-c", "core.hooksPath=/dev/null", "commit", "-m", "Track symlinks")

    def test_relative_tracked_symlink_exports_committed_target(self):
        repo = self.make_repo("minimax-code", {"shared/source.md": b"committed target"})
        self.commit_links(repo, {"prompts/alias.md": "../shared/source.md"})
        self.write(repo / "shared/source.md", b"worktree change")

        result = self.read_source(self.source("minimax-code", self.rule("prompts/alias.md"), prompt_paths=["prompts/alias.md"]))

        entry, = [record for record in result["files"] if record["category"] == "system-prompts"]
        self.assertEqual(entry["source_path"], "prompts/alias.md")
        exported = self.output / entry["path"]
        self.assertFalse(exported.is_symlink())
        self.assertEqual(exported.read_bytes(), b"committed target")

    def test_tracked_symlink_cannot_escape_source_tree(self):
        repo = self.make_repo("minimax-code", {"anchor.md": b"fixture"})
        self.write(self.sources / "outside.md", b"outside repository")
        self.commit_links(repo, {"prompts/alias.md": "../../outside.md"})

        code, stderr = self.run_archive(self.source("minimax-code", self.rule("prompts/alias.md"), prompt_paths=["prompts/alias.md"]))

        self.assertEqual(code, 1)
        self.assertIn("unsafe or unresolved symlink at prompts/alias.md", stderr)
        self.assertFalse(self.output.exists())

    def test_tracked_symlink_cycle_fails(self):
        repo = self.make_repo("minimax-code", {"anchor.md": b"fixture"})
        self.commit_links(repo, {"prompts/a.md": "b.md", "prompts/b.md": "a.md"})

        code, stderr = self.run_archive(self.source("minimax-code", self.rule("prompts/a.md"), prompt_paths=["prompts/a.md"]))

        self.assertEqual(code, 1)
        self.assertIn("symlink cycle at prompts/a.md", stderr)
        self.assertFalse(self.output.exists())

    def test_output_symlink_to_existing_archive_is_rejected(self):
        self.make_repo("minimax-code", {"prompt.md": b"fixture"})
        source = self.source("minimax-code", self.rule("prompt.md"), prompt_paths=["prompt.md"])
        self.read_source(source)
        original = self.output
        marker = original / "old-marker"
        marker.write_bytes(b"keep existing archive")
        self.output = self.root / "archive-alias"
        self.output.symlink_to(original, target_is_directory=True)

        code, stderr = self.run_archive(source)

        self.assertEqual(code, 1)
        self.assertIn("output path is a symlink", stderr)
        self.assertTrue(self.output.is_symlink())
        self.assertEqual(marker.read_bytes(), b"keep existing archive")

    def test_origin_must_match_configured_source(self):
        repo = self.make_repo("minimax-code", {"prompt.md": b"fixture"})
        self.git(repo, "remote", "set-url", "origin", "https://github.com/another/example")

        code, stderr = self.run_archive(self.source("minimax-code", self.rule("prompt.md"), prompt_paths=["prompt.md"]))

        self.assertEqual(code, 1)
        self.assertIn("origin URL does not match configured source", stderr)
        self.assertFalse(self.output.exists())

    def test_unrecognized_output_directory_is_not_overwritten(self):
        self.make_repo("minimax-code", {"prompt.md": b"fixture"})
        source = self.source("minimax-code", self.rule("prompt.md"), prompt_paths=["prompt.md"])
        self.output.mkdir()
        marker = self.output / "user-file"
        marker.write_bytes(b"keep unrelated file")
        manifest = self.output / "INDEX.md"

        for contents in (None, b"plain text", b'{"format_version": 1, "sources": {}}'):
            with self.subTest(contents=contents):
                if contents is not None:
                    manifest.write_bytes(contents)
                code, stderr = self.run_archive(source)

                self.assertEqual(code, 1)
                self.assertIn("refusing to replace non-archive directory", stderr)
                self.assertEqual(marker.read_bytes(), b"keep unrelated file")
                self.assertEqual(manifest.read_bytes() if manifest.exists() else None, contents)

