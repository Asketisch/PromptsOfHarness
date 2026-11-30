---
tool: ReportFindings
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
  - Anthropic/claude-code/claude-code-headless-fable-5.1.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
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
  - headless-fable-5.1
  - headless-fable-5.2
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `ReportFindings`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Report code-review findings as a typed list so the host UI can render them. Use this only when the active code-review instructions tell you to report findings with this tool; otherwise follow whatever output format those instructions specify. When reporting a review's results, call it once with the verified findings ranked most-severe first (empty array if nothing survived verification) and do not also print the findings as text. When re-reporting after applying fixes (only if the apply instructions ask for it), set `outcome` on each finding to what actually happened.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `ReportFindingsInput` / `ReportFindingsOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `findings` | `string (`fixed`, `skipped`, `no_change_needed`)` | No | `-` | Verified findings, most-severe first; empty if none survived |
| `level` | `string (`low`, `medium`, `high`, `xhigh`, `max`)` | No | `-` | Effort level the review ran at |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "findings": {
      "description": "Verified findings, most-severe first; empty if none survived",
      "items": {
        "additionalProperties": false,
        "properties": {
          "category": {
            "description": "Short kebab-case slug of the finding type, e.g. "correctness", "simplification", "efficiency", "test-coverage"",
            "maxLength": 40,
            "type": "string"
          },
          "failure_scenario": {
            "description": "Concrete inputs/state → wrong output/crash",
            "type": "string"
          },
          "file": {
            "description": "Repo-relative path of the file the finding is in",
            "type": "string"
          },
          "line": {
            "description": "1-indexed line the finding anchors to",
            "maximum": 9007199254740991,
            "minimum": -9007199254740991,
            "type": "integer"
          },
          "outcome": {
            "description": "Set ONLY when re-reporting after applying fixes: what happened to this finding",
            "enum": [
              "fixed",
              "skipped",
              "no_change_needed"
            ],
            "type": "string"
          },
          "short_summary": {
            "description": "Compressed label for compact UI (≤60 chars): the claim alone, no rationale or consequence clause",
            "maxLength": 60,
            "type": "string"
          },
          "summary": {
            "description": "One-sentence statement of the defect",
            "type": "string"
          },
          "verdict": {
            "description": "Set when a verify pass ran; absent on inline-only reviews",
            "enum": [
              "CONFIRMED",
              "PLAUSIBLE"
            ],
            "type": "string"
          }
        },
        "required": [
          "file",
          "summary",
          "failure_scenario"
        ],
        "type": "object"
      },
      "maxItems": 32,
      "type": "array"
    },
    "level": {
      "description": "Effort level the review ran at",
      "enum": [
        "low",
        "medium",
        "high",
        "xhigh",
        "max"
      ],
      "type": "string"
    }
  },
  "required": [
    "findings"
  ],
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `ReportFindingsOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `count` (`number`), `level` (`"low" | "medium" | "high" | "xhigh" | "max"`), `findings` (`{ /** * Repo-relative path of the file the finding is in */ file: string; /** * 1-index...`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ReportFindingsOutput {
  /**
   * Number of findings reported
   */
  count: number;
  /**
   * Effort level the review ran at
   */
  level?: "low" | "medium" | "high" | "xhigh" | "max";
  /**
   * Echoed for the result body
   */
  findings: {
    /**
     * Repo-relative path of the file the finding is in
     */
    file: string;
    /**
     * 1-indexed line the finding anchors to
     */
    line?: number;
    /**
     * Statement of the defect
     */
    summary: string;
    /**
     * Compressed label for compact UI (≤60 chars): the claim alone, no rationale or consequence clause
     */
    short_summary?: string;
    /**
     * Concrete inputs/state → wrong output/crash
     */
    failure_scenario: string;
    /**
     * Short kebab-case slug of the finding type, e.g. "correctness", "simplification", "efficiency", "test-coverage"
     */
    category?: string;
    /**
     * Set when the review instructions ask for it. important: a bug the change adds or makes worse; pre_existing: a bug that was there before the change; nit: a minor issue
     */
    severity?: "important" | "pre_existing" | "nit";
    /**
     * Set when a verify pass ran; absent on inline-only reviews
     */
    verdict?: "CONFIRMED" | "PLAUSIBLE";
    /**
     * Set ONLY when re-reporting after applying fixes: what happened to this finding
     */
    outcome?: "fixed" | "skipped" | "no_change_needed";
  }[];
}
```

</details>
