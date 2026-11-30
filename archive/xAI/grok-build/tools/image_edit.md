---
tool: image_edit
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/image_edit/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `image_edit`

## 1. Description（模型可见描述）

Edit or transform existing image(s) via the xAI Imagine API; use instead of image_gen for image-to-image work (preserve likeness, transfer style, remix). Returns the saved image's absolute path. When telling the user where it was saved, refer to it by its short session-relative path (e.g. `images/1.jpg`) rather than the absolute path, so it renders as a clickable link that opens the image. Each required `image` is one reference — a user-attachment token (e.g. "[Image #1]"), an absolute filesystem path, or a `data:image/...;base64,...` URL (see the `image` parameter for the resolution order and details).

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `prompt` | `String` | Yes | `-` |  |
| `image` | `Vec<String>` | Yes | `-` |  |
| `aspect_ratio` | `String` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct ImageEditInput {
    #[schemars(
        description = "A text description of the desired edit or transformation. Describe what the output image should look like, referencing the input image(s)."
    )]
    pub prompt: String,

    #[schemars(
        description = "Reference image(s) to condition the edit on. Each is one reference, in priority order: (1) a user attachment — its placeholder token, e.g. \"[Image #1]\" (attachments have no path you can see, so never invent one); (2) an absolute filesystem path the user gave you; (3) a `data:image/...;base64,...` URL."
    )]
    pub image: Vec<String>,

    #[serde(default = "default_aspect_ratio")]
    #[schemars(
        description = "The aspect ratio of the output image. For single-image edits this is ignored — the output matches the input image's aspect ratio. For multi-image edits, defaults to 'auto'. Supported values: 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 2:1, 1:2, 19.5:9, 9:19.5, 20:9, 9:20, auto."
    )]
    pub aspect_ratio: String,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/image_edit/mod.rs`).
