---
tool: OfferChromeSetup
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `OfferChromeSetup`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `OfferChromeSetupInput` / `OfferChromeSetupOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `reason` | `string` | No | `-` | A short phrase naming what the task needs the user's own browser for. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface OfferChromeSetupInput {
  /**
   * A short phrase naming what the task needs the user's own browser for.
   */
  reason?: string;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `OfferChromeSetupOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `outcome` (`"connected" | "not_now" | "no_attempt_yet"`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface OfferChromeSetupOutput {
  outcome: "connected" | "not_now" | "no_attempt_yet";
}
```

</details>
