---
tool: list_dir
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/list_dir/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `list_dir`

## 1. Description（模型可见描述）

Lists files and directories in a given path.
The '${{ params.list.target_directory }}' parameter can be relative to the workspace root or absolute.

Other details:
    - The result does not display dot-files and dot-directories.
    - Respects .gitignore patterns (files/directories ignored by git are not shown).
    - Large directories are summarized with file counts and extension breakdowns instead of listing all files.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `target_directory` | `String` | Yes | `-` |  |
| `max_output_chars` | `Option<usize>` | No | `-` | BFS expansion stops when this budget would be exceeded. Defaults to `DEFAULT_MAX_OUTPUT_CHARS` (10,000) to match the Python |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct ListDirInput {
    #[schemars(
        description = "Path to directory to list contents of, relative to the workspace root or absolute."
    )]
    pub target_directory: String,
}

#[derive(Debug, Clone, Default, serde::Serialize, serde::Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ListDirParams {
    /// BFS expansion stops when this budget would be exceeded.
    /// Defaults to `DEFAULT_MAX_OUTPUT_CHARS` (10,000) to match the Python
    pub max_output_chars: Option<usize>,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/list_dir/mod.rs`).
