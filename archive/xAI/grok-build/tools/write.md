---
tool: write
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/opencode/write/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `write`

## 1. Description（模型可见描述）

Create or overwrite a file.

- Writing to an existing path replaces the file${%- if tools.by_kind.read %} — read it first with the ${{ tools.by_kind.read }} tool${%- endif %}.
- Parent directories are created for you.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `String` | Yes | `-` | The absolute path to the file to write. |
| `content` | `String` | Yes | `-` | The full file content to write. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct WriteInput {
    /// The absolute path to the file to write.
    pub file_path: String,

    /// The full file content to write.
    pub content: String,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `opencode` (`crates/codegen/xai-grok-tools/src/implementations/opencode/write/mod.rs`).
