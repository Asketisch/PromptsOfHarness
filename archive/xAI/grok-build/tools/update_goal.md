---
tool: update_goal
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/update_goal/mod.rs
schema_origin: rust-schemars
output_contract: structured-output-schema
---

# `update_goal`

## 1. Description（模型可见描述）

Report progress on the active goal. Use the parameters to log a status message, mark the goal completed, or flag that you're blocked.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `completed` | `Option<bool>` | No | `-` |  |
| `message` | `Option<String>` | No | `-` |  |
| `blocked_reason` | `Option<String>` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct UpdateGoalInput {
    #[serde(
        default,
        deserialize_with = "crate::types::schema::deserialize_lenient_option_bool"
    )]
    #[schemars(
        description = "Set to true ONLY when the goal is fully achieved. This ends goal mode. Use together with `message` to include a completion summary."
    )]
    pub completed: Option<bool>,

    #[serde(default)]
    #[schemars(
        description = "Optional short message logged as progress (visible in tool response, not surfaced to the pager dashboard). Use with `completed: true` for a completion summary."
    )]
    pub message: Option<String>,

    #[serde(default)]
    #[schemars(
        description = "Set only when truly stuck after 3+ consecutive failed attempts at the same problem. If set, the goal is paused as blocked. This is a FAILURE signal — never put success text here. For success, use `completed: true` with `message`."
    )]
    pub blocked_reason: Option<String>,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed Rust `Output` / `ToolOutput` struct rendered by agent bridge.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct UpdateGoalOutput {
    pub success: bool,
    pub summary: String,
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/update_goal/mod.rs`).
