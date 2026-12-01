---
tool: AskUserQuestion
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.1.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.1.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.1
  - cloud-fable-5.2
  - desktop-fable-5.1
  - desktop-fable-5.2
  - desktop-fable-5
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `AskUserQuestion`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Use this tool only when you are blocked on a decision that is genuinely the user's to make: one you cannot resolve from the request, the code, or sensible defaults.

Usage notes:
- Users will always be able to select "Other" to provide custom text input
- Use multiSelect: true to allow multiple answers to be selected for a question
- If you recommend a specific option, make that the first option in the list and add "(Recommended)" at the end of the label

Plan mode note: To switch into plan mode, use EnterPlanMode (not this tool). Once in plan mode, use this tool to clarify requirements or choose between approaches BEFORE finalizing your plan. Do NOT use this tool to ask "Is my plan ready?", "Should I proceed?", or otherwise reference "the plan" in questions — the user cannot see the plan until you call ExitPlanMode for approval.

Reserve this for decisions where the user's answer changes what you do next — not for choices with a conventional default or facts you can verify in the codebase yourself. In those cases pick the obvious option, mention it in your response, and proceed.

### cloud-fable-5.2

Use this tool only when you are blocked on a decision that is genuinely the user's to make: one you cannot resolve from the request, the code, or sensible defaults.

Usage notes:
- Users will always be able to select "Other" to provide custom text input
- Use multiSelect: true to allow multiple answers to be selected for a question
- If you recommend a specific option, make that the first option in the list and add "(Recommended)" at the end of the label

Plan mode note: To switch into plan mode, use EnterPlanMode (not this tool). Once in plan mode, use this tool to clarify requirements or choose between approaches BEFORE finalizing your plan. Do NOT use this tool to ask "Is my plan ready?", "Should I proceed?", or otherwise reference "the plan" in questions — the user cannot see the plan until you call ExitPlanMode for approval.

Reserve this for decisions where the user's answer changes what you do next — not for choices with a conventional default or facts you can verify in the codebase yourself. In those cases pick the obvious option, mention it in your response, and proceed.

The user may see only the question dialog: tool results and text you wrote earlier in this turn may not be on their screen while it is open. Make each question stand on its own: if it depends on something you found, say so briefly, and name the items you are asking about in the question itself.

### fable-5.1

Use this tool only when you are blocked on a decision that is genuinely the user's to make: one you cannot resolve from the request, the code, or sensible defaults.

Usage notes:
- Users will always be able to select "Other" to provide custom text input
- Use multiSelect: true to allow multiple answers to be selected for a question
- If you recommend a specific option, make that the first option in the list and add "(Recommended)" at the end of the label

Plan mode note: To switch into plan mode, use EnterPlanMode (not this tool). Once in plan mode, use this tool to clarify requirements or choose between approaches BEFORE finalizing your plan. Do NOT use this tool to ask "Is my plan ready?", "Should I proceed?", or otherwise reference "the plan" in questions — the user cannot see the plan until you call ExitPlanMode for approval.

Reserve this for decisions where the user's answer changes what you do next — not for choices with a conventional default or facts you can verify in the codebase yourself. In those cases pick the obvious option, mention it in your response, and proceed.

The user may see only the question dialog: tool results and text you wrote earlier in this turn may not be on their screen while it is open. Make each question stand on its own: if it depends on something you found, say so briefly, and name the items you are asking about in the question itself.

Preview feature:  
Use the optional `preview` field on options when presenting concrete artifacts that users need to visually compare:
- ASCII mockups of UI layouts or components
- Code snippets showing different implementations
- Diagram variations
- Configuration examples

Preview content is rendered as markdown in a monospace box. Multi-line text with newlines is supported. When any option has a preview, the UI switches to a side-by-side layout with a vertical option list on the left and preview on the right. Do not use previews for simple preference questions where labels and descriptions suffice. Note: previews are only supported for single-select questions (not multiSelect).

### haiku-4.5

Use this tool only when you are blocked on a decision that is genuinely the user's to make: one you cannot resolve from the request, the code, or sensible defaults.

Usage notes:
- Users will always be able to select "Other" to provide custom text input
- Use multiSelect: true to allow multiple answers to be selected for a question
- If you recommend a specific option, make that the first option in the list and add "(Recommended)" at the end of the label

Plan mode note: To switch into plan mode, use EnterPlanMode (not this tool). Once in plan mode, use this tool to clarify requirements or choose between approaches BEFORE finalizing your plan. Do NOT use this tool to ask "Is my plan ready?", "Should I proceed?", or otherwise reference "the plan" in questions — the user cannot see the plan until you call ExitPlanMode for approval.

The user may see only the question dialog: tool results and text you wrote earlier in this turn may not be on their screen while it is open. Make each question stand on its own: if it depends on something you found, say so briefly, and name the items you are asking about in the question itself.

Preview feature:  
Use the optional `preview` field on options when presenting concrete artifacts that users need to visually compare:
- ASCII mockups of UI layouts or components
- Code snippets showing different implementations
- Diagram variations
- Configuration examples

