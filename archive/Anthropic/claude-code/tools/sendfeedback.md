---
tool: SendFeedback
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `SendFeedback`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `SendFeedbackInput` / `SendFeedbackOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `"bug" | "idea" | "missing_capability"` | Yes | `-` | What kind of feedback this is. |
| `title` | `string` | Yes | `-` | Short, specific one-line summary of the issue. |
| `details` | `string` | Yes | `-` | Labeled bullets, in order: **What happened:** (observed vs. expected, exact error text if short); **What the user said:** (quoted, or "User didn't comment; observed by the model."); **Repro:** (minimal steps); **Evidence:** (request IDs, timestamps, paths, versions; omit if none); optionally a final **Cause:** only if verified in-session. One to three lines per bullet. No narrative paragraphs, no speculation, no secrets. |
| `area` | `string` | No | `-` | Optional short tag naming the part of Claude Code this is about (e.g. "hooks config", "/help", "file editing"). Leave blank if unclear. |
| `task_category` | `"code_edit" | "debug" | "explain" | "plan" | "shell" | "search" | "review" | "other"` | No | `-` | What kind of task the session was doing when the issue occurred, or `other` when it is a clear task that fits no listed value. Omit only if genuinely unclear. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface SendFeedbackInput {
  /**
   * What kind of feedback this is.
   */
  type: "bug" | "idea" | "missing_capability";
  /**
   * Short, specific one-line summary of the issue.
   */
  title: string;
  /**
   * Labeled bullets, in order: **What happened:** (observed vs. expected, exact error text if short); **What the user said:** (quoted, or "User didn't comment; observed by the model."); **Repro:** (minimal steps); **Evidence:** (request IDs, timestamps, paths, versions; omit if none); optionally a final **Cause:** only if verified in-session. One to three lines per bullet. No narrative paragraphs, no speculation, no secrets.
   */
  details: string;
  /**
   * Optional short tag naming the part of Claude Code this is about (e.g. "hooks config", "/help", "file editing"). Leave blank if unclear.
   */
  area?: string;
  /**
   * When the report is about MODEL BEHAVIOR (not a product bug), the closest failure mode, or `other` when it is a model-behavior issue that fits no listed value. Omit only when the report is a product/tool bug with no model-behavior component.
   */
  failure_mode?:
    | "instruction_following"
    | "destructive_actions"
    | "code_quality"
    | "repetition_and_looping"
    | "model_regression"
    | "overconfidence_and_hallucination"
    | "context_and_memory"
    | "overeager"
    | "over_correction"
    | "stopping_short"
    | "dispute_or_decline"
    | "subagent_overspawn"
    | "tone_or_preachiness"
    | "excessive_questions"
    | "unwanted_scope"
    | "other";
  /**
   * What kind of task the session was doing when the issue occurred, or `other` when it is a clear task that fits no listed value. Omit only if genuinely unclear.
   */
  task_category?: "code_edit" | "debug" | "explain" | "plan" | "shell" | "search" | "review" | "other";
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `SendFeedbackOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `success` (`boolean`), `message` (`string`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface SendFeedbackOutput {
  success: boolean;
  message: string;
}
```

</details>
