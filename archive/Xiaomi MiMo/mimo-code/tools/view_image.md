---
tool: view_image
harness: mimo-code
source_path: packages/cli/src/tool/view-image.ts
evidence_paths:
  - packages/cli/src/tool/view-image.ts
  - packages/cli/src/tool/view-image.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `view_image`

## 1. Description（模型可见描述）

View a local image file from the filesystem when visual inspection is needed. Use this for images already available on disk.

Usage:
- The `path` parameter identifies the image file to view.
- Supported image formats are JPEG, PNG, GIF, and WebP.
- The detail parameter defaults to `high`; use `original` to request the original image detail when the provider supports it.
- You may issue several view-image calls in one step for independent images.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` | Path to a local image file. |
| `detail` | `string` | No | `-` | Image detail level. Defaults to `high`; use `original` to preserve exact resolution. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  path: z.string().describe("Path to a local image file."),
  detail: z
    .enum(["high", "original"])
    .optional()
    .describe("Image detail level. Defaults to `high`; use `original` to preserve exact resolution."),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
