---
tool: plan_mode
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/plan-mode-prompts.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/plan-mode-prompts.ts
  - apps/zcode-cli/packages/contracts/src/tools/plan-mode.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `plan_mode`

## 1. Description（模型可见描述）

createEnterPlanModeProviderDescription()

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const EnterPlanModeOutputSchema = z
  .object({
    message: z.string().min(1).describe("Confirmation that plan mode was entered."),
    previousMode: z
      .enum(["plan", "build", "edit", "yolo", "guarded", "auto"])
      .describe("Session mode before EnterPlanMode ran."),
    mode: z
      .enum(["plan", "build", "edit", "yolo", "guarded", "auto"])
      .describe("Current permission mode."),
    planEnabled: z.boolean().optional(),
    previousPlanEnabled: z.boolean().optional(),
  })
  .strict();
```

</details>
