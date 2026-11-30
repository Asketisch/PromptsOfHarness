---
tool: node_repl
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/node-repl.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/node-repl.ts
  - apps/zcode-cli/packages/contracts/src/tools/node-repl.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `node_repl`

## 1. Description（模型可见描述）

*(No static literal description extracted; see upstream source.)*

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `title` | `string` | Yes | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    ...JsInputBaseShape,
    title: JsUserTitleSchema,
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const JsOutputSchema = z
  .object({
    result: z.string().optional(),
    logs: z.string(),
    error: z
      .object({
        name: z.string(),
        message: z.string(),
        stack: z.string().optional(),
      })
      .optional(),
    // nodeRepl.emitImage 收集的图片（如 tab.screenshot 的截图）；formatModelContent 会转成 image 内容块给模型。
    images: z.array(z.object({ base64: z.string(), mimeType: z.string() }).strict()).optional(),
    // 模型显式 tab.screenshot() 原始 PNG 的 session artifact 绝对路径。
    browserScreenshotPaths: z.array(z.string()).optional(),
    responseMeta: z.record(z.string(), z.unknown()).optional(),
  })
  .strict();
```

</details>
