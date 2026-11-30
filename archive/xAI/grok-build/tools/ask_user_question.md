---
tool: ask_user_question
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/ask_user_question/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `ask_user_question`

## 1. Description（模型可见描述）

Ask the user one or more multiple-choice questions.

- Every question automatically gets an "Other" choice where the user can type their own answer.
- Put your recommended option first and append "(Recommended)" to its label.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `timeout_enabled` | `Option<bool>` | No | `-` |  |
| `timeout_secs` | `Option<u64>` | No | `-` |  |
| `non_interactive` | `Option<bool>` | No | `-` |  |
| `questions` | `Vec<Question>` | Yes | `-` |  |
| `use_id_keyed_format` | `bool` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, Copy, Default, PartialEq, Eq, serde::Serialize, serde::Deserialize)]
pub struct AskUserQuestionParams {
    /// `Some(false)` disarms the questionnaire timer entirely (wait forever
    /// for an answer). `None`/`Some(true)` keep the timer armed.
    #[serde(default)]
    pub timeout_enabled: Option<bool>,
    /// Wait budget in seconds when the timer is armed (positive integer).
    /// `None` falls back to the env override / [`RESPONSE_TIMEOUT`].
    #[serde(default)]
    pub timeout_secs: Option<u64>,
    /// Session state stamped by the agent builder for non-interactive
    /// sessions (headless `-p`, SDK) — NOT a user config key. `Some(true)`
    /// switches the cancel/timeout result to [`format::NO_OPERATOR_TEXT`].
    #[serde(default)]
    pub non_interactive: Option<bool>,
}

#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct AskUserQuestionInput {
    /// The questions to ask, each with its own options. At least one question
    /// is required.
    #[schemars(description = "The questions to ask, each with its own options.")]
    pub questions: Vec<Question>,

    /// Internal flag: when `true`, the tool result is formatted in the alternate shape (referenced
    /// by id, not label). Skipped on the wire and from the JSON schema so the model never sees or
    /// controls this field.
    #[serde(default, skip)]
    #[schemars(skip)]
    pub use_id_keyed_format: bool,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/ask_user_question/mod.rs`).
