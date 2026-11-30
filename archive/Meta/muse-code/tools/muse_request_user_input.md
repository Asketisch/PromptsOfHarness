---
tool: muse_request_user_input
harness: muse-code
source_path: Meta/muse-code/muse-spark-1.3-muse-code.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - muse-spark-1.3-muse-code
---

# `muse_request_user_input`

## 1. Description（模型可见描述）

Request user input for one to three short structured questions and wait for the response. Argument rules: for single-select, omit selection or use selection={mode:single}; the single-select shape has no numeric bounds. For multi-select, use selection={mode:multiple,...} and set every option preview to null or omit preview; preview objects are single-select only. Keep headers to 10 or fewer ASCII characters to stay under the 12-character hard limit. Prefer markdown previews unless the user explicitly asks for an HTML or rich HTML preview; then use preview.format=html with the allowed inert tags, and do not put HTML source inside a markdown code fence. The HTML tag allowlist is stated in the preview format description. Use this tool only when the user's answer changes what you do next or confirms an important assumption that cannot be discovered from the workspace. Good uses: choosing a task scope, picking among user-visible wording alternatives, or confirming a non-blocking preference before continuing. Answers from this tool are conversational inputs only: they never grant filesystem, shell, network, sandbox, or approval authority. When a real permission or approval decision is needed, use the dedicated approval or permission path instead. Do not use it for facts you can verify, conventional defaults, or asking whether to proceed.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `auto_resolution_ms` | `integer` | No | `-` | Optional timeout in milliseconds; use only when the question is useful but non-blocking and continuing with best judgment is acceptable if the user does not answer. auto_resolution_ms is a per-question base: an untouched prompt with N questions waits N * auto_resolution_ms in total before auto-resolving. An interactive TUI may permanently disarm auto-resolution after user engagement. |
| `questions` | `string (`markdown`, `html`)` | No | `-` | Ask only the short questions needed to unblock the next action. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "muse.request_user_input",
  "parameters": {
    "additionalProperties": false,
    "properties": {
      "auto_resolution_ms": {
        "description": "Optional timeout in milliseconds; use only when the question is useful but non-blocking and continuing with best judgment is acceptable if the user does not answer. auto_resolution_ms is a per-question base: an untouched prompt with N questions waits N * auto_resolution_ms in total before auto-resolving. An interactive TUI may permanently disarm auto-resolution after user engagement.",
        "maximum": 240000,
        "minimum": 60000,
        "type": "integer"
      },
      "questions": {
        "description": "Ask only the short questions needed to unblock the next action.",
        "items": {
          "additionalProperties": false,
          "description": "Use one valid shape per question. Single-select: selection is omitted or has mode single (no numeric bounds). Multi-select: selection has mode multiple and every option preview is null or omitted.",
          "properties": {
            "header": {
              "description": "Short UI label. Use 10 or fewer ASCII characters (for example Theme, Notify, Renderer) to stay safely under the 12-character hard limit.",
              "maxLength": 12,
              "type": "string"
            },
            "id": {
              "description": "Stable machine id for this question.",
              "maxLength": 64,
              "type": "string"
            },
            "options": {
              "description": "Provide 2-3 meaningful choices. For single-select choices should be mutually exclusive; for multi-select they should be independently selectable. Preview objects are single-select only: when selection.mode is multiple, every option preview must be null or omitted. Put the recommended option first and suffix its label with (Recommended). Do not include an Other or None of the above option; interactive clients add the appropriate escape answer.",
              "items": {
                "additionalProperties": false,
                "properties": {
                  "description": {
                    "description": "One sentence about the tradeoff.",
                    "maxLength": 240,
                    "type": "string"
                  },
                  "label": {
                    "description": "Short option label.",
                    "maxLength": 80,
                    "type": "string"
                  },
                  "preview": {
                    "additionalProperties": false,
                    "description": "Optional single-select-only preview. When the question uses selection.mode multiple, this field MUST be null or omitted for every option.",
                    "properties": {
                      "content": {
                        "description": "Bounded markdown preview shown for this option.",
                        "maxLength": 2000,
                        "type": "string"
                      },
                      "format": {
                        "description": "Preview format. Prefer markdown unless the user explicitly asks for an HTML or rich HTML preview; then set format to html and provide rendered inert fragment markup; do not put HTML source inside a markdown code fence. HTML may use ONLY these tags: p, br, strong, em, b, i, code, pre, ul, ol, li, a. Only a may use attributes (href or title); do not use div, span, headings, style, class, id, or event attributes. Non-rich clients show a safe fallback.",
                        "enum": [
                          "markdown",
                          "html"
                        ],
                        "type": "string"
                      }
                    },
                    "required": [
                      "format",
                      "content"
                    ],
                    "type": [
                      "object",
                      "null"
                    ]
                  }
                },
                "required": [
                  "label"
                ],
                "type": "object"
              },
              "maxItems": 3,
              "minItems": 2,
              "type": "array"
            },
            "question": {
              "description": "One clear plain-language question shown to the user. Hard limit 500 characters.",
              "maxLength": 500,
              "type": "string"
            },
            "selection": {
              "anyOf": [
                {
                  "additionalProperties": false,
                  "description": "Single-select: the user picks exactly one option. Carries no numeric bounds.",
                  "properties": {
                    "mode": {
                      "description": "Single-select (default): the user picks exactly one option.",
                      "enum": [
                        "single"
                      ],
                      "type": "string"
                    }
                  },
                  "required": [
                    "mode"
                  ],
                  "type": "object"
                },
                {
                  "additionalProperties": false,
                  "description": "Multi-select: the user may toggle more than one option. Forbids preview objects on every option.",
                  "properties": {
                    "max_selections": {
                      "description": "Most options the user may pick. Null defaults to the option count.",
                      "maximum": 3,
                      "minimum": 1,
                      "type": [
                        "integer",
                        "null"
                      ]
                    },
                    "min_selections": {
                      "description": "Fewest options the user must pick. Null defaults to 1.",
                      "maximum": 3,
                      "minimum": 1,
                      "type": [
                        "integer",
                        "null"
                      ]
                    },
                    "mode": {
                      "description": "Multi-select: the user may pick more than one option.",
                      "enum": [
                        "multiple"
                      ],
                      "type": "string"
                    }
                  },
                  "required": [
                    "mode",
                    "min_selections",
                    "max_selections"
                  ],
                  "type": "object"
                }
              ],
              "description": "Selection mode for this question. Single-select shape {mode:"single"} (the default; you may also omit selection) has no numeric bounds. Multi-select shape {mode:"multiple"} lets the user pick more than one non-exclusive option; min_selections and max_selections are multi-select only."
            }
          },
          "required": [
            "id",
            "header",
            "question",
            "options"
          ],
          "type": "object"
        },
        "maxItems": 3,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "questions"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