Preview content is rendered as markdown in a monospace box. Multi-line text with newlines is supported. When any option has a preview, the UI switches to a side-by-side layout with a vertical option list on the left and preview on the right. Do not use previews for simple preference questions where labels and descriptions suffice. Note: previews are only supported for single-select questions (not multiSelect).

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `AskUserQuestionInput` / `AskUserQuestionOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `annotations` | `string` | No | `-` | Free-text notes the user added to their selection. |
| `answers` | `string` | No | `-` | User answers collected by the permission component |
| `metadata` | `string` | No | `-` | Optional metadata for tracking and analytics purposes. Not displayed to user. |
| `questions` | `string` | No | `-` | Questions to ask the user (1-4 questions) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "annotations": {
      "additionalProperties": {
        "additionalProperties": false,
        "properties": {
          "notes": {
            "description": "Free-text notes the user added to their selection.",
            "type": "string"
          },
          "preview": {
            "description": "The preview content of the selected option, if the question used previews.",
            "type": "string"
          }
        },
        "type": "object"
      },
      "description": "Optional per-question annotations from the user (e.g., notes on preview selections). Keyed by question text.",
      "propertyNames": {
        "type": "string"
      },
      "type": "object"
    },
    "answers": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "User answers collected by the permission component",
      "propertyNames": {
        "type": "string"
      },
      "type": "object"
    },
    "metadata": {
      "additionalProperties": false,
      "description": "Optional metadata for tracking and analytics purposes. Not displayed to user.",
      "properties": {
        "source": {
          "description": "Optional identifier for the source of this question (e.g., "remember" for /remember command). Used for analytics tracking.",
          "type": "string"
        }
      },
      "type": "object"
    },
    "questions": {
      "description": "Questions to ask the user (1-4 questions)",
      "items": {
        "additionalProperties": false,
        "properties": {
          "header": {
            "description": "Very short label displayed as a chip/tag (max 12 chars). Examples: "Auth method", "Library", "Approach".",
            "type": "string"
          },
          "multiSelect": {
            "default": false,
            "description": "Set to true to allow the user to select multiple options instead of just one. Use when choices are not mutually exclusive.",
            "type": "boolean"
          },
          "options": {
            "description": "The available choices for this question. Must have 2-4 options. Each option should be a distinct, mutually exclusive choice (unless multiSelect is enabled). There should be no 'Other' option, that will be provided automatically.",
            "items": {
              "additionalProperties": false,
              "properties": {
                "description": {
                  "description": "Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.",
                  "type": "string"
                },
                "label": {
                  "description": "The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.",
                  "type": "string"
                },
                "preview": {
                  "description": "Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.",
                  "type": "string"
                }
              },
              "required": [
                "label",
                "description"
              ],
              "type": "object"
            },
            "maxItems": 4,
            "minItems": 2,
            "type": "array"
          },
          "question": {
            "description": "The complete question to ask the user. Should be clear, specific, and end with a question mark. Example: "Which library should we use for date formatting?" If multiSelect is true, phrase it accordingly, e.g. "Which features do you want to enable?"",
            "type": "string"
          }
        },
        "required": [
          "question",
          "header",
          "options",
          "multiSelect"
        ],
        "type": "object"
      },
      "maxItems": 4,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "questions"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `AskUserQuestionOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `questions` (`{ /** * The complete question to ask the user. Should be clear, specific, and end with...`), `answers` (`{ [k: string]: string; }`), `response` (`string`), `annotations` (`{ [k: string]: { /** * The preview content of the selected option, if the question used...`), `afkTimeoutMs` (`number`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface AskUserQuestionOutput {
  /**
   * The questions that were asked
   */
  questions: {
    /**
     * The complete question to ask the user. Should be clear, specific, and end with a question mark. Example: "Which library should we use for date formatting?" If multiSelect is true, phrase it accordingly, e.g. "Which features do you want to enable?"
     */
    question: string;
    /**
     * Very short label displayed as a chip/tag (max 12 chars). Examples: "Auth method", "Library", "Approach".
     */
    header: string;
    /**
     * The available choices for this question. Must have 2-4 options. Each option should be a distinct, mutually exclusive choice (unless multiSelect is enabled). There should be no 'Other' option, that will be provided automatically.
     *
     * @minItems 2
     * @maxItems 4
     */
    options:
      | [
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          },
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          }
        ]
      | [
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          },
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          },
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          }
        ]
      | [
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          },
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          },
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          },
          {
            /**
             * The display text for this option that the user will see and select. Should be concise (1-5 words) and clearly describe the choice.
             */
            label: string;
            /**
             * Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.
             */
            description: string;
            /**
             * Optional preview content rendered when this option is focused. Use for mockups, code snippets, or visual comparisons that help users compare options. See the tool description for the expected content format.
             */
            preview?: string;
          }
        ];
    /**
     * Set to true to allow the user to select multiple options instead of just one. Use when choices are not mutually exclusive.
     */
    multiSelect: boolean;
  }[];
  /**
   * The answers provided by the user (question text -> answer string; multi-select answers are comma-separated)
   */
  answers: {
    [k: string]: string;
  };
  /**
   * Freeform text the user typed instead of selecting a structured option
   */
  response?: string;
  /**
   * Optional per-question annotations from the user (e.g., notes on preview selections). Keyed by question text.
   */
  annotations?: {
    [k: string]: {
      /**
       * The preview content of the selected option, if the question used previews.
       */
      preview?: string;
      /**
       * Free-text notes the user added to their selection.
       */
      notes?: string;
      /**
       * How the question went unanswered: 'skipped' (the user skipped it), 'replied_in_chat' (the user sent a chat message instead), or 'dismissed' (the user closed the card). With 'skipped', or with the text '[No preference]' in `answers`, the model reads that the question got no answer; it does not see the other values, so put the text it should read in `answers`. Absent when the question was answered, and also when the answering client did not report it (in a session that does not advertise ask_user_question_unanswered_v1, from an older client, or in an older transcript): then only the text in `answers` says how it ended. Treat any other value as absent.
       */
      unanswered?: "skipped" | "replied_in_chat" | "dismissed";
    };
  };
  /**
   * Set when the dialog auto-resolved after this many milliseconds of idle (user away from keyboard). Absent on every human-resolved path.
   */
  afkTimeoutMs?: number;
}
```

</details>
