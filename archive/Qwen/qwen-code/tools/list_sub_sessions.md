---
tool: list_sub_sessions
harness: qwen-code
source_path: packages/core/src/tools/sub-session-query.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `list_sub_sessions`

## 1. Description（模型可见描述）

### list_sub_sessions

List metadata for sub-session tasks started by this session. Use wait_sub_sessions with their taskIds to read results.

### list_sub_sessions

Wait for all (default) or any sub-session tasks by taskId from create_sub_session or list_sub_sessions. Set timeoutMs to 0 for a snapshot (default 30000). Timing out or stopping the wait does not cancel tasks.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `taskIds` | `array` | No | `-` |  |
| `mode` | `string` | No | `-` |  |
| `timeoutMs` | `integer` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{ type: 'object', properties: {}, additionalProperties: false }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Read`
