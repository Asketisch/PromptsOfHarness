---
tool: skill
harness: mimo-code
source_path: packages/cli/src/tool/skill.ts
evidence_paths:
  - packages/cli/src/tool/skill.ts
  - packages/cli/src/tool/skill.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `skill`

## 1. Description（模型可见描述）

Load a specialized skill when the task at hand matches one of the skills in this conversation's skill catalog reminders (the most recent catalog state wins).

Use this tool to inject the skill's instructions and resources into current conversation. The output may contain detailed workflow guidance as well as references to scripts, files, etc in the same directory as the skill.

The skill name must match a skill in the current catalog.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | Yes | `-` | The name of the skill from available_skills |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  name: z.string().describe("The name of the skill from available_skills"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
