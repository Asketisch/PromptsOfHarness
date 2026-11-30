---
tool: skill
harness: kimi-code
source_path: packages/agent-core-v2/src/features/skill/tools/skill.md
evidence_paths:
  - packages/agent-core-v2/src/features/skill/tools/skill.md
  - packages/agent-core-v2/src/features/skill/tools/skill.ts
  - packages/agent-core-v2/src/features/skill/tools/skillTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `skill`

## 1. Description（模型可见描述）

Invoke a registered skill from the current skill listing. BLOCKING REQUIREMENT: when a skill from the listing matches the user's request, you MUST call this tool (not free-form text). Do not read a skill's file to invoke it; read the file directly only to inspect or edit the skill. Once a skill is loaded, resolve relative paths in its instructions against the `dir` attribute of its `<skill-loaded>` block.

Do not re-invoke a skill to repeat work already done: if a `<skill-loaded>` block for it with the same `args` is already present in the conversation, follow those instructions directly instead of calling the tool again. Do call the tool again when you need the skill with different arguments — the loaded block was expanded with the earlier `args` and will not reflect new inputs.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
