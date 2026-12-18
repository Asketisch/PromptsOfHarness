"""End-to-end tests for extracting prompt archives from local Git repositories."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from prompt_archive import (
    __main__ as archive,
    assembled_a,
    assembled_b,
    assembled_c,
    markdown_c,
    skills as skills_mod,
    subagents as subagents_mod,
    tool_schema as tool_schema_mod,
)
from prompt_archive.manifest import load_manifest


class ArchiveFixtures:
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.sources = self.root / "sources"
        self.config = self.root / "config"
        self.config.mkdir()
        self.output = self.root / "archive"
        self.prompt_paths = {}
        self.duplicate_records = False
        self.shared_harness = None

    def git(self, repo, *args):
        result = subprocess.run(
            ["git", "-C", str(repo), *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()

    def write(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def make_repo(self, label, files):
        repo = self.sources / label
        repo.mkdir(parents=True)
        self.git(repo, "init", "--initial-branch=main")
        self.git(repo, "remote", "add", "origin", f"https://github.com/example/{label}")
        self.git(repo, "config", "user.name", "Archive Tests")
        self.git(repo, "config", "user.email", "archive-tests@example.invalid")
        self.git(repo, "config", "commit.gpgsign", "false")
        self.git(repo, "config", "core.autocrlf", "false")
        for path, data in files.items():
            self.write(repo / path, data)
        self.git(repo, "add", "--all")
        self.git(repo, "-c", "core.hooksPath=/dev/null", "commit", "-m", "Test snapshot")
        return repo

    def extract_fixture(self, source_id, read_blob, paths):
        records = []
        tag = f"-{source_id}" if self.shared_harness else ""
        for index, path in enumerate(self.prompt_paths[source_id], 1):
            self.assertIn(path, paths)
            blob = read_blob(path)
            if not blob:
                continue
            text = blob.decode("utf-8")
            record = {
                "category": "system-prompts",
                "name": f"fixture{tag}-{index}",
                "text": text,
                "source_path": path,
                "description": "Test system prompt",
            }
            if self.shared_harness:
                record["target_vendor"] = "TestVendor"
                record["target_harness"] = self.shared_harness
            records.append(record)
        if records:
            records.append({
                "category": "tools",
                "name": f"fixture-tool{tag}",
                "text": "Read a text file from the test workspace.",
                "source_path": records[0]["source_path"],
                "description": "Test tool description",
            })
        if self.duplicate_records and records:
            records.append(records[0].copy())
        return records

    def archive_files(self):
        return {
            path.relative_to(self.output): path.read_bytes()
            for path in self.output.rglob("*")
            if path.is_file()
        }

    def rule(self, *patterns, category="system-prompts", required=True, classification="template",
             description="Fixture prompt"):
        return {
            "category": category,
            "patterns": list(patterns),
            "required": required,
            "classification": classification,
            "description": description,
        }

    def source(self, label, *rules, candidate_roots=(), prompt_paths=()):
        self.prompt_paths[label] = prompt_paths
        return {
            "id": label,
            "vendor": "TestVendor",
            "repo": f"https://github.com/example/{label}",
            "local": label,
            "kind": "official",
            "license": "MIT",
            "rules": list(rules),
            "candidate_roots": list(candidate_roots),
            "notes": ["Fixture provenance"],
        }

    def run_archive(self, *sources, real_extractors=False):
        config_file = self.config / "sources-test.json"
        config_file.write_text(json.dumps(sources), encoding="utf-8")
        stdout, stderr = StringIO(), StringIO()
        with (
            redirect_stdout(stdout), redirect_stderr(stderr),
            patch.object(markdown_c, "extract", side_effect=self.extract_fixture),
            patch.object(tool_schema_mod, "extract_tools", return_value=[]),
            patch.object(subagents_mod, "extract_subagents", return_value=[]),
            patch.object(skills_mod, "extract_skills", return_value=[]),
            patch.object(assembled_a, "extract", return_value=[]),
            patch.object(assembled_b, "extract", return_value=[]),
            patch.object(assembled_c, "extract", return_value=[]),
        ):
            code = archive.main([
                "--sources-dir", str(self.sources),
                "--config-dir", str(self.config),
                "--output", str(self.output),
            ])
        return code, stderr.getvalue()

    def run_archive_unpatched(self, *sources):
        """Run the archive CLI with every source's own extractors."""
        config_file = self.config / "sources-test.json"
        config_file.write_text(json.dumps(sources), encoding="utf-8")
        stdout, stderr = StringIO(), StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = archive.main([
                "--sources-dir", str(self.sources),
                "--config-dir", str(self.config),
                "--output", str(self.output),
            ])
        return code, stderr.getvalue()

    def read_source(self, *sources):
        code, stderr = self.run_archive(*sources)
        self.assertEqual(code, 0, stderr)
        index = load_manifest((self.output / "INDEX.md").read_text(encoding="utf-8"))
        self.assertEqual(index["format_version"], 2)
        return index["sources"][0]

