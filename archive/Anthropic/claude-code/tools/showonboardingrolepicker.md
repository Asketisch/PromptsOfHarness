---
tool: ShowOnboardingRolePicker
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.1.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.1.md
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.1
  - cloud-fable-5.2
---

# `ShowOnboardingRolePicker`

## 1. Description（模型可见描述）

### cloud-fable-5.1

Render a clickable role-picker chip row during Cowork onboarding. Call this when asking the user what kind of work they do so they can pick their role and get a matching plugin installed. The role list is hardcoded in the frontend — call with no args.

The call blocks until the user responds. Three resolution paths all land in the tool result: chip click or free-form typed answer → {"role": "Legal"} or {"role": "paralegal"}; X button → {"dismissed": true}. An empty object {} means the user approved without picking a role — treat it like a dismissal. Free-form roles may not match the chip list — search the marketplace with whatever string you get.

Do NOT call this in normal conversation. Only call this when explicitly helping the user set up Cowork for their role/job function.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `ShowOnboardingRolePickerInput` / `ShowOnboardingRolePickerOutput`.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {},
  "type": "object"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `ShowOnboardingRolePickerOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `role` (`string`), `dismissed` (`boolean`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ShowOnboardingRolePickerOutput {
  role?: string;
  dismissed?: boolean;
}
```

</details>
