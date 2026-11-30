---
tool: snapshot_image_limits
harness: deepseek-harness
source_path: snapshots/session/pi-ai-image-limits/tool-schemas.expected.json
schema_origin: dsl
output_contract: unstructured-text
---

# `snapshot_image_limits`

## 1. Description（模型可见描述）

Report the source and request image sizes for the catalog and overridden routes.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {}
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Contract kind: `unstructured-text`

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/pi-ai-image-limits/tool-schemas.expected.json`.
