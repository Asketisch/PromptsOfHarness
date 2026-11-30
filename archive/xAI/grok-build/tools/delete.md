---
tool: delete
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/scheduler/delete.rs
schema_origin: rust-schemars
output_contract: structured-output-schema
---

# `delete`

## 1. Description（模型可见描述）

Cancel a scheduled task by ID.

Returns success: true if the task was found and removed, false if no task with that ID exists.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `id` | `String` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct SchedulerDeleteInput {
    /// The scheduled task ID to cancel.
    #[schemars(description = "The task ID to cancel (from scheduler_create output)")]
    pub id: String,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed Rust `Output` / `ToolOutput` struct rendered by agent bridge.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct SchedulerDeleteOutput {
    pub success: bool,
    pub message: String,
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/scheduler/delete.rs`).
