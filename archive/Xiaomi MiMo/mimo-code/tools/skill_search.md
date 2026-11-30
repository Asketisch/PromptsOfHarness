---
tool: skill_search
harness: mimo-code
source_path: packages/cli/src/tool/skill-search.ts
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `skill_search`

## 1. Description（模型可见描述）

Search the available skills using exact ID/name/alias matching and BM25 relevance.
Include: action, input, desired output, and audience. Omit dimensions the user did not provide.
An exact high-confidence match is loaded automatically; uncertain matches are returned for you to assess.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  query: z
    .string()
    .describe(
      "Rewritten skill query containing the action, input, desired output, and audience when those details are available.",
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
