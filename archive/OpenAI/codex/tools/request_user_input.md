---
tool: request_user_input
harness: codex
source_path: codex-rs/core/src/tools/handlers/request_user_input_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/request_user_input_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: unstructured-text
---

# `request_user_input`

## 1. Description（模型可见描述）



## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `label` | `string` | Yes | `-` | User-facing label (1-5 words). |
| `description` | `string` | Yes | `-` | One short sentence explaining impact/tradeoff if selected. |
| `id` | `string` | No | `-` | Stable identifier for mapping answers (snake_case). |
| `header` | `string` | No | `-` | Short header label shown in the UI (12 or fewer chars). |
| `question` | `string` | No | `-` | Single-sentence prompt shown to the user. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
use codex_protocol::config_types::ModeKind;
use codex_protocol::request_user_input::RequestUserInputQuestion;
use codex_tools::JsonSchema;
use codex_tools::ResponsesApiNamespace;
use codex_tools::ResponsesApiNamespaceTool;
use codex_tools::ResponsesApiTool;
use codex_tools::ToolSpec;
use serde::Deserialize;
use std::collections::BTreeMap;

pub(crate) const MESSAGE_USER_NAMESPACE: &str = "message_user";
pub const REQUEST_USER_INPUT_TOOL_NAME: &str = "request_user_input";

#[derive(Debug, Clone, Deserialize, PartialEq, Eq)]
pub(crate) struct RequestUserInputToolArgs {
    pub questions: Vec<RequestUserInputQuestion>,
}

pub fn create_request_user_input_tool(description: String) -> ToolSpec {
    let option_props = BTreeMap::from([
        (
            "label".to_string(),
            JsonSchema::string(Some("User-facing label (1-5 words).".to_string())),
        ),
        (
            "description".to_string(),
            JsonSchema::string(Some(
                "One short sentence explaining impact/tradeoff if selected.".to_string(),
            )),
        ),
    ]);

    let options_schema = JsonSchema::array(JsonSchema::object(
            option_props,
            Some(vec!["label".to_string(), "description".to_string()]),
            Some(false.into()),
        ), Some(
            "Provide 2-3 mutually exclusive choices. Put the recommended option first and suffix its label with \"(Recommended)\". Do not include an \"Other\" option in this list; the client will add a free-form \"Other\" option automatically."
                .to_string(),
        ));

    let question_props = BTreeMap::from([
        (
            "id".to_string(),
            JsonSchema::string(Some(
                "Stable identifier for mapping answers (snake_case).".to_string(),
            )),
        ),
        (
            "header".to_string(),
            JsonSchema::string(Some(
                "Short header label shown in the UI (12 or fewer chars).".to_string(),
            )),
        ),
        (
            "question".to_string(),
            JsonSchema::string(Some(
                "Single-sentence prompt shown to the user.".to_string(),
            )),
        ),
        ("options".to_string(), options_schema),
    ]);

    let questions_schema = JsonSchema::array(
        JsonSchema::object(
            question_props,
            Some(vec![
                "id".to_string(),
                "header".to_string(),
                "question".to_string(),
                "options".to_string(),
            ]),
            Some(false.into()),
        ),
        Some("Questions to show the user. Prefer 1 and do not exceed 3".to_string()),
    );

    let properties = BTreeMap::from([("questions".to_string(), questions_schema)]);

    ToolSpec::Namespace(ResponsesApiNamespace {
        name: MESSAGE_USER_NAMESPACE.to_string(),
        description: "Ask the user questions.".to_string(),
        tools: vec![ResponsesApiNamespaceTool::Function(ResponsesApiTool {
            name: REQUEST_USER_INPUT_TOOL_NAME.to_string(),
            description,
            strict: false,
            defer_loading: None,
            parameters: JsonSchema::object(
                properties,
                Some(vec!["questions".to_string()]),
                Some(false.into()),
            ),
            output_schema: None,
        }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns text / responses output items without a separate output JSON schema.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- `strict`: `false` (`codex-rs/core/src/tools/spec_plan.rs` controls runtime gating).
