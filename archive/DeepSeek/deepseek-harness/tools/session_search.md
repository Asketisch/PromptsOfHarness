---
tool: session_search
harness: deepseek-harness
source_path: packages/experimental/tool-session-query/src/index.ts
evidence_paths:
  - packages/experimental/tool-session-query/src/index.ts
  - snapshots/session/session-query-spill/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `session_search`

## 1. Description（模型可见描述）

Search prior sessions in the caller workspace and return the strongest matching event from each session.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `string` | Yes | `-` | Literal full-text query over prior session history. |
| `session_ids` | `array` | No | `-` | Optional session ids to include. |
| `created_at_from` | `string` | No | `-` | Inclusive timezone-qualified ISO 8601 creation-time lower bound. |
| `created_at_to` | `string` | No | `-` | Inclusive timezone-qualified ISO 8601 creation-time upper bound. |
| `parent_session_ids` | `array` | No | `-` | Optional direct parent session ids. |
| `include_root_sessions` | `boolean` | No | `-` | Include sessions with no parent in the parent filter. |
| `availability` | `array` | No | `-` | Require at least one selected source availability. |
| `event_seq_from` | `integer` | No | `-` | Inclusive event sequence lower bound. |
| `event_seq_to` | `integer` | No | `-` | Inclusive event sequence upper bound. |
| `event_time_from` | `string` | No | `-` | Inclusive timezone-qualified ISO 8601 event-time lower bound. |
| `event_time_to` | `string` | No | `-` | Inclusive timezone-qualified ISO 8601 event-time upper bound. |
| `event_types` | `array` | No | `-` | Event types to include. |
| `event_surfaces` | `array` | No | `-` | Event surfaces to include. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "Literal full-text query over prior session history."
    },
    "session_ids": {
      "type": "array",
      "description": "Optional session ids to include.",
      "items": {
        "type": "string"
      }
    },
    "created_at_from": {
      "type": "string",
      "description": "Inclusive timezone-qualified ISO 8601 creation-time lower bound."
    },
    "created_at_to": {
      "type": "string",
      "description": "Inclusive timezone-qualified ISO 8601 creation-time upper bound."
    },
    "parent_session_ids": {
      "type": "array",
      "description": "Optional direct parent session ids.",
      "items": {
        "type": "string"
      }
    },
    "include_root_sessions": {
      "type": "boolean",
      "description": "Include sessions with no parent in the parent filter."
    },
    "availability": {
      "type": "array",
      "description": "Require at least one selected source availability.",
      "items": {
        "type": "string",
        "enum": [
          "live",
          "persisted"
        ]
      }
    },
    "event_seq_from": {
      "type": "integer",
      "description": "Inclusive event sequence lower bound."
    },
    "event_seq_to": {
      "type": "integer",
      "description": "Inclusive event sequence upper bound."
    },
    "event_time_from": {
      "type": "string",
      "description": "Inclusive timezone-qualified ISO 8601 event-time lower bound."
    },
    "event_time_to": {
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
    "event_surfaces": {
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