class ArchiveTests(ArchiveFixtures, unittest.TestCase):
    def test_manifest_and_export_use_committed_bytes(self):
        data = "  原文\r\n".encode("utf-8")
        repo = self.make_repo("minimax-code", {
            "prompts/system.md": data,
            "prompts/implementation.ts": b"const privateImplementation = function () {};",
        })
        prompt = repo / "prompts/system.md"
        self.write(prompt, b"staged content")
        self.git(repo, "add", "prompts/system.md")
        self.write(prompt, b"unstaged content")
        self.write(repo / "prompts/untracked.md", b"untracked content")
        source = self.source(
            "minimax-code", self.rule("prompts/*"), prompt_paths=["prompts/system.md"],
        )

        result = self.read_source(source)

        self.assertEqual(result["commit"], self.git(repo, "rev-parse", "HEAD"))
        self.assertEqual(result["checked_out_branch"], "main")
        self.assertEqual(result["notes"], ["Fixture provenance"])
        entry, = [record for record in result["files"] if record["category"] == "system-prompts"]
        self.assertEqual(entry["source_path"], "prompts/system.md")
        self.assertEqual(entry["path"], "TestVendor/minimax-code/system-prompts/fixture-1.md")
        self.assertEqual(entry["bytes"], len(data))
        self.assertEqual(entry["sha256"], sha256(data).hexdigest())
        self.assertEqual((self.output / entry["path"]).read_bytes(), data)
        self.assertIn(f"/blob/{result['commit']}/prompts/system.md", entry["source_url"])
        paths = set(self.archive_files())
        self.assertEqual(
            {path.as_posix() for path in paths},
            {
                "INDEX.md", "README.md", "TestVendor/minimax-code/README.md",
                *(record["path"] for record in result["files"]),
            },
        )
        self.assertTrue(all(path.suffix == ".md" for path in paths))

    def test_candidates_are_sorted_tracked_in_scope_and_undelivered(self):
        self.make_repo("minimax-code", {
            "src/system.md": b"selected",
            "src/tool-b.json": b"candidate",
            "src/nested/prompt-a.md": b"candidate",
            "src/skill.bin": b"unsupported suffix",
            "src/notes.md": b"unrelated name",
            "src-extra/system.md": b"directory prefix only",
            "docs/system.md": b"outside candidate roots",
        })
        self.write(self.sources / "minimax-code/src/tool-local.md", b"untracked")

        result = self.read_source(self.source(
            "minimax-code", self.rule("src/**"), candidate_roots=["src/"],
            prompt_paths=["src/system.md"],
        ))

        self.assertEqual(result["unclassified_candidates"], [
            "src/nested/prompt-a.md",
            "src/tool-b.json",
        ])

    def test_globs_respect_depth_question_mark_and_character_classes(self):
        self.make_repo("minimax-code", {
            "rules/base.md": b"zero recursive components",
            "rules/team/review.md": b"one recursive component",
            "rules/team/service/review.md": b"multiple recursive components",
            "tools/tool-a1.md": b"character class match",
            "tools/tool-b2.md": b"character class match",
            "tools/tool-c3.md": b"outside character class",
            "tools/tool-a12.md": b"question mark covers one character",
            "tools/sub/tool-a1.md": b"single star cannot span a slash",
            "other/rules/team/review.md": b"pattern anchored at the repository root",
        })

        result = self.read_source(self.source(
            "minimax-code",
            self.rule("rules/**/*.md"),
            self.rule("tools/*-[ab]?.md", category="tool-definitions"),
            self.rule("optional/*.md", required=False),
            prompt_paths=["rules/base.md"],
        ))

        self.assertEqual([rule["count"] for rule in result["rules"]], [3, 2, 0])

    def test_duplicate_output_fails_without_replacing_archive(self):
        self.make_repo("minimax-code", {"prompts/system.md": b"prompt"})
        source = self.source(
            "minimax-code", self.rule("prompts/*.md"), prompt_paths=["prompts/system.md"],
        )
        self.read_source(source)
        before = self.archive_files()
        self.duplicate_records = True

        code, stderr = self.run_archive(source)

        self.assertEqual(code, 1)
        self.assertIn("duplicate Markdown output", stderr)
        self.assertEqual(self.archive_files(), before)

    def test_overlapping_patterns_are_counted_once_and_rebuild_is_byte_exact(self):
        self.make_repo("minimax-code", {"prompts/system.md": b"prompt"})
        source = self.source(
            "minimax-code", self.rule("prompts/*.md", "prompts/system.md"),
            self.rule("prompts/system.md"), prompt_paths=["prompts/system.md"],
        )
        first = self.read_source(source)
        before = self.archive_files()

        self.assertEqual(first, self.read_source(source))
        self.assertEqual([rule["count"] for rule in first["rules"]], [1, 1])
        self.assertEqual(len(first["files"]), 3)
        self.assertEqual(self.archive_files(), before)

    def test_required_pattern_fails_even_when_another_pattern_matches(self):
        self.make_repo("minimax-code", {"prompts/base.md": b"exists"})

        code, stderr = self.run_archive(self.source(
            "minimax-code", self.rule("prompts/base.md", "prompts/missing.md"),
            prompt_paths=["prompts/base.md"],
        ))

        self.assertEqual(code, 1)
        self.assertIn("required pattern has no tracked files: prompts/missing.md", stderr)
        self.assertFalse(self.output.exists())

    def test_empty_prompt_output_fails_even_when_worktree_file_has_content(self):
        repo = self.make_repo("minimax-code", {"prompts/empty.md": b""})
        self.write(repo / "prompts/empty.md", b"local edit")

        code, stderr = self.run_archive(self.source(
            "minimax-code", self.rule("prompts/empty.md"), prompt_paths=["prompts/empty.md"],
        ))

        self.assertEqual(code, 1)
        self.assertIn("extractor returned no prompt text", stderr)
        self.assertFalse(self.output.exists())

    def test_failed_later_source_keeps_existing_archive_intact(self):
        self.make_repo("minimax-code", {"prompt.md": b"first prompt"})
        self.make_repo("step-code", {"empty.md": b""})
        first = self.source("minimax-code", self.rule("prompt.md"), prompt_paths=["prompt.md"])
        second = self.source("step-code", self.rule("empty.md"), prompt_paths=["empty.md"])
        self.read_source(first)
        (self.output / "old-marker").write_bytes(b"previous archive")
        before = self.archive_files()

        code, stderr = self.run_archive(first, second)

        self.assertEqual(code, 1)
        self.assertIn("extractor returned no prompt text", stderr)
        self.assertEqual(self.archive_files(), before)
        self.assertEqual(list(self.root.glob(".prompt-archive-*")), [])

    def test_merge_prefers_configured_primary_source(self):
        self.shared_harness = "shared-harness"
        self.make_repo("step-code", {"prompts/system.md": b"alpha prompt"})
        self.make_repo("minimax-code", {"prompts/system.md": b"beta prompt"})
        alpha = self.source("step-code", self.rule("prompts/*.md"), prompt_paths=["prompts/system.md"])
        beta = self.source("minimax-code", self.rule("prompts/*.md"), prompt_paths=["prompts/system.md"])
        beta["primary"] = True

        code, stderr = self.run_archive(alpha, beta)

        self.assertEqual(code, 0, stderr)
        index = load_manifest((self.output / "INDEX.md").read_text(encoding="utf-8"))
        merged, = [s for s in index["sources"] if s["id"] == "shared-harness"]
        self.assertEqual(merged["source_id"], "minimax-code")
        self.assertEqual(merged["repo"], "https://github.com/example/minimax-code")
        self.assertEqual(merged["commit"], self.git(self.sources / "minimax-code", "rev-parse", "HEAD"))
        self.assertEqual([s["id"] for s in merged["extra_sources"]], ["step-code"])
        readme = (self.output / "TestVendor/shared-harness/README.md").read_text(encoding="utf-8")
        self.assertIn("来源：[https://github.com/example/minimax-code]", readme)
        self.assertIn("补充合并来源：[step-code](https://github.com/example/step-code)", readme)
        entries = {entry["rel_path"]: entry for entry in merged["files"] if entry["category"] == "system-prompts"}
        self.assertEqual(
            {path: entry["source_repo"] for path, entry in entries.items()},
            {
                "fixture-step-code-1.md": "https://github.com/example/step-code",
                "fixture-minimax-code-1.md": "https://github.com/example/minimax-code",
            },
        )

    def test_conflicting_primary_sources_fail(self):
        self.shared_harness = "shared-harness"
        self.make_repo("step-code", {"prompts/system.md": b"alpha prompt"})
        self.make_repo("minimax-code", {"prompts/system.md": b"beta prompt"})
        alpha = self.source("step-code", self.rule("prompts/*.md"), prompt_paths=["prompts/system.md"])
        beta = self.source("minimax-code", self.rule("prompts/*.md"), prompt_paths=["prompts/system.md"])
        alpha["primary"] = True
        beta["primary"] = True

        code, stderr = self.run_archive(alpha, beta)

        self.assertEqual(code, 1)
        self.assertIn("multiple primary sources for TestVendor/shared-harness", stderr)
        self.assertFalse(self.output.exists())

    def test_invalid_primary_flag_fails_validation(self):
        self.make_repo("minimax-code", {"prompts/system.md": b"prompt"})
        source = self.source(
            "minimax-code", self.rule("prompts/*.md"), prompt_paths=["prompts/system.md"],
        )
        source["primary"] = "yes"

        code, stderr = self.run_archive(source)

        self.assertEqual(code, 1)
        self.assertIn("invalid primary flag", stderr)
        self.assertFalse(self.output.exists())


