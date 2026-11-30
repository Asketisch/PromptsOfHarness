---
tool: session_event_search
harness: deepseek-harness
source_path: packages/experimental/tool-session-query/src/index.ts
evidence_paths:
  - packages/experimental/tool-session-query/src/index.ts
  - snapshots/session/session-query-spill/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `session_event_search`

## 1. Description（模型可见描述）

Search prior events in one authorized session; the current session excludes the step performing this call.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `session_id` | `string` | No | `-` | Target session id. Omit for the current session. |
| `query` | `string` | Yes | `-` | Literal full-text query over the target session. |
| `seq_from` | `integer` | No | `-` | Inclusive event sequence lower bound. |
| `seq_to` | `integer` | No | `-` | Inclusive event sequence upper bound. |
| `time_from` | `string` | No | `-` | Inclusive timezone-qualified ISO 8601 event-time lower bound. |
| `time_to` | `string` | No | `-` | Inclusive timezone-qualified ISO 8601 event-time upper bound. |
| `event_types` | `array` | No | `-` | Event types to include. |
| `surfaces` | `array` | No | `-` | Event surfaces to include. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "session_id": {
      "type": "string",
      "description": "Target session id. Omit for the current session."
    },
    "query": {
      "type": "string",
      "description": "Literal full-text query over the target session."
    },
    "seq_from": {
      "type": "integer",
      "description": "Inclusive event sequence lower bound."
    },
    "seq_to": {
      "type": "integer",
      "description": "Inclusive event sequence upper bound."
    },
    "time_from": {
      "type": "string",
      "description": "Inclusive timezone-qualified ISO 8601 event-time lower bound."
    },
    "time_to": {
      "type": "string",
      "description": "Inclusive timezone-qualified ISO 8601 event-time upper bound."
    },
    "event_types": {
      "type": "array",
      "description": "Event types to include.",
      "items": {
        "type": "string"
      }
    },
    "surfaces": {
      "type": "array",
      "description": "Event surfaces to include.",
      "items": {
        "type": "string",
        "enum": [
          "current",
          "shadowed",
          "log-only"
        ]
      }
    }
  },
  "required": [
    "query"
  ]
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Renders text observation to model.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/session-query-spill/tool-schemas.expected.json`.
