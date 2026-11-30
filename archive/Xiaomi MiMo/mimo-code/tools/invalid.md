---
tool: invalid
harness: mimo-code
source_path: packages/cli/src/tool/invalid.ts
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `invalid`

## 1. Description（模型可见描述）

Do not use

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `tool` | `string` | Yes | `-` |  |
| `error` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
      tool: z.string(),
      error: z.string(),
    })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
