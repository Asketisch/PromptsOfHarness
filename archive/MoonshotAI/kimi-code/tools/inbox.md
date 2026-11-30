---
tool: inbox
harness: kimi-code
source_path: packages/agent-core-v2/src/features/tower/tools/inbox/inbox.md
evidence_paths:
  - packages/agent-core-v2/src/features/tower/tools/inbox/inbox.md
  - packages/agent-core-v2/src/features/tower/tools/inbox/inbox.ts
  - packages/agent-core-v2/src/features/tower/tools/inbox/inboxTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `inbox`

## 1. Description（模型可见描述）

Read your tower inbox: messages addressed to you plus broadcasts, newest first. The tower sees all messages. By default only the next unread page is returned, and only messages actually returned are acknowledged; the output reports how many unread messages remain, so keep reading until it reaches zero. Set include_read=true to look back through full history, including acknowledged messages; history pages also acknowledge only the messages they return. Full bodies are included. The store refuses a roster agent's own TowerComplete while unread messages wait, so always finish every unread page before completing.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `limit` | `string` | No | `-` | Max messages to return (default 20), newest first |
| `include_read` | `string` | No | `-` | Include previously acknowledged messages for history lookup; only returned messages are acknowledged |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    limit: z
      .number()
      .int()
      .positive()
      .optional()
      .describe('Max messages to return (default 20), newest first'),
    include_read: z
      .boolean()
      .optional()
      .describe('Include previously acknowledged messages for history lookup; only returned messages are acknowledged'),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
