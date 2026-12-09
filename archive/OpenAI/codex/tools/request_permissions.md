---
tool: request_permissions
harness: codex
source_path: codex-rs/core/src/tools/handlers/shell_spec.rs
evidence_paths:
  - codex-rs/core/src/tools/handlers/shell_spec.rs
  - codex-rs/core/src/tools/spec_plan.rs
schema_origin: rust-json-schema
output_contract: unstructured-text
---

# `request_permissions`

## 1. Description（模型可见描述）

Dynamically constructed: `format!(`

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `reason` | `string` | No | `-` | Optional short explanation for why additional permissions are needed. |
| `environment_id` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
pub(crate) fn create_request_permissions_tool(per_environment_context: bool) -> ToolSpec {
    let (targeting, id_description) = if per_environment_context {
        (
            "`environment_id` is required when more than one environment is attached.",
            ENVIRONMENT_ID_DESCRIPTION,
        )
    } else {
        (
            "Use environment_id to target a specific attached environment; omit it to use the primary environment.",
            LEGACY_ENVIRONMENT_ID_DESCRIPTION,
        )
    };
    let properties = BTreeMap::from([
        (
            "reason".to_string(),
            JsonSchema::string(Some(
                "Optional short explanation for why additional permissions are needed.".to_string(),
            )),
        ),
        (
            "environment_id".to_string(),
            JsonSchema::string(Some(id_description.to_string())),
        ),
        ("permissions".to_string(), permission_profile_schema()),
    ]);

    let tool = ResponsesApiTool {
        name: REQUEST_PERMISSIONS_TOOL_NAME.to_string(),
        description: format!(
            "Request additional filesystem or network permissions from the user and wait for the client to grant a subset of the requested permission profile. {targeting} Relative filesystem paths resolve against the selected environment cwd. Granted permissions apply automatically to later shell-like commands in the current turn, or for the rest of the session if the client approves them at session scope."
        ),
        strict: false,
        defer_loading: None,
        parameters: JsonSchema::object(
            properties,
            Some(vec!["permissions".to_string()]),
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
