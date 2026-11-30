---
tool: web_search
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/web_search/mod.rs
schema_origin: rust-schemars
output_contract: structured-output-schema
---

# `web_search`

## 1. Description（模型可见描述）

Search the web for up-to-date information, tailored for coding and software development tasks.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `query` | `String` | Yes | `-` |  |
| `allowed_domains` | `Option<Vec<String>>` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct WebSearchInput {
    #[schemars(description = "The search query to perform.")]
    pub query: String,
    #[schemars(description = "Optional list of domains to restrict search to.")]
    pub allowed_domains: Option<Vec<String>>,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed Rust `Output` / `ToolOutput` struct rendered by agent bridge.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```rust
#[derive(Debug, Clone, Serialize, Deserialize, JsonSchema)]
pub struct WebSearchOutput {
    pub query: String,
    pub content: String,
    pub citations: Vec<String>,
    pub allowed_domains: Option<Vec<String>>,

    /// A complete model-visible body that replaces the default rendering of `content`
    #[serde(skip_serializing_if = "Option::is_none", default)]
    pub pre_formatted: Option<String>,
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/web_search/mod.rs`).
