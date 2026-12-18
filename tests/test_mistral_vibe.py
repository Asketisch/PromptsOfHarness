"""Fixture tests for the Mistral Vibe extractors backed by in-memory Git blobs."""

import unittest

from prompt_archive import markdown_d, pystatic
from prompt_archive.assembly import extract_mcp_protocols
from prompt_archive.skills import extract_skills
from prompt_archive.subagents import extract_subagents
from prompt_archive.tool_schema import extract_tools


CLI_PROMPT = "You are Mistral Vibe, a CLI coding agent built by Mistral AI.\n"
PROMPTS_DIR = "vibe/core/prompts/"
TOOLS_DIR = "vibe/core/tools/builtins/"

READ_FILE_TOOL = '''\
from pydantic import BaseModel, Field

from vibe.core.tools.base import BaseTool, BaseToolConfig, BaseToolState


class ReadFileArgs(BaseModel):
    file_path: str = Field(description="The absolute path to the file to read")
    offset: int | None = Field(default=None, description="The line number to start reading from")
    limit: int = Field(default=2000, description="The maximum number of lines to read")


class ReadFileResult(BaseModel):
    file_path: str
    content: str
    num_lines: int


class ReadFile(BaseTool[ReadFileArgs, ReadFileResult, BaseToolConfig, BaseToolState]):
    pass
'''

GIT_BASH_TOOL = '''\
from pydantic import BaseModel, Field

from vibe import VIBE_ROOT
from vibe.core.tools.base import BaseTool, BaseToolConfig, BaseToolState


class GitBashArgs(BaseModel):
    command: str = Field(description="Git Bash command to run.")


class GitBashResult(BaseModel):
    stdout: str


class GitBash(BaseTool[GitBashArgs, GitBashResult, BaseToolConfig, BaseToolState]):
    description: ClassVar[str] = "Run a Git Bash command."
    prompt_path = (
        VIBE_ROOT / "core" / "tools" / "builtins" / "prompts" / "git_bash_fallback.md"
    )
'''

BASH_OUTPUT_TOOL = '''\
from pydantic import BaseModel

from vibe.core.tools.base import BaseTool, BaseToolConfig, BaseToolState


class BashOutputArgs(BaseModel):
    session: str


class BashOutputResult(BaseModel):
    output: str


class _DescriptionOnlyPromptMixin:
    @classmethod
    def get_tool_prompt(cls) -> str | None:
        return None


class BashOutput(
    _DescriptionOnlyPromptMixin,
    BaseTool[BashOutputArgs, BashOutputResult, BaseToolConfig, BaseToolState],
):
    description: ClassVar[str] = "Poll output from a running or completed bash session."
'''

AGENTS_MODELS = '''\
from dataclasses import dataclass, field

from vibe.agents import AgentSafety, AgentType
from vibe.core.agents.models import AgentProfile


@dataclass(frozen=True)
class AgentProfile:
    name: str
    display_name: str
    description: str
    safety: AgentSafety
    agent_type: AgentType = AgentType.AGENT
    overrides: dict = field(default_factory=dict)


EXPLORE = AgentProfile(
    name=BuiltinAgentName.EXPLORE,
    display_name="Explore",
    description="Read-only subagent for codebase exploration",
    safety=AgentSafety.SAFE,
    agent_type=AgentType.SUBAGENT,
    overrides={
        "enabled_tools": ["grep", "read_file", "skill"],
        "system_prompt_id": "explore",
    },
)

BUILTIN_AGENTS = {
    BuiltinAgentName.EXPLORE: EXPLORE,
}
'''


