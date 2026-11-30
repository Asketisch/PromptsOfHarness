---
tool: view_image
harness: codex
source_path: codex-rs/core/src/tools/handlers/view_image_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/view_image_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: unstructured-text
---

# `view_image`

## 1. Description（模型可见描述）

View a local image file from the filesystem when visual inspection is needed. Use this for images already available on disk.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | Local filesystem path to an image file. |
| `environment_id` | `string` | No | `-` | Environment id from <environment_context>. Omit to use the primary environment. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
use codex_protocol::models::VIEW_IMAGE_TOOL_NAME;
use codex_tools::JsonSchema;
use codex_tools::ResponsesApiTool;
use codex_tools::ToolSpec;
use serde_json::Value;
use serde_json::json;
use std::collections::BTreeMap;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct ViewImageToolOptions {
    pub can_request_original_image_detail: bool,
    pub unified_image_budget: bool,
    pub include_environment_id: bool,
}

pub fn create_view_image_tool(options: ViewImageToolOptions) -> ToolSpec {
    let mut properties = BTreeMap::from([(
        "path".to_string(),
        JsonSchema::string(Some("Local filesystem path to an image file.".to_string())),
    )]);
    if options.can_request_original_image_detail && !options.unified_image_budget {
        properties.insert(
            "detail".to_string(),
            JsonSchema::string_enum(
                vec![json!("high"), json!("original")],
                Some(
                    "Image detail level. Defaults to `high`; use `original` to preserve exact resolution.".to_string(),
                ),
            ),
        );
    }
    if options.include_environment_id {
        properties.insert(
            "environment_id".to_string(),
            JsonSchema::string(Some(
                "Environment id from <environment_context>. Omit to use the primary environment."
                    .to_string(),
            )),
        );
    }

    ToolSpec::Function(ResponsesApiTool {
        name: VIEW_IMAGE_TOOL_NAME.to_string(),
        description: "View a local image file from the filesystem when visual inspection is needed. Use this for images already available on disk."
            .to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(properties, Some(vec!["path".to_string()]), Some(false.into())),
        output_schema: Some(view_image_output_schema(options).into()),
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns text / responses output items without a separate output JSON schema.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- `strict`: `false` (`codex-rs/core/src/tools/spec_plan.rs` controls runtime gating).
