---
tool: SuggestSkills
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.1.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.1.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - cloud-fable-5.1
  - cloud-fable-5.2
  - desktop-fable-5.1
  - desktop-fable-5.2
---

# `SuggestSkills`

## 1. Description（模型可见描述）

Render a card of standalone skills the user can add — org, shared, or Anthropic skills not yet enabled.

Call this when the task is one a skill could make repeatable — drafting in a house style, reviews against a playbook, a recurring workflow — and nothing enabled covers it; the user does not need to ask about skills. Also when they ask for recommendations, or when ListSkills returned zero matches. Use ListSkills for skills they already have.

Do NOT call this for one-off questions you can answer directly, when you are unsure a skill would help, or if you already rendered a suggestion this conversation and the user didn't engage.

Pass keywords drawn from the task itself, and set trigger ('proactive' when you initiated this from task context, 'user_asked' when they asked). If the result is empty and the trigger was proactive, continue the task without mentioning that you searched; if the user asked, tell them you found nothing new to add.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `contextLabel` | `string` | No | `-` |  |
| `keywords` | `array` | Yes | `-` | Topic keywords from the user's request. |
| `trigger` | `string (`user_asked`, `proactive`)` | No | `-` | How this suggestion started: 'user_asked' or 'proactive'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "contextLabel": {
      "maxLength": 128,
      "type": "string"
    },
    "keywords": {
      "description": "Topic keywords from the user's request.",
      "items": {
        "maxLength": 64,
        "minLength": 1,
        "type": "string"
      },
      "maxItems": 8,
      "minItems": 1,
      "type": "array"
    },
    "trigger": {
      "description": "How this suggestion started: 'user_asked' or 'proactive'.",
      "enum": [
        "user_asked",
        "proactive"
      ],
      "type": "string"
    }
  },
  "required": [
    "keywords"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
