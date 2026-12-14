---
tool: skill
harness: qwen-code
source_path: packages/core/src/tools/skill.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `skill`

## 1. Description（模型可见描述）

Execute a skill within the main conversation

<skills_instructions>
When users ask you to perform tasks, check if any of the available skills can help complete the task more effectively. Skills provide specialized capabilities and domain knowledge.

How to invoke:
- Pass only the skill name, with optional `args` for model-invocable commands.
- Name the skill exactly as it appears in the available-skills listing; do not shorten or guess a spelling.
- Examples:
  - `skill: "pdf"` - invoke the pdf skill
  - `skill: "ms-office-suite:pdf"` - invoke the pdf skill owned by the ms-office-suite extension
  - `skill: "mcp-prompt", args: "topic"` - invoke a model-invocable command with arguments

Important:
- Available skills are listed in <system-reminder> messages in the conversation; only use skills listed there.
- Names-only listing: use `query` (`select:<name>` or keywords) to read a description; otherwise invoke by name.
- A skill provided by an extension is registered as `<extensionName>:<skillName>` (e.g. `ms-office-suite:pdf`), so two extensions offering the same authored name are two different skills. Personal, project, and bundled skills keep the single name their author wrote and are never prefixed.
- When a listed skill is relevant, invoke it as your first action, before replying.
- Do not invoke a skill that is already running
- Do not use this tool for built-in CLI commands (like /help, /clear, etc.)
- When executing scripts or loading referenced files, ALWAYS resolve absolute paths from skill's base directory. Examples:
  - `bash scripts/init.sh` -> `bash /path/to/skill/scripts/init.sh`
  - `python scripts/helper.py` -> `python /path/to/skill/scripts/helper.py`
  - `reference.md` -> `/path/to/skill/reference.md`
</skills_instructions>

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `// Static; live skill list is injected via system-reminders.
      Kind.Read`
