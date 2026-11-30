---
tool: activate_skill
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/activate-skill.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `activate_skill`

## 1. Description（模型可见描述）

### Model: `gemini-2.5-pro` (activate_skill)

Activates a specialized agent skill by name (Available: 'skill1', 'skill2'). Returns the skill's instructions wrapped in `<activated_skill>` tags. These provide specialized guidance for the current task. Use this when you identify a task that matches a skill's description. ONLY use names exactly as they appear in the `<available_skills>` section.

### Model: `gemini-2.5-pro` (activate_skill_empty)

Activates a specialized agent skill by name. Returns the skill's instructions wrapped in `<activated_skill>` tags. These provide specialized guidance for the current task. Use this when you identify a task that matches a skill's description. ONLY use names exactly as they appear in the `<available_skills>` section.

### Model: `gemini-2.5-pro` (activate_skill_single)

Activates a specialized agent skill by name (Available: 'skill1'). Returns the skill's instructions wrapped in `<activated_skill>` tags. These provide specialized guidance for the current task. Use this when you identify a task that matches a skill's description. ONLY use names exactly as they appear in the `<available_skills>` section.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string (`skill1`, `skill2`)` | Yes | `-` | The name of the skill to activate. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "additionalProperties": false,
  "properties": {
    "name": {
      "description": "The name of the skill to activate.",
      "enum": [
        "skill1",
        "skill2"
      ],
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/activate-skill.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `activate_skill` captured under model `gemini-2.5-pro`.

- Snapshot variant `activate_skill_empty` captured under model `gemini-2.5-pro`.

- Snapshot variant `activate_skill_single` captured under model `gemini-2.5-pro`.

- Snapshot variant `activate_skill` captured under model `gemini-3-pro-preview`.

- Snapshot variant `activate_skill_empty` captured under model `gemini-3-pro-preview`.

- Snapshot variant `activate_skill_single` captured under model `gemini-3-pro-preview`.
