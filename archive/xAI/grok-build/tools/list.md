---
tool: list
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/scheduler/list.rs
schema_origin: rust-schemars
output_contract: structured-output-schema
---

# `list`

## 1. Description（模型可见描述）

List all active scheduled tasks with their IDs, prompts, intervals, and next fire times.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `String` | Yes | `-` |  |
| `prompt` | `String` | Yes | `-` |  |
| `interval_human` | `String` | Yes | `-` |  |
| `next_fire_at` | `String` | Yes | `-` |  |
| `created_at` | `String` | Yes | `-` |  |
| `recurring` | `bool` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct SchedulerListInput {}

#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
#[serde(rename_all = "camelCase")]
pub struct ScheduledTaskSummary {
    pub id: String,
    pub prompt: String,
    pub interval_human: String,
    pub next_fire_at: String,
    pub created_at: String,
    pub recurring: bool,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed Rust `Output` / `ToolOutput` struct rendered by agent bridge.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct SchedulerListOutput {
    pub tasks: Vec<ScheduledTaskSummary>,
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/scheduler/list.rs`).
