---
tool: history
harness: mimo-code
source_path: packages/cli/src/tool/history.ts
evidence_paths:
  - packages/cli/src/tool/history.ts
  - packages/cli/src/tool/history.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `history`

## 1. Description（模型可见描述）

Search RAW conversation trajectory: prior user/assistant messages, tool inputs, tool errors.

Use memory first when you need a quick curated answer. Use history when you need the raw source: verbatim wording, exact tool args/output, or details a memory summary may have glossed over or distorted. Typical cases:
  - memory answered, but you must verify or fill in precise details
  - memory had no entry, but this came up in a prior session
  - debugging "did I already try X" across the project

Three operations:
  - search: FTS BM25 over text, reasoning, tool input/results and file names/MIME types (bounded snippets, message_id and part_id)
  - around: given message_id, show bounded summaries of surrounding messages
  - get: required part_id reads source detail even during index rebuild. offset is a non-negative UTF-16 cursor (default 0), length is 1–8000 (default 4000). Continue using next_offset while has_more; never guess a cursor inside an emoji. A length=1 page may include a complete two-unit surrogate pair to ensure progress. Data URL payloads are replaced by stable attachment locators.

Search and around return summaries only — one get call per part_id for full text. Media is never automatic: get without attachment lists locators; then call get again with exactly one attachment="inline:0" / "file:0" / "tool:0" as listed. Model/provider limits are reported explicitly. Historical file:// URLs need normal read permissions; no external URL is downloaded. Attachment lists are budget-limited; tool:N and inline:N are zero-based. During background index rebuild search may be temporarily incomplete; known part_id get remains available.

Default scope is current project; pass scope="global" to search every project on this machine.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operation` | `enum (search, around, get)` | Yes | `-` |  |
| `query` | `string` | No | `-` |  |
| `scope` | `enum (project, global)` | No | `-` |  |
| `session_id` | `string` | No | `-` |  |
| `tool_name` | `string` | No | `-` |  |
| `time_after` | `number` | No | `-` |  |
| `time_before` | `number` | No | `-` |  |
| `limit` | `integer` | No | `-` |  |
| `message_id` | `string` | No | `-` |  |
| `before` | `integer` | No | `-` |  |
| `after` | `integer` | No | `-` |  |
| `part_id` | `string` | No | `-` |  |
| `offset` | `integer` | No | `-` | UTF-16 cursor; use next_offset from the previous page |
| `length` | `integer` | No | `-` | Default 4000 |
| `attachment` | `string` | No | `-` | Explicit single attachment locator from get |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    operation: z.enum(["search", "around", "get"]),
    query: z.string().optional(),
    scope: z.enum(["project", "global"]).optional(),
    session_id: z.string().optional(),
    tool_name: z.string().optional(),
    time_after: z.number().finite().optional(),
    time_before: z.number().finite().optional(),
    limit: z.number().int().min(1).max(50).optional(),
    message_id: z.string().optional(),
    before: z.number().int().min(0).max(50).optional(),
    after: z.number().int().min(0).max(50).optional(),
    part_id: z.string().optional(),
    offset: z.number().int().min(0).optional().describe("UTF-16 cursor; use next_offset from the previous page"),
    length: z.number().int().min(1).max(8000).optional().describe("Default 4000"),
    attachment: z.string().min(1).optional().describe("Explicit single attachment locator from get"),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
