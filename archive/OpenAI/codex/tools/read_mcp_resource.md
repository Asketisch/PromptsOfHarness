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
pub(crate) fn mcp_resource_tool_namespace(name: &str) -> Option<&'static str> {
    matches!(
        name,
        LIST_RESOURCES_TOOL_NAME | LIST_RESOURCE_TEMPLATES_TOOL_NAME | READ_RESOURCE_TOOL_NAME
    )
    .then_some(MCP_RESOURCE_NAMESPACE)
}

pub(super) fn create_list_mcp_resources_tool(
    namespace: McpResourceToolNamespace,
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
        name: LIST_RESOURCES_TOOL_NAME.to_string(),
        description: "Lists resources provided by MCP servers. Resources allow servers to share data that provides context to language models, such as files, database schemas, or application-specific information. Prefer resources over web search when possible.".to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(properties, /*required*/ None, Some(false.into())),
        output_schema: None,
    };
    resource_tool_spec(namespace, tool, messages, include_environment_id)
}

pub(super) fn create_list_mcp_resource_templates_tool(
    namespace: McpResourceToolNamespace,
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
        name: LIST_RESOURCE_TEMPLATES_TOOL_NAME.to_string(),
        description: "Lists resource templates provided by MCP servers. Parameterized resource templates allow servers to share data that takes parameters and provides context to language models, such as files, database schemas, or application-specific information. Prefer resource templates over web search when possible.".to_string(),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(properties, /*required*/ None, Some(false.into())),
        output_schema: None,
    };
    resource_tool_spec(namespace, tool, messages, include_environment_id)
}

pub(super) fn create_read_mcp_resource_tool(
    namespace: McpResourceToolNamespace,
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
        name: READ_RESOURCE_TOOL_NAME.to_string(),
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
