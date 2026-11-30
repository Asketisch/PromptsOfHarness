---
tool: ask_question
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `ask_question`

## 1. Description（模型可见描述）

Ask the user one or more multiple-choice questions, e.g. to clarify requirements, and wait for the answers. Don't use it for trivial yes/no questions; ask those in plain text.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `questions` | `array` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "ask_question",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "questions": {
        "items": {
          "properties": {
            "question": {
              "type": "string",
              "minLength": 1,
              "description": "The question, without 'select all that apply' or similar; the UI adds that."
            },
            "options": {
              "items": {
                "type": "string"
              },
              "type": "array",
              "minItems": 2,
              "description": "Answers to choose from, unnumbered and without an 'Other' option; the UI adds both. Put a recommended answer first, prefixed with '(Recommended)'."
            },
            "is_multi_select": {
              "type": "boolean",
              "description": "Whether the user can select several options."
            }
          },
          "additionalProperties": false,
          "type": "object",
          "required": [
            "question",
            "options"
          ]
        },
        "type": "array",
        "minItems": 1
      }
    },
    "additionalProperties": false,
    "type": "object",
    "required": [
      "questions"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
