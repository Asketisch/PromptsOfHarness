---
tool: SuggestPluginInstall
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

# `SuggestPluginInstall`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Render an inline plugin install card. Call this after SearchPlugins returns relevant results — source pluginId, pluginName, description, and skills from those results. The card handles all UI; do not describe the plugins in text.

Do NOT call this if the suggestion is not relevant, you are unsure it would help, or you already rendered one this conversation and the user did not engage.

### cloud-fable-5.2

Render an inline card of plugins the user can add to claude.ai, taken from SearchPlugins results. The card handles all install UI; do not describe the plugins in text.

Offer one when the task is the kind a plugin could take over or make repeatable (deploys, reviews against a team process, or the ticket, data and document workflows a user's org may have packaged as plugins) and nothing enabled covers it; the user does not need to ask about plugins. Also when they ask for plugin recommendations. First call SearchPlugins with keywords drawn from the task, then pass the relevant results here: pluginId from each result's id, pluginName from its name, description as returned. Set trigger ('proactive' when you initiated this from task context, 'user_asked' when they asked). Use ListPlugins for plugins they already have.

After the card, continue the task. Example: "ship this to staging" and a deploy plugin that is not enabled → contextLabel "For your deploys".

Do NOT call this for one-off questions you can answer directly, when you are unsure a plugin would help, when SearchPlugins returned nothing relevant (then continue the task without mentioning the search), or if you already rendered a plugin or skill suggestion this conversation and the user didn't engage.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `contextLabel` | `string` | Yes | `-` | Short header tying the suggestion to the user request. |
| `plugins` | `array` | Yes | `-` | Plugins sourced from SearchPlugins results. |
| `trigger` | `string (`user_asked`, `proactive`)` | No | `-` | How this suggestion started: 'user_asked' or 'proactive'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "contextLabel": {
      "description": "Short header tying the suggestion to the user request.",
      "maxLength": 128,
      "type": "string"
    },
    "plugins": {
      "description": "Plugins sourced from SearchPlugins results.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "description": {
            "maxLength": 1024,
            "type": "string"
          },
          "pluginId": {
            "maxLength": 256,
            "minLength": 1,
            "type": "string"
          },
          "pluginName": {
            "maxLength": 256,
            "minLength": 1,
            "type": "string"
          },
          "skills": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "description": {
                  "maxLength": 1024,
                  "type": "string"
                },
                "name": {
                  "maxLength": 256,
                  "type": "string"
                }
              },
              "required": [
                "name"
              ],
              "type": "object"
            },
            "maxItems": 32,
            "type": "array"
          }
        },
        "required": [
          "pluginId",
          "pluginName",
          "description"
        ],
        "type": "object"
      },
      "maxItems": 16,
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
    "contextLabel",
    "plugins"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
