---
tool: ask_user
harness: gemini-cli
source_path: packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
evidence_paths:
  - packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap
  - packages/core/src/tools/ask-user.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
models:
  - gemini-2.5-pro
  - gemini-3-pro-preview
---

# `ask_user`

## 1. Description（模型可见描述）

### Model: `gemini-2.5-pro` (ask_user)

Ask the user one or more questions to gather preferences, clarify requirements, or make decisions.

### Model: `gemini-3-pro-preview` (ask_user)

Ask the user one or more questions to gather preferences, clarify requirements, or make decisions. When using this tool, prefer providing multiple-choice options with detailed descriptions and enable multi-select where appropriate to provide maximum flexibility.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "description": "Ask the user one or more questions to gather preferences, clarify requirements, or make decisions.",
  "name": "ask_user",
  "parametersJsonSchema": {
    "properties": {
      "questions": {
        "items": {
          "properties": {
            "header": {
              "description": "Very short label displayed as a chip/tag. Use abbreviations: "Auth" not "Authentication", "Config" not "Configuration". Examples: "Auth method", "Library", "Approach", "Database".",
              "type": "string",
            },
            "multiSelect": {
              "description": "Only applies when type='choice'. Set to true to allow selecting multiple options.",
              "type": "boolean",
            },
            "options": {
              "description": "The selectable choices for 'choice' type questions. Provide 2-4 options. An 'Other' option is automatically added for 'choice' and 'yesno' types. Not needed for 'text' or 'yesno'.",
              "items": {
                "properties": {
                  "description": {
                    "description": "Brief explanation of this option. Example: "Industry standard, supports SSO"",
                    "type": "string",
                  },
                  "label": {
                    "description": "The display text for this option (1-5 words). Example: "OAuth 2.0"",
                    "type": "string",
                  },
                },
                "required": [
                  "label",
                  "description",
                ],
                "type": "object",
              },
              "type": "array",
            },
            "placeholder": {
              "description": "Hint text shown in the input field. For type='text', shown in the main input. For type='choice' and 'yesno', shown in the 'Other' custom input.",
              "type": "string",
            },
            "question": {
              "description": "The complete question to ask the user. Should be clear, specific, and end with a question mark.",
              "type": "string",
            },
            "type": {
              "default": "choice",
              "description": "Question type: 'choice' (default) for multiple-choice with options, 'text' for free-form input, 'yesno' for Yes/No confirmation with optional 'Other' feedback.",
              "enum": [
                "choice",
                "text",
                "yesno",
              ],
              "type": "string",
            },
          },
          "required": [
            "question",
            "header",
            "type",
          ],
          "type": "object",
        },
        "maxItems": 4,
        "minItems": 1,
        "type": "array",
      },
    },
    "required": [
      "questions",
    ],
    "type": "object",
  },
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Gemini CLI `ToolResult` separates **`llmContent`** (sent to model) and **`returnDisplay`** (rendered in terminal UI).
- `llmContent` & `returnDisplay` constructed in `packages/core/src/tools/ask-user.ts`.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Snapshot variant `ask_user` captured under model `gemini-2.5-pro`.

- Snapshot variant `ask_user` captured under model `gemini-3-pro-preview`.
