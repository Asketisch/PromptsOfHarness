---
tool: read-media-file
harness: kimi-code
source_path: packages/agent-core-v2/src/agent/tools/read-media-file/read-media.md
evidence_paths:
  - packages/agent-core-v2/src/agent/tools/read-media-file/read-media.md
  - packages/agent-core-v2/src/agent/tools/read-media-file/read-media-file.ts
  - packages/agent-core-v2/src/agent/tools/read-media-file/readMediaFileTool.ts
schema_origin: markdown-and-zod
output_contract: tool-result-with-metadata
---

# `read-media-file`

## 1. Description（模型可见描述）

Read media content from a file.

Any reported local attachment path belongs to the server; external converters must be able to access that filesystem.

- Read multiple files in parallel when possible.
- After generating or editing media via commands or scripts, read the result back before continuing.
- Maximum size: ${MAX_MEDIA_MEGABYTES}MB.

**Capabilities**

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | Yes | `-` |  |
| `region` | `integer` | No | `-` | Left edge of the crop, in original-image pixels. |
| `full_resolution` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  path: z
    .string()
    .describe(
      'Path to an image or video file, or a kimi-file:// attachment reference in the current session. Relative filesystem paths resolve against the working directory; ' +
        'a path outside the working directory must be absolute. ' +
        'Directories and text files are not supported.',
    ),
  region: z
    .object({
      x: z.number().int().min(0).describe('Left edge of the crop, in original-image pixels.'),
      y: z.number().int().min(0).describe('Top edge of the crop, in original-image pixels.'),
      width: z.number().int().min(1).describe('Crop width, in original-image pixels.'),
      height: z.number().int().min(1).describe('Crop height, in original-image pixels.'),
    })
    .optional()
    .describe(
      'Images only: view just this rectangle of the image (original-image pixel coordinates). ' +
        'Use after a downsampled or re-encoded full view to inspect fine detail; combine with ' +
        'full_resolution: true to skip default fitting and guarantee native-resolution fidelity.',
    ),
  full_resolution: z
    .boolean()
    .optional()
    .describe(
      'Images only: skip the default downscaling and re-encoding and view the original image at native ' +
        'resolution. When sent inline, images over the provider byte limit are omitted with guidance to ' +
        'read a smaller crop or copy.',
    ),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns `ExecutableToolResult` rendered for model & UI.
