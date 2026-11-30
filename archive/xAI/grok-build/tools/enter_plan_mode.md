---
tool: enter_plan_mode
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/enter_plan_mode/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `enter_plan_mode`

## 1. Description（模型可见描述）

Use this tool when a task has ambiguity about the right approach or when the user asks you to write a plan. This tool enables a read-only plan mode where you explore the codebase and create an implementation plan for the user.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct EnterPlanModeInput {}

/// `EnterPlanMode` tool: signals plan mode entry and seeds the session plan file, returning a
/// [`PlanFileSeedStatus`]. Params: `()` — no per-tool configuration.
#[derive(Debug, Default)]
pub struct EnterPlanModeTool;

impl crate::types::tool_metadata::ToolMetadata for EnterPlanModeTool {
    fn kind(&self) -> ToolKind {
        ToolKind::EnterPlan
    }

    fn tool_namespace(&self) -> ToolNamespace {
        ToolNamespace::GrokBuild
    }

    fn emitted_notifications(&self) -> &'static [&'static str] {
        &["PlanModeEntered"]
    }

    fn description_template(&self) -> &str {
        r#"Use this tool when a task has ambiguity about the right approach or when the user asks you to write a plan. This tool enables a read-only plan mode where you explore the codebase and create an implementation plan for the user."#
    }

    fn requires_expr(&self) -> Expr<ToolRequirement> {
        // EnterPlanMode can only exist if ExitPlanMode is also registered —
        // entering plan mode without the ability to exit would be a dead-end.
        use crate::implementations::grok_build::exit_plan_mode::ExitPlanModeTool;
        Expr::Value(ToolRequirement::Tool {
            namespace: crate::types::tool_metadata::ToolMetadata::tool_namespace(&ExitPlanModeTool)
                .to_string(),
            id: xai_tool_runtime::Tool::id(&ExitPlanModeTool).to_string(),
            if_params: None,
        })
    }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/enter_plan_mode/mod.rs`).
