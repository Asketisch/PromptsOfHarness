---
tool: grep
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/grep/mod.rs
evidence_paths:
  - crates/codegen/xai-grok-tools/src/implementations/grok_build/grep/mod.rs
  - crates/codegen/xai-grok-tools/src/implementations/grok_build_hashline/grep.rs
  - crates/codegen/xai-grok-tools/src/implementations/opencode/grep/mod.rs
schema_origin: rust-schemars
output_contract: structured-output-schema
---

# `grep`

## 1. Description（模型可见描述）

### grok_build

Search file contents with regular expressions (ripgrep).

- Full regex syntax, so escape literal special characters: `functionCall\(`, or `interface\{\}` to find interface{} in Go.
- Pass ${{ params.search.pattern }} as a raw regex string — no surrounding quotes.
- Respects .gitignore unless you pass a broad glob like '--glob *'.
- Only filter by '${{ params.search.type }}' or '${{ params.search.glob }}' when you are sure of the file type; import paths may not match source file types (.js vs .ts).
- Output is ripgrep-style: ':' marks match lines, '-' marks context lines, grouped by file. Large results are capped and report "at least" counts.

### grok_build_hashline (DESCRIPTION)

Search file contents with anchor-annotated results${%- if tools.by_kind.edit %} for use with ${{ tools.by_kind.edit }}${%- endif %}.

Match lines include anchors${%- if tools.by_kind.edit %} you can pass directly to ${{ tools.by_kind.edit }}${%- if tools.by_kind.read %} without needing to ${{ tools.by_kind.read }} the file first${%- endif %}${%- endif %}. This grep format keeps grep-style separators after the anchor: `:` for
match lines and `-` for context lines.

Content output format:

  {grep_match}    ← match (:)
  {grep_context}    ← context (-)

Usage:
- ${{ params.search.pattern }} is a regex: `log.*Error`, `function\s+\w+`, `TODO`
- Default output is anchored content matches (no output-mode selector)
- Use -A, -B, -C for context lines around matches
- Only use '${{ params.search.type }}' or '${{ params.search.glob }}' when certain of the file type
- Results are capped; truncated results show "at least" counts

### opencode (DESCRIPTION)

A powerful search tool built on ripgrep

