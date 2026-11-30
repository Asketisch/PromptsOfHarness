---
tool: ask_user_question
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/ask-user-question.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/ask-user-question.ts
  - apps/zcode-cli/packages/contracts/src/tools/ask-user-question.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `ask_user_question`

## 1. Description（模型可见描述）

[
    "Use this tool only when you are blocked on a decision that is genuinely the user's to make: one you cannot resolve from the request

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `questions` | `string` | Yes | `-` | Questions to ask the user (1-4 questions) |
| `answers` | `string` | No | `-` | User answers collected by the permission component |
| `annotations` | `string` | No | `-` |  |
| `metadata` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    questions: z
      .array(AskUserQuestionSchema)
      .min(1)
      .max(4)
      .describe("Questions to ask the user (1-4 questions)"),
    answers: z
      .record(z.string(), z.string())
      .optional()
      .describe("User answers collected by the permission component"),
    annotations: z
      .record(z.string(), AskUserQuestionAnnotationSchema)
      .optional()
      .describe(
        "Optional per-question annotations from the user (e.g., notes on preview selections). Keyed by question text.",
      ),
    metadata: AskUserQuestionMetadataSchema.optional().describe(
      "Optional metadata for tracking and analytics purposes. Not displayed to user.",
    ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.
- Model content formatters (`ModelMessageContent`): `formatAskUserQuestionModelContent()`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const AskUserQuestionOutputSchema = z
  .object({
    questions: z.array(AskUserQuestionSchema).min(1).max(4),
    answers: z.record(z.string(), z.string()).describe("User answers keyed by question text."),
    annotations: z
      .record(z.string(), AskUserQuestionAnnotationSchema)
      .optional()
      .describe("Optional per-question annotations keyed by question text."),
  })
  .strict();
```

</details>
