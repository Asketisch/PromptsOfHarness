---
tool: search_replace
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/search_replace/mod.rs
evidence_paths:
  - crates/codegen/xai-grok-tools/src/implementations/grok_build/search_replace/mod.rs
  - crates/codegen/xai-grok-tools/src/implementations/grok_build_concise/search_replace.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `search_replace`

## 1. Description（模型可见描述）

### grok_build (DESCRIPTION_FULL)

Replace an exact string in a file.

${% if tools.by_kind.read -%}
- `${{ tools.by_kind.read }}` prefixes each line with "LINE_NUMBER→". That prefix is not part of the file: match only what comes after the →, with its exact indentation.
${% endif -%}
- `${{ params.edit.old_string }}` must match exactly one place in the file. If it appears more than once, add surrounding lines to make it unique, or set `${{ params.edit.replace_all }}` to change every occurrence (handy for renaming an identifier).
- To create a new file, set `${{ params.edit.old_string }}` to an empty string. An empty `${{ params.edit.old_string }}` cannot overwrite an existing non-empty file.

### grok_build_concise (DESCRIPTION_CONCISE)

Replace an exact string in a file.

- Do not include the "LINE_NUMBER→" prefixes from file reads in ${{ params.edit.old_string }} or ${{ params.edit.new_string }}; keep the exact indentation.
- ${{ params.edit.old_string }} must match exactly one place in the file. If it appears more than once, add surrounding lines to make it unique, or set ${{ params.edit.replace_all }} to change every occurrence (handy for renaming an identifier).
- To create a new file, set ${{ params.edit.old_string }} to an empty string.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `String` | Yes | `-` |  |
| `old_string` | `String` | Yes | `-` |  |
| `new_string` | `String` | Yes | `-` |  |
| `replace_all` | `bool` | Yes | `-` |  |
| `skip_read_before_edit` | `bool` | Yes | `-` |  |
| `empty_old_string_does_not_override` | `bool` | Yes | `-` |  |
| `unicode_normalized_fallback` | `bool` | Yes | `-` |  |
| `include_user_edit_hint` | `bool` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct SearchReplaceInput {
    #[schemars(
        description = "The path to the file to modify. You can use either a relative path in the workspace or an absolute path."
    )]
    pub file_path: String,
    #[schemars(description = "The text to replace")]
    pub old_string: String,
    #[schemars(
        description = "The text to replace it with (must be different from ${{ params.edit.old_string }})"
    )]
    pub new_string: String,
    #[serde(
        default,
        deserialize_with = "crate::types::schema::deserialize_lenient_bool"
    )]
    #[schemars(
        description = "Replace all occurrences of ${{ params.edit.old_string }} (default false)"
    )]
    pub replace_all: bool,
}

#[derive(Debug, Clone, serde::Serialize, serde::Deserialize)]
#[serde(deny_unknown_fields)]
pub struct SearchReplaceParams {
    /// Deprecated runtime no-op, kept so configs still sending it deserialize under
    /// `deny_unknown_fields`. Still gates the config-time Read-tool requirement (`requires_expr`).
    #[serde(default)]
    pub skip_read_before_edit: bool,
    /// When true (opt-in), an empty `old_string` may only create a new file or fill an empty one — it never silently overwrites an existing
    /// non-empty file. Defaults to false (the legacy behavior): an empty `old_string` replaces the file's entire contents. The served description
    /// includes the guard sentence only when this is enabled (see `versioned_definition`).
    #[serde(default)]
    pub empty_old_string_does_not_override: bool,
    /// When true, enable normalized-fallback matching for Unicode confusable characters (smart quotes, em-dashes, etc.).
    /// When exact byte matching fails, the tool will retry with confusable-normalized comparison and perform the
    /// replacement if an unambiguous match is found. Default: `false` — disabled until Stage 1 diagnostics are stable.
    #[serde(default)]
    pub unicode_normalized_fallback: bool,
    /// When true, append a hint that the user may have changed the file to `NoMatchesFound` error
    /// messages. This nudges the model to re-read instead of blindly retrying with the same stale
    /// content. Default: `true`.
    #[serde(default = "default_true")]
    pub include_user_edit_hint: bool,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/search_replace/mod.rs`).

- Toolset implementation variant: `grok_build_concise` (`crates/codegen/xai-grok-tools/src/implementations/grok_build_concise/search_replace.rs`).