class MistralVibeArchiveTests(ArchiveFixtures, unittest.TestCase):
    """The Mistral Vibe source runs its real extractors, without the fixtures."""

    def test_vibe_sources_are_extracted_into_the_vendor_directory(self):
        self.make_repo("mistral-vibe", {
            "vibe/core/prompts/cli.md": b"You are Mistral Vibe.\n",
            "vibe/core/prompts/explore.md": b"You are a senior engineer.\n",
            "vibe/core/tools/builtins/read_file.py": (
                b"from pydantic import BaseModel, Field\n"
                b"from vibe.core.tools.base import BaseTool, BaseToolConfig, BaseToolState\n\n\n"
                b"class ReadFileArgs(BaseModel):\n"
                b"    file_path: str = Field(description=\"The absolute path\")\n\n\n"
                b"class ReadFileResult(BaseModel):\n"
                b"    content: str\n\n\n"
                b"class ReadFile(BaseTool[ReadFileArgs, ReadFileResult, BaseToolConfig, BaseToolState]):\n"
                b"    pass\n"
            ),
            "vibe/core/tools/builtins/prompts/read_file.md": b"Read a file. Use absolute paths.\n",
            "vibe/plugins/builtins/vibe/skills/vibe/SKILL.md": b"---\nname: vibe\n---\n\nBody.\n",
        })
        source = self.source(
            "mistral-vibe",
            self.rule("vibe/core/prompts/*.md"),
            self.rule("vibe/core/tools/builtins/*.py", category="tool-definitions"),
            self.rule("vibe/core/tools/builtins/prompts/*.md", category="tool-definitions"),
            self.rule("vibe/plugins/builtins/vibe/skills/**", category="skills"),
        )

        code, stderr = self.run_archive_unpatched(source)

        self.assertEqual(code, 0, stderr)
        index = load_manifest((self.output / "INDEX.md").read_text(encoding="utf-8"))
        entry, = [s for s in index["sources"] if s["id"] == "mistral-vibe"]
        paths = {file["path"] for file in entry["files"]}
        self.assertIn("TestVendor/mistral-vibe/system-prompts/cli.md", paths)
        self.assertIn("TestVendor/mistral-vibe/tools/read_file.md", paths)
        self.assertIn("TestVendor/mistral-vibe/skills/builtin-vibe/vibe/SKILL.md", paths)
        tool = next(file for file in entry["files"] if file["path"].endswith("tools/read_file.md"))
        self.assertEqual(tool["source_path"], "vibe/core/tools/builtins/read_file.py")
        exported = self.output / tool["path"]
        self.assertIn("Read a file. Use absolute paths.", exported.read_text(encoding="utf-8"))
        self.assertIn("| `file_path` | `string` | Yes |", exported.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