Usage:
- Prefer ${{ tools.by_kind.search }} for exact symbol/string searches. Whenever possible, use this instead of terminal grep/rg. This tool is faster and respects .gitignore
- Supports full regex syntax, e.g. `log.*Error`, `function\s+\w+`. Ensure you escape special chars to get exact matches, e.g. `functionCall\(`
- Avoid overly broad glob patterns (e.g., '--glob *') as they bypass .gitignore rules and may be slow
- The ${{ params.search.pattern }} field is a raw regex string: do NOT wrap it in quotes or add trailing quote characters unnecessarily
- Only use '${{ params.search.include }}' when certain of the file type needed. Note: import paths may not match source file types (.js vs .ts)
- Results are capped for responsiveness; truncated results show "at least" counts.
- Filter files by pattern with the ${{ params.search.include }} parameter (e.g. "*.js", "*.{ts,tsx}")
- Returns file paths and line numbers with at least one match sorted by modification time
- Use this tool when you need to find files containing specific patterns

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `String` | Yes | `-` |  |
| `path` | `Option<String>` | No | `-` |  |
| `glob` | `Option<String>` | No | `-` |  |
| `output_mode` | `Option<OutputMode>` | No | `-` |  |
| `before_context` | `Option<usize>` | No | `-` |  |
| `after_context` | `Option<usize>` | No | `-` |  |
| `context` | `Option<usize>` | No | `-` |  |
| `case_insensitive` | `bool` | Yes | `-` |  |
| `head_limit` | `Option<usize>` | No | `-` |  |
| `multiline` | `bool` | Yes | `-` |  |
| `max_output_bytes` | `Option<usize>` | No | `-` | Maximum output size in bytes before truncation. Defaults to `DEFAULT_TOOL_OUTPUT_BYTES` (40 KB) when `None`. |
| `max_chars_per_line` | `Option<usize>` | No | `-` | Maximum characters per line before truncation. Defaults to 1000 when `None`. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, Deserialize, Serialize, schemars::JsonSchema)]
pub struct GrepSearchInput {
    #[schemars(
        description = "The regular expression pattern to search for in file contents (rg --regexp)"
    )]
    pub pattern: String,

    #[schemars(
        description = "File or directory to search in (rg pattern -- PATH). Defaults to workspace path."
    )]
    pub path: Option<String>,

    #[schemars(
        description = r#"Glob pattern (rg --glob GLOB -- PATH) to filter files (e.g. "*.js", "*.{ts,tsx}")."#
    )]
    pub glob: Option<String>,

    /// Accepted on the wire when present; omitted from the JSON schema.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    #[schemars(skip)]
    pub output_mode: Option<OutputMode>,

    #[schemars(
        rename = "-B",
        with = "GrokIntegerSchema",
        description = "Number of lines to show before each match (rg -B)."
    )]
    #[serde(rename = "-B")]
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub before_context: Option<usize>,

    #[schemars(
        rename = "-A",
        with = "GrokIntegerSchema",
        description = "Number of lines to show after each match (rg -A)."
    )]
    #[serde(rename = "-A")]
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub after_context: Option<usize>,

    #[schemars(
        rename = "-C",
        with = "GrokIntegerSchema",
        description = "Number of lines to show before and after each match (rg -C)."
    )]
    #[serde(rename = "-C")]
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub context: Option<usize>,

    #[schemars(rename = "-i", description = "Case insensitive search (rg -i).")]
    #[serde(
        rename = "-i",
        default,
        deserialize_with = "crate::types::schema::deserialize_lenient_bool"
    )]
    pub case_insensitive: bool,

    #[schemars(
        description = "File type to search (rg --type). Common types: js, py, rust, go, java, etc. More efficient than glob for standard file types."
    )]
    pub r#type: Option<String>,

    #[schemars(
        with = "GrokIntegerSchema",
        description = "Limit output to first N lines/entries, equivalent to \"| head -N\". Defaults to 200 lines or 500 entries."
    )]
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub head_limit: Option<usize>,

    #[schemars(
        description = "Enable multiline mode where . matches newlines and patterns can span lines (rg -U --multiline-dotall)."
    )]
    #[serde(
        default,
        deserialize_with = "crate::types::schema::deserialize_lenient_bool"
    )]
    pub multiline: bool,
}

#[derive(Debug, Clone, Default, serde::Serialize, serde::Deserialize)]
#[serde(deny_unknown_fields)]
pub struct GrepParams {
    /// Maximum output size in bytes before truncation.
    /// Defaults to `DEFAULT_TOOL_OUTPUT_BYTES` (40 KB) when `None`.
    pub max_output_bytes: Option<usize>,
    /// Maximum characters per line before truncation.
    /// Defaults to 1000 when `None`.
    pub max_chars_per_line: Option<usize>,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed Rust `Output` / `ToolOutput` struct rendered by agent bridge.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```rust
#[derive(Debug, Clone, Serialize, Deserialize, JsonSchema)]
pub struct GrepSearchOutput {
    pub stdout: Vec<u8>,
    pub stderr: Vec<u8>,
    pub exit_code: i32,
    pub match_count: usize,
    #[serde(default)]
    pub file_matches: Vec<GrepFileMatch>,
}
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/grep/mod.rs`).

- Toolset implementation variant: `grok_build_hashline` (`crates/codegen/xai-grok-tools/src/implementations/grok_build_hashline/grep.rs`).

- Toolset implementation variant: `opencode` (`crates/codegen/xai-grok-tools/src/implementations/opencode/grep/mod.rs`).