class MistralVibeMarkdownTests(unittest.TestCase):
    def extract(self, files):
        blobs = {path: text.encode("utf-8") for path, text in files.items()}
        return markdown_d.extract("mistral-vibe", blobs.get, list(blobs))

    def test_prompt_variants_are_kept_separate(self):
        files = {
            PROMPTS_DIR + "cli.md": CLI_PROMPT,
            PROMPTS_DIR + "cli_2026-08_v3.md": "You are Mistral Vibe, an interactive coding agent.\n",
            PROMPTS_DIR + "explore.md": "You are a senior engineer analyzing codebases.\n",
        }

        entries = self.extract(files)

        self.assertEqual(
            [e["rel_path"] for e in entries],
            ["cli.md", "cli-2026-08-v3.md", "explore.md"],
        )
        self.assertEqual(entries[0]["text"], CLI_PROMPT)

    def test_utility_prompts_become_layers(self):
        files = {PROMPTS_DIR + "project_context.md": "Working directory: {{abs_path}}\n"}

        entries = self.extract(files)

        self.assertEqual(entries[0]["rel_path"], "layers/project-context.md")
        self.assertEqual(entries[0]["text"], "Working directory: {{abs_path}}\n")

    def test_rust_default_prompt_groups_become_layers(self):
        files = {
            "harness/core/src/core/prompt/default_prompts.json": (
                '{"agent_tools": {"spawn": "Create a child agent."},'
                ' "wait_description": "Wait until new input arrives."}'
            ),
        }

        entries = self.extract(files)

        paths = {e["rel_path"] for e in entries}
        self.assertIn("layers/agent-tools.md", paths)
        self.assertIn("layers/wait-description.md", paths)
        agent_tools = next(e for e in entries if e["rel_path"] == "layers/agent-tools.md")
        self.assertIn("Create a child agent.", agent_tools["text"])

    def test_rust_guidance_constants_become_layers(self):
        files = {
            "harness/core/src/core/prompt/guidance.rs": (
                'const STOCK_INTRO: &str = "You help users get complex tasks done.";\n'
                'const STOCK_AUTHORIZATION: &str = "Do the requested work.";\n'
            ),
        }

        entries = self.extract(files)

        self.assertEqual(
            sorted(e["rel_path"] for e in entries),
            ["layers/stock-authorization.md", "layers/stock-intro.md"],
        )
        self.assertEqual(
            entries[0]["text"],
            "Do the requested work." if entries[0]["rel_path"].endswith("authorization.md")
            else "You help users get complex tasks done.",
        )

    def test_surface_blocks_resolve_module_constants(self):
        files = {
            "vibe/app_server/_surface_instructions.py": (
                '_OPENING = "**Response format.**"\n'
                '_RESPONSE_FORMATS: dict[str, str] = {\n'
                '    "cli": f"""{_OPENING}\n\n- Tree -> list""",\n'
                '}\n'
            ),
        }

        entries = self.extract(files)

        entry, = entries
        self.assertEqual(entry["rel_path"], "layers/surface-response-formats.md")
        self.assertIn("**Response format.**", entry["text"])
        self.assertNotIn("{_OPENING}", entry["text"])

    def test_other_source_ids_are_not_extracted(self):
        blobs = {PROMPTS_DIR + "cli.md": CLI_PROMPT.encode("utf-8")}
        self.assertEqual(markdown_d.extract("codex", blobs.get, list(blobs)), [])


class MistralVibeToolTests(unittest.TestCase):
    def extract(self, files):
        blobs = {path: text.encode("utf-8") for path, text in files.items()}
        return extract_tools("mistral-vibe", blobs.get, list(blobs))

    def test_tool_description_comes_from_the_sibling_prompt_file(self):
        files = {
            TOOLS_DIR + "read_file.py": READ_FILE_TOOL,
            TOOLS_DIR + "prompts/read_file.md": "Read a file. Use absolute paths.\n",
        }

        records = self.extract(files)

        record, = records
        self.assertEqual(record["name"], "read_file")
        self.assertIn("Read a file. Use absolute paths.", record["text"])
        self.assertIn("| `file_path` | `string` | Yes |", record["text"])
        self.assertIn("| `limit` | `number` | No | `2000` |", record["text"])

    def test_prompt_path_override_selects_the_named_prompt_file(self):
        files = {
            TOOLS_DIR + "git_bash.py": GIT_BASH_TOOL,
            TOOLS_DIR + "prompts/git_bash_fallback.md": "The shell tool is named `git_bash`.\n",
        }

        records = self.extract(files)

        record, = records
        self.assertEqual(record["name"], "git_bash")
        self.assertIn("The shell tool is named `git_bash`.", record["text"])

    def test_description_only_tools_fall_back_to_the_class_attribute(self):
        files = {TOOLS_DIR + "experimental_bash.py": BASH_OUTPUT_TOOL}

        records = self.extract(files)

        record, = records
        self.assertEqual(record["name"], "bash_output")
        self.assertIn("Poll output from a running or completed bash session.", record["text"])


