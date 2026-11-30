---
tool: request_plugin_install
harness: codex
source_path: codex-rs/core/src/tools/handlers/request_plugin_install_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/request_plugin_install_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: unstructured-text
---

# `request_plugin_install`

## 1. Description（模型可见描述）



## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `tool_type` | `string` | Yes | `-` | Type of discoverable tool to suggest. Use "connector" or "plugin". |
| `action_type` | `string` | Yes | `-` | Suggested action for the tool. Use "install". |
| `tool_id` | `string` | Yes | `-` | Connector or plugin id to suggest. |
| `suggest_reason` | `string` | Yes | `-` | Concise one-line user-facing reason why this plugin or connector can help with the current request. |
| `plugin_id` | `string` | No | `-` | The parenthesized plugin ID from the `<recommended_plugins>` list. |
| `suggest_reason` | `string` | Yes | `-` | Concise one-line user-facing reason why this plugin can help with the current request. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
pub(crate) fn create_request_plugin_install_tool(
    presentation: ToolSuggestPresentation,
) -> ToolSpec {
    let (properties, required, description) = match presentation {
        ToolSuggestPresentation::ListTool => (
            BTreeMap::from([
                (
                    "tool_type".to_string(),
                    JsonSchema::string(Some(
                        "Type of discoverable tool to suggest. Use \"connector\" or \"plugin\"."
                            .to_string(),
                    )),
                ),
                (
                    "action_type".to_string(),
                    JsonSchema::string(Some(
                        "Suggested action for the tool. Use \"install\".".to_string(),
                    )),
                ),
                (
                    "tool_id".to_string(),
                    JsonSchema::string(Some("Connector or plugin id to suggest.".to_string())),
                ),
                (
                    "suggest_reason".to_string(),
                    JsonSchema::string(Some(
                        "Concise one-line user-facing reason why this plugin or connector can help with the current request."
                            .to_string(),
                    )),
                ),
            ]),
            vec![
                "tool_type".to_string(),
                "action_type".to_string(),
                "tool_id".to_string(),
                "suggest_reason".to_string(),
            ],
            format!(
                "# Request plugin/connector install\n\nUse this tool only after `{LIST_AVAILABLE_PLUGINS_TO_INSTALL_TOOL_NAME}` returns a plugin or connector that exactly matches the user's explicit request.\n\nDo not use it for adjacent capabilities, broad recommendations, or tools that merely seem useful. Pass the returned `tool_type` through directly, and pass the returned `id` as `tool_id`.\n\nIMPORTANT: DO NOT call this tool in parallel with other tools."
            ),
        ),
        ToolSuggestPresentation::RecommendationContext => (
            BTreeMap::from([
                (
                    "plugin_id".to_string(),
                    JsonSchema::string(Some(
                        "The parenthesized plugin ID from the `<recommended_plugins>` list."
                            .to_string(),
                    )),
                ),
                (
                    "suggest_reason".to_string(),
                    JsonSchema::string(Some(
                        "Concise one-line user-facing reason why this plugin can help with the current request."
                            .to_string(),
                    )),
                ),
            ]),
            vec!["plugin_id".to_string(), "suggest_reason".to_string()],
            "# Suggest a recommended plugin installation\n\nUse this tool only when all of the following are true:\n- The user explicitly asks to use a specific plugin that is not already available in the current context or active `tools` list.\n- Tool search has already been exhausted and did not find or make the requested tool callable.\n- The plugin is listed in `<recommended_plugins>`.\n\nDo not use it for adjacent capabilities, broad recommendations, or plugins that merely seem useful. Briefly explain why the plugin can help with the current request in `suggest_reason`.\n\nIMPORTANT: DO NOT call this tool in parallel with other tools.".to_string(),
        ),
    };

    ToolSpec::Function(ResponsesApiTool {
        name: REQUEST_PLUGIN_INSTALL_TOOL_NAME.to_string(),
        description,
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(properties, Some(required), Some(false.into())),
        output_schema: None,
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns text / responses output items without a separate output JSON schema.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- `strict`: `false` (`codex-rs/core/src/tools/spec_plan.rs` controls runtime gating).
