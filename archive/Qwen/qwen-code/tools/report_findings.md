---
tool: report_findings
harness: qwen-code
source_path: packages/core/src/tools/report-findings.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `report_findings`

## 1. Description（模型可见描述）

Reports code-review findings as typed data so clients (the terminal UI, the Web Shell, ACP hosts) can render a per-finding list. Use it only when an active review flow (such as the bundled review skill) instructs you to report findings with it; otherwise present findings as ordinary text. Call it once per report with the complete list, most severe first — a later call replaces the whole list, it never appends. When the review wrote a findings artifact, copy each field verbatim from it (id, severity, confidence, source, file/line, summary, shortSummary, failureScenario, category, direction, baseline); do not re-derive or re-word values — the artifact is the oracle.

After fixes are applied — at the review's own fix step, or ANY later time in the session a reported finding's disposition changes — call it again with the same findings, each carrying "outcome" ("fixed", "skipped", or "no_change_needed"; "outcomeNote" for the reason). Client per-finding status trusts only a call that carries outcomes, and a call where some findings carry an outcome and others do not is refused: account for every finding.

This tool renders data for the client and nothing else: it persists nothing, decides no verdict, and a failure is a UI-delivery failure — disclose it and move on without changing the review's artifacts or verdict.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `level` | `string` | No | `-` | The review effort the findings came from. |
| `findings` | `array` | Yes | `-` | The complete findings list, most severe first. An empty array is a valid "nothing found" report. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        additionalProperties: false,
        properties: {
          level: {
            type: 'string',
            enum: [...REPORT_FINDINGS_LEVELS],
            description: 'The review effort the findings came from.',
          },
          findings: {
            type: 'array',
            maxItems: REPORT_FINDINGS_MAX,
            items: FINDING_ITEM_SCHEMA,
            description:
              'The complete findings list, most severe first. An empty array is a valid "nothing found" report.',
          },
        },
        required: ['findings'],
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