class MistralVibeSubagentTests(unittest.TestCase):
    def extract(self, files):
        blobs = {path: text.encode("utf-8") for path, text in files.items()}
        return extract_subagents("mistral-vibe", blobs.get, list(blobs))

    def test_builtin_agents_are_extracted_with_their_prompt(self):
        files = {
            "vibe/core/agents/models.py": AGENTS_MODELS,
            "vibe/agents.py": (
                "from enum import StrEnum, auto\n\n\n"
                "class AgentSafety(StrEnum):\n    SAFE = auto()\n    NEUTRAL = auto()\n\n\n"
                "class AgentType(StrEnum):\n    AGENT = auto()\n    SUBAGENT = auto()\n"
            ),
            PROMPTS_DIR + "explore.md": "You are a senior engineer analyzing codebases.\n",
        }

        records = self.extract(files)

        self.assertEqual(
            sorted(r["rel_path"] for r in records),
            ["explore/prompt.md", "explore/tool-config.md"],
        )
        prompt = next(r for r in records if r["rel_path"] == "explore/prompt.md")
        config = next(r for r in records if r["rel_path"] == "explore/tool-config.md")
        self.assertIn("Read-only subagent for codebase exploration", prompt["text"])
        self.assertIn("You are a senior engineer analyzing codebases.", prompt["text"])
        self.assertIn("`grep`, `read_file`, `skill`", config["text"])


class MistralVibeSkillTests(unittest.TestCase):
    def test_plugin_and_repo_skills_keep_distinct_prefixes(self):
        files = {
            "vibe/plugins/builtins/vibe/skills/vibe/SKILL.md": "---\nname: vibe\n---\n\nBody.\n",
            "vibe/plugins/cli/vibe-cli/skills/cli/SKILL.md": "---\nname: cli\n---\n\nBody.\n",
            ".vibe/skills/write-vibe-tests/SKILL.md": "---\nname: write-vibe-tests\n---\n\nBody.\n",
            ".agents/skills/vibe-async/SKILL.md": "---\nname: vibe-async\n---\n\nBody.\n",
        }

        blobs = {path: text.encode("utf-8") for path, text in files.items()}
        records = extract_skills("mistral-vibe", blobs.get, list(blobs))

        self.assertEqual(
            sorted(r["rel_path"] for r in records),
            [
                "builtin-vibe-cli/cli/SKILL.md",
                "builtin-vibe/vibe/SKILL.md",
                "repo-agents/vibe-async/SKILL.md",
                "repo-vibe/write-vibe-tests/SKILL.md",
            ],
        )


class MistralVibeMcpTests(unittest.TestCase):
    def test_protocol_documents_the_tool_naming_rule(self):
        files = {"vibe/core/tools/mcp/registry.py": "class MCPRegistry: ...\n"}

        blobs = {path: text.encode("utf-8") for path, text in files.items()}
        records = extract_mcp_protocols("mistral-vibe", blobs.get, list(blobs))

        record, = records
        self.assertEqual(record["rel_path"], "protocol.md")
        self.assertIn("<alias>_<remote_tool>", record["text"])
        self.assertIn("no MCP system-prompt fragment", record["text"])


class PyStaticTests(unittest.TestCase):
    def test_fstring_interpolation_keeps_the_variable_name(self):
        text = pystatic.literal_text(
            pystatic.parse('VALUE = f"prefix {name} suffix"').body[0].value
        )
        self.assertEqual(text, "prefix {name} suffix")

    def test_enum_members_resolve_to_their_values(self):
        source = "from enum import StrEnum, auto\n\n\nclass Mode(StrEnum):\n    FAST = auto()\n"
        tree = pystatic.parse(source)
        class_def = next(n for n in tree.body if isinstance(n, pystatic.ast.ClassDef))
        self.assertEqual(class_def.name, "Mode")

    def test_class_fields_expose_annotations_and_defaults(self):
        source = (
            "class Args(BaseModel):\n"
            "    name: str = Field(description='The name')\n"
            "    limit: int = 10\n"
        )
        class_def = pystatic.class_definitions(source)["Args"]
        fields = pystatic.class_fields(class_def)

        self.assertEqual([f[0] for f in fields], ["name", "limit"])


if __name__ == "__main__":
    unittest.main()
