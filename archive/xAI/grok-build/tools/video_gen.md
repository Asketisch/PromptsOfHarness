---
tool: video_gen
harness: grok-build
source_path: crates/codegen/xai-grok-tools/src/implementations/grok_build/video_gen/mod.rs
schema_origin: rust-schemars
output_contract: tool-result-with-metadata
---

# `video_gen`

## 1. Description（模型可见描述）

### grok_build

Generate a video from a single source image; returns the saved video's absolute path. When telling the user where it was saved, refer to it by its short session-relative path (e.g. `videos/1.mp4`) rather than the absolute path, so it renders as a clickable link that opens the video. Provide `image` for the image to animate and optionally a `prompt` to guide the animation. Use this tool when the user provides an image and wants it animated, turned into a video, or used as the first frame. Example: image_to_video(image="/Users/me/photo.jpg", prompt="gentle camera push-in with wind moving the hair", duration=6, resolution_name="480p")

### grok_build

Generate a video from reference images, preset voices, and/or pinned keyframes, guided by a required text prompt; returns the saved video's absolute path. When telling the user where it was saved, refer to it by its short session-relative path (e.g. `videos/1.mp4`) rather than the absolute path, so it renders as a clickable link that opens the video. Provide up to 14 `images` (style/content references: people, objects, clothing, settings — they appear re-rendered, not as literal frames) and/or up to 3 `voices` (preset voice identifiers the subjects speak in). To pin EXACT frames instead, set `first_frame` and/or `last_frame` (those images appear literally as the video's first/last frame; set both to interpolate, or the same image for a perfect loop) and/or `keyframes` (up to 4 `{image, timestamp_s}` anchors strictly inside the clip, snapped to a 1/3-second grid). At least one of `images`, `voices`, `first_frame`, `last_frame`, or `keyframes` is required. Tag references in the prompt as `<IMAGE_i>` and voices as `<AUDIO_0>`, ...; the index space follows the upload order `first_frame`, `images`, `keyframes`, `last_frame` — so with `first_frame` set, the first `images` entry is `<IMAGE_1>`, not `<IMAGE_0>`. Pinned frames never need prompt tags (their timing is explicit). Example: reference_to_video(prompt="The person from <IMAGE_1> walks toward the camera, speaking with the voice from <AUDIO_0>", first_frame="/Users/me/wide_shot.jpg", images=["/Users/me/person.jpg"], keyframes=[{"image": "/Users/me/closeup.jpg", "timestamp_s": 3.0}], last_frame="/Users/me/closeup.jpg", voices=["eve"], aspect_ratio="16:9", duration=6, resolution_name="480p")

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `prompt` | `Option<String>` | No | `-` |  |
| `image` | `String` | Yes | `-` |  |
| `duration` | `Option<u32>` | No | `-` |  |
| `resolution_name` | `String` | Yes | `-` |  |
| `image` | `String` | Yes | `-` |  |
| `timestamp_s` | `f32` | Yes | `-` |  |
| `prompt` | `String` | Yes | `-` |  |
| `images` | `Vec<String>` | Yes | `-` |  |
| `first_frame` | `Option<String>` | No | `-` |  |
| `last_frame` | `Option<String>` | No | `-` |  |
| `keyframes` | `Vec<VideoKeyframeInput>` | Yes | `-` |  |
| `voices` | `Vec<String>` | Yes | `-` |  |
| `aspect_ratio` | `String` | Yes | `-` |  |
| `duration` | `Option<u32>` | No | `-` |  |
| `resolution_name` | `String` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```rust
#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct ImageToVideoInput {
    #[serde(default)]
    #[schemars(
        description = "Optional prompt to guide the video generation model. If omitted, a natural animation applies automatically."
    )]
    pub prompt: Option<String>,

    #[schemars(
        description = "Source image to animate. Provide an absolute filesystem path, HTTPS URL, or `data:image/...;base64,...` URL."
    )]
    pub image: String,

    #[serde(
        default,
        deserialize_with = "duration_from_json",
        skip_serializing_if = "Option::is_none"
    )]
    #[schemars(
        description = "Duration of the video generation, either 6 or 10 seconds. Default to 6 unless the user requests longer."
    )]
    pub duration: Option<u32>,

    #[serde(default = "default_resolution_name")]
    #[schemars(
        description = "Resolution name of the video generation, only specify it when user asks for a specific resolution, either 480p or 720p. Defaults to 480p unless the user specifically requests for higher quality."
    )]
    pub resolution_name: String,
}

#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct VideoKeyframeInput {
    #[schemars(
        description = "Image that appears literally at `timestamp_s`. Absolute filesystem path, HTTPS URL, or `data:image/...;base64,...` URL."
    )]
    pub image: String,

    #[schemars(
        description = "Time in seconds at which the image appears, strictly inside the clip (0 < t < duration). Snapped server-side to the engine's 1/3-second keyframe grid; two anchors closer than 1/3 s are rejected."
    )]
    pub timestamp_s: f32,
}

#[derive(Debug, Clone, serde::Serialize, serde::Deserialize, schemars::JsonSchema)]
pub struct ReferenceToVideoInput {
    #[schemars(
        description = "Prompt to guide the video generation model. Describe the desired video."
    )]
    pub prompt: String,

    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    #[schemars(
        description = "Reference images, up to 14 entries; the images are used as style/content references for the generated video (people, objects, clothing, settings). Each entry may be an absolute filesystem path, HTTPS URL, or `data:image/...;base64,...` URL. Reference them in the prompt as `<IMAGE_0>`, `<IMAGE_1>`, ... May be empty when `voices`, `first_frame`, `last_frame`, or `keyframes` is provided."
    )]
    pub images: Vec<String>,

    #[serde(default, skip_serializing_if = "Option::is_none")]
    #[schemars(
        description = "Optional image pinned as the video's exact FIRST frame — it appears literally at the start (unlike `images`, which condition the video and appear re-rendered). Absolute filesystem path, HTTPS URL, or `data:image/...;base64,...` URL. Combine with `last_frame` to interpolate between two exact frames."
    )]
    pub first_frame: Option<String>,

    #[serde(default, skip_serializing_if = "Option::is_none")]
    #[schemars(
        description = "Optional image pinned as the video's exact LAST frame — the clip ends arriving on it. Same formats as `first_frame`. Set `first_frame` and `last_frame` to the same image for a perfect loop."
    )]
    pub last_frame: Option<String>,

    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    #[schemars(
        description = "Mid-video keyframe anchors, up to 4 entries; each pins an image to appear literally at a timestamp strictly inside the clip (use `first_frame` / `last_frame` for the endpoints). Timestamps snap to the engine's 1/3-second grid, so anchors closer than 1/3 s to each other are rejected."
    )]
    pub keyframes: Vec<VideoKeyframeInput>,

    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    #[schemars(
        description = "Optional preset voices the subject(s) speak in, up to 3 entries, each a voice identifier from the built-in roster (e.g. \"ara\", \"eve\", \"leo\", \"rex\"; same voices as the xAI text-to-speech API; an unknown identifier fails with the list of available voices). Reference them in the prompt as `<AUDIO_0>`, `<AUDIO_1>`, `<AUDIO_2>`. Usable alongside `images` or on their own."
    )]
    pub voices: Vec<String>,

    #[schemars(
        description = "Aspect ratio of the generated video, decide it based on the user's request. 1:1 for square (icons, profiles), 16:9 for wide (landscapes, cinematic), 9:16 for tall (phone wallpapers, stories), 4:3 or 3:2 for horizontal photos, 3:4 or 2:3 for vertical (portraits, posters)."
    )]
    pub aspect_ratio: String,

    #[serde(
        default,
        deserialize_with = "duration_from_json",
        skip_serializing_if = "Option::is_none"
    )]
    #[schemars(description = "Duration of the video in seconds, between 1 and 15. Defaults to 6.")]
    pub duration: Option<u32>,

    #[serde(default = "default_resolution_name")]
    #[schemars(
        description = "Resolution name of the video generation, only specify it when user asks for a specific resolution, either 480p or 720p. Defaults to 480p."
    )]
    pub resolution_name: String,
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns structured `ToolOutput` text/metadata.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Toolset implementation variant: `grok_build` (`crates/codegen/xai-grok-tools/src/implementations/grok_build/video_gen/mod.rs`).
