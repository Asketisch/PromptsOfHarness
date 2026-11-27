"""Fixture tests for Markdown extractors backed by in-memory Git blobs."""

import unittest

from prompt_archive.markdown_c import extract


class MarkdownCTests(unittest.TestCase):
    def extract(self, source_id, files):
        blobs = {path: text.encode("utf-8") for path, text in files.items()}
        return extract(source_id, blobs.get, list(blobs))

    def test_minimax_skill_preserves_front_matter(self):
        skill = "packages/local-runtime/assets/skills/example/SKILL.md"
        text = "---\nname: example\ndescription: Process text\n---\n\nRead the argument.\n"
        entries = self.extract("minimax-code", {
            skill: text,
            "packages/local-runtime/assets/skills/example/scripts/helper.py": "print(1)\n",
        })

        self.assertEqual([(e["source_path"], e["category"], e["text"]) for e in entries], [
            (skill, "skills", text),
        ])

    def test_minimax_template_preserves_placeholders_and_whitespace(self):
        template = "packages/local-runtime-v2/assets/agents/_v2/coding/SYSTEM.md.hbs"
        text = "  {{#if enabled}}\r\nYou are {{persona}}.\r\n{{/if}}\r\n"
        entry, = self.extract("minimax-code", {template: text})

        self.assertEqual(entry["category"], "system-prompts")
        self.assertEqual(entry["text"], text)

    def test_minimax_tool_extracts_static_literal_without_implementation(self):
        path = "packages/agent-modules/goal/src/tool-defs.ts"
        fixture = r"""const definition = {
  description: 'Start a goal.\n' + "Use the user's objective.",
  handler: () => runWork(),
};
"""
        entry, = self.extract("minimax-code", {path: fixture})

        self.assertEqual(entry["category"], "tools")
        self.assertEqual(entry["text"], "Start a goal.\nUse the user's objective.")
        self.assertEqual(entry["source_path"], path)

    def test_third_party_catalog_preserves_original_metadata_and_categories(self):
        entries = {
            "system-prompts/system-prompt-example.md": (
                "system-prompts", "---\nvariant: recorded\n---\n\nWrite concise output.\n",
            ),
            "system-prompts/agent-prompt-example.md": (
                "agent-prompts", '<!--\nname: "Agent Prompt: Example"\n-->\nExplore the files.\n',
            ),
            "system-prompts/tool-description-example.md": ("tool-descriptions", "Read a file.\n"),
            "system-prompts/tool-parameter-example.md": ("tool-parameters", "The path to read.\n"),
            "system-prompts/skill-example.md": ("skills", "Read the input.\n"),
        }
        files = {path: text for path, (_, text) in entries.items()}
        files.update({
            "system-prompts/data-example.md": "Arbitrary embedded data.\n",
            "README.md": "Archive documentation.\n",
        })

        result = self.extract("claude-code-system-prompts", files)

        self.assertEqual({e["source_path"]: (e["category"], e["text"]) for e in result}, entries)

    def test_cross_vendor_archive_filters_documentation_and_preserves_skill(self):
        skill = "Anthropic/claude-code/skills/example/SKILL.md"
        tool = "OpenAI/tool-example.md"
        prompt = "Google/gemini-cli.md"
        entries = {
            skill: ("skills", "---\nname: example\n---\n\nFollow the instructions.\n"),
            tool: ("tool-descriptions", "Read the requested path.\n"),
            prompt: ("system-prompts", "You are a CLI agent.\n"),
            "Anthropic/artifact-types/example/SKILL.md": ("skills", "Create an example artifact.\n"),
            "Anthropic/claude-code/skills/example/references/guide.md": (
                "supporting-instructions", "Follow this usage guide.\n",
            ),
        }
        files = {path: text for path, (_, text) in entries.items()}
        files.update({
            "Anthropic/claude-code/skills/example/LICENSE.md": "License text.\n",
            "Anthropic/claude-code/skills/example/references/helper.ts": "function helper() {}",
        })

        result = self.extract("system-prompts-leaks", files)

        self.assertEqual({e["source_path"]: (e["category"], e["text"]) for e in result}, entries)

    def test_muse_system_prompts_and_supporting_instructions(self):
        entries = {
            "Meta/muse-agent/system_prompt.md": ("system-prompts", "You are Muse.\n"),
            "Meta/muse-agent/AGENTS.md": ("supporting-instructions", "Follow workspace conventions.\n"),
            "Meta/muse-agent/SOUL.md": ("supporting-instructions", "Use your own voice.\n"),
            "Meta/muse-agent/TOOLS.md": ("supporting-instructions", "Use the browser for live sites.\n"),
            "Meta/muse-agent/docs/memory.md": ("supporting-instructions", "Use memory for durable facts.\n"),
            "Meta/muse-agent/skills/example/agents/explore.md": ("agent-prompts", "Explore.\n"),
            "Meta/muse-code/muse-spark-1.3-muse-code.md": ("system-prompts", "You are Muse Code.\n"),
            "Meta/muse-code/prompts/compaction.md": ("system-prompts", "Summarize previous turns.\n"),
        }
        files = {path: text for path, (_, text) in entries.items()}
        files.update({
            "Meta/muse-agent/MEMORY.md": "Private workspace memory.\n",
            "Meta/muse-agent/USER.md": "Private user profile.\n",
        })

        result = self.extract("system-prompts-leaks", files)

        self.assertEqual({e["source_path"]: (e["category"], e["text"]) for e in result}, entries)


if __name__ == "__main__":
    unittest.main()
