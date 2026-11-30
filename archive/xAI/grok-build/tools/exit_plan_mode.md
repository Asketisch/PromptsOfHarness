---
tool: exit_plan_mode
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/exit_plan_mode/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `exit_plan_mode`

## 1. Description（模型可见描述）

Exit plan mode and present your plan to the user.

Use this after you have finished writing your plan to the plan file in plan mode.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct ExitPlanModeInput {}

/// `ExitPlanMode` tool. Reads the plan file from disk and signals to the orchestration layer that the agent is done
/// planning. The client receives a `PlanModeExited` notification with the plan content and is responsible for
/// presenting the approval UI. Params: `()` — no per-tool configuration.
#[derive(Debug, Default)]
pub struct ExitPlanModeTool;

impl crate::types::tool_metadata::ToolMetadata for ExitPlanModeTool {
    fn kind(&self) -> ToolKind {
        ToolKind::ExitPlan
    }

    fn tool_namespace(&self) -> ToolNamespace {
        ToolNamespace::GrokBuild
    }

    fn emitted_notifications(&self) -> &'static [&'static str] {
        &["PlanModeExited"]
    }

    fn description_template(&self) -> &str {
        r#"Exit plan mode and present your plan to the user.

Use this after you have finished writing your plan to the plan file in plan mode."#
    }

    fn requires_expr(&self) -> Expr<ToolRequirement> {
        // ExitPlanMode can only exist if EnterPlanMode is also registered —
        // exiting plan mode without the ability to enter would be nonsensical.
        use crate::implementations::grok_build::enter_plan_mode::EnterPlanModeTool;
        Expr::Value(ToolRequirement::Tool {
            namespace: crate::types::tool_metadata::ToolMetadata::tool_namespace(
                &EnterPlanModeTool,
            )
            .to_string(),
            id: xai_tool_runtime::Tool::id(&EnterPlanModeTool).to_string(),
            if_params: None,
        })
    }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/exit_plan_mode/mod.rs`).
