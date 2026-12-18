---
tool: WrapUp
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.2.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - cloud-fable-5.2
---

# `WrapUp`

## 1. Description（模型可见描述）

Call this before you write your closing message: it fills the next-step box that the app draws under that message, with a two-or-three-sentence recap and, when this turn leaves the user a decision to make or a step to take, one question and buttons that answer it. Without the call the app has nothing to draw.

Call it once in EVERY turn in which you changed files, ran commands or completed multi-step work, and in every turn that you are about to end with a question, a choice or a go-ahead that you need from the user, even one in which you stopped to ask before doing any work: when this turn's work is done, and before you tell the user the outcome. Otherwise skip it: short answers, pure conversation, a brief read-and-explain turn. A turn that ends in another tool's question to the user, such as a plan's approval, needs no call.

The box opens only for a question that comes with answers, so send actions with ask. A turn with nothing pending sends the recap alone, and the app then draws no box. Write recap, ask and labels in the language the user writes in.

Your closing message is ordinary text right after this call, the last thing you say this turn: your answer to the user in full, which the recap never replaces. Write none of it before this call, where it can reach the user cut to a short summary.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `recap` | `string` | No | `-` | Two or three short sentences to the user, under 300 characters if you can: what is now true or changed, then where it stands, including what is not done or not verified. |
| `ask` | `string` | No | `-` | The one decision that is the user's call, under 100 characters if you can: a choice, a go-ahead, an approval. No reason, no recommendation, no list of the options the buttons give. |
| `blocked` | `boolean` | No | `-` | true when your work stops here until the user answers; omit when the answer can wait. |
| `actions` | `array (`verify`, `fix_ci`, `address_comments`, `resolve_conflicts`)` | No | `-` | One or two buttons that answer ask, your recommendation first; a second only when it is a realistic alternative. Needs ask. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "recap": {
      "description": "Two or three short sentences to the user, under 300 characters if you can: what is now true or changed, then where it stands, including what is not done or not verified.",
      "type": "string"
    },
    "ask": {
      "description": "The one decision that is the user's call, under 100 characters if you can: a choice, a go-ahead, an approval. No reason, no recommendation, no list of the options the buttons give.",
      "type": "string"
    },
    "blocked": {
      "description": "true when your work stops here until the user answers; omit when the answer can wait.",
      "type": "boolean"
    },
    "actions": {
      "description": "One or two buttons that answer ask, your recommendation first; a second only when it is a realistic alternative. Needs ask.",
      "maxItems": 2,
      "type": "array",
      "items": {
        "anyOf": [
          {
            "type": "object",
            "properties": {
              "label": {
                "description": "A reply: the button's text, which a click sends you as the user's message. It must make sense without the question, so name what it acts on ("Deploy preview", not "Yes, deploy"). A no can stay short ("Not now"). 1-3 plain words, at most 24 characters. The first button is your pick, so no need to say so. Each word starts with a letter or digit. No quotes, code marks, arrows, emoji, @ or =. Write & only between blanks.",
                "type": "string"
              }
            },
            "required": [
              "label"
            ],
            "additionalProperties": false
          },
          {
            "type": "object",
            "properties": {
              "action": {
                "description": "One of the app's own buttons, which asks you to check this turn's changes (verify) or, on an open pull request, to fix its failing checks, address its requested changes or resolve its merge conflicts. The app shows it only while that applies, so prefer a reply.",
                "type": "string",
                "enum": [
                  "verify",
                  "fix_ci",
                  "address_comments",
                  "resolve_conflicts"
                ]
              }
            },
            "required": [
              "action"
            ],
            "additionalProperties": false
          }
        ]
      }
    }
  },
  "required": [
    "recap"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
