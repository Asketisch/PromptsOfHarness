---
tool: ProposeGoal
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `ProposeGoal`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `ProposeGoalInput` / `ProposeGoalOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `condition` | `string` | Yes | `-` | The completion condition to set, written so a separate evaluator can verify it from the conversation (e.g. "all tests in test/auth pass (bun test exits 0)"). At most 500 characters — the user must be able to read the whole condition in the approval dialog. |
| `ask_user` | `boolean` | No | `-` | Whether to ask the user for approval before the goal is set. Defaults to true — an approval dialog is shown. Set false ONLY when the user's own words in this conversation stated this outcome as what they want; the goal is then set directly, with a visible notice in the transcript, and the user can clear it with /goal clear. While a goal is active the dialog is shown whatever this says. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface ProposeGoalInput {
  /**
   * The completion condition to set, written so a separate evaluator can verify it from the conversation (e.g. "all tests in test/auth pass (bun test exits 0)"). At most 500 characters — the user must be able to read the whole condition in the approval dialog.
   */
  condition: string;
  /**
   * Whether to ask the user for approval before the goal is set. Defaults to true — an approval dialog is shown. Set false ONLY when the user's own words in this conversation stated this outcome as what they want; the goal is then set directly, with a visible notice in the transcript, and the user can clear it with /goal clear. While a goal is active the dialog is shown whatever this says.
   */
  ask_user?: boolean;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `ProposeGoalOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `condition` (`string`), `askUser` (`boolean`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ProposeGoalOutput {
  /**
   * The condition shown to the user for approval, or set directly
   */
  condition: string;
  /**
   * Whether the user was asked for approval (true) or the goal was set directly (false)
   */
  askUser: boolean;
}
```

</details>
