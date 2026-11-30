---
tool: muse_list_peer_sessions
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_list_peer_sessions`

## 1. Description（模型可见描述）

List local peer sessions this session can message. Semantic rows include receipt_support for sent (complete transport handoff), delivered (durable receiver custody), and read (the complete message in a dispatched model request). Each value is supported, unsupported, or unknown. These are route capabilities, separate from semantic receipt.* tokens and from evidence about any particular message. Legacy rows may omit this field; omission means unknown and does not remove an otherwise valid send capability. Current send results retain operation/admission meanings and may lack per-message receipt snapshots. Returning or canceling a send wait alone does not prove message cancellation or delivery failure. Unsupported or unknown support does not mean unread or failed. If confirmation matters, use available tools to correlate receiver evidence with the message, such as Codex rollout JSONL or the relevant tmux/PTY output.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.list_peer_sessions",
  "parameters": {
    "additionalProperties": false,
    "properties": {},
    "required": [],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
