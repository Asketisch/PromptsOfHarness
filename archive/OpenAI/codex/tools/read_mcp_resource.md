---
tool: read_mcp_resource
harness: codex
source_path: codex-rs/core/src/tools/handlers/mcp_resource_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/mcp_resource_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: unstructured-text
---

# `read_mcp_resource`

## 1. Description（模型可见描述）

Read a specific resource from an MCP server given the server name and resource URI.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `server` | `string` | Yes | `-` | MCP server name. Omit to list resources from every configured server. |
| `cursor` | `string` | No | `-` | Opaque cursor from a previous list_mcp_resources call; omit for the first page. |
| `server` | `string` | Yes | `-` | MCP server name. Omit to list resource templates from every configured server. |
| `cursor` | `string` | No | `-` | Opaque cursor from a previous list_mcp_resource_templates call; omit for the first page. |
| `server` | `string` | Yes | `-` | MCP server name exactly as configured. Must match the 'server' field returned by list_mcp_resources. |
| `uri` | `string` | Yes | `-` | Resource URI to read. Must be one of the URIs returned by list_mcp_resources. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
use codex_protocol::openai_models::ToolMessage;
use codex_tools::JsonSchema;
use codex_tools::ResponsesApiTool;
use codex_tools::ToolSpec;
use codex_tools::with_catalog_tool_message;
use std::collections::BTreeMap;

pub fn create_list_mcp_resources_tool(
    messages: Option<&ToolMessage>,
    include_environment_id: bool,
) -> ToolSpec {
    let properties = BTreeMap::from([
        (
            "server".to_string(),
            JsonSchema::string(Some(
                "MCP server name. Omit to list resources from every configured server.".to_string(),
            )),
        ),
        (
            "cursor".to_string(),
            JsonSchema::string(Some(
                "Opaque cursor from a previous list_mcp_resources call; omit for the first page."
                    .to_string(),
            )),
        ),
    ]);

    let tool = ResponsesApiTool {
        name: "list_mcp_resources".to_string(),
        description: "Lists resources provided by MCP servers. Resources allow servers to share data that provides context to language models, such as files, database schemas, or application-specific information. Prefer resources over web search when possible.".to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(properties, /*required*/ None, Some(false.into())),
        output_schema: None,
    };
    resource_tool_spec(tool, messages, include_environment_id)
}

pub fn create_list_mcp_resource_templates_tool(
    messages: Option<&ToolMessage>,
    include_environment_id: bool,
) -> ToolSpec {
    let properties = BTreeMap::from([
        (
            "server".to_string(),
            JsonSchema::string(Some(
                "MCP server name. Omit to list resource templates from every configured server."
                    .to_string(),
            )),
        ),
        (
            "cursor".to_string(),
            JsonSchema::string(Some(
                "Opaque cursor from a previous list_mcp_resource_templates call; omit for the first page."
                    .to_string(),
            )),
        ),
    ]);

    let tool = ResponsesApiTool {
        name: "list_mcp_resource_templates".to_string(),
        description: "Lists resource templates provided by MCP servers. Parameterized resource templates allow servers to share data that takes parameters and provides context to language models, such as files, database schemas, or application-specific information. Prefer resource templates over web search when possible.".to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(properties, /*required*/ None, Some(false.into())),
        output_schema: None,
    };
    resource_tool_spec(tool, messages, include_environment_id)
}

pub fn create_read_mcp_resource_tool(
    messages: Option<&ToolMessage>,
    include_environment_id: bool,
) -> ToolSpec {
    let properties = BTreeMap::from([
        (
            "server".to_string(),
            JsonSchema::string(Some(
                "MCP server name exactly as configured. Must match the 'server' field returned by list_mcp_resources."
                    .to_string(),
            )),
        ),
        (
            "uri".to_string(),
            JsonSchema::string(Some(
                "Resource URI to read. Must be one of the URIs returned by list_mcp_resources."
                    .to_string(),
            )),
        ),
    ]);

    let tool = ResponsesApiTool {
        name: "read_mcp_resource".to_string(),
        description:
            "Read a specific resource from an MCP server given the server name and resource URI."
                .to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(
            properties,
            Some(vec!["server".to_string(), "uri".to_string()]),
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
