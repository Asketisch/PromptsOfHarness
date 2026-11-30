---
tool: dc_set_props
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `dc_set_props`

## 1. Description（模型可见描述）

Set a Design Component's data-props JSON (the Tweaks metadata on its `<script data-dc-script>` tag). Use this to add, change, or remove tweakable props on an existing DC.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `a_filename` | `string` | Yes | `-` | Path of the .dc.html to edit. |
| `b_props_json` | `string` | Yes | `-` | The full data-props JSON ({"$preview":{…}, "<propName>":{editor,default,tsType,…}}). Replaces the existing value; "" clears it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "dc_set_props",
  "parameters": {
    "properties": {
      "a_filename": {
        "description": "Path of the .dc.html to edit.",
        "type": "string"
      },
      "b_props_json": {
        "description": "The full data-props JSON ({"$preview":{…}, "<propName>":{editor,default,tsType,…}}). Replaces the existing value; "" clears it.",
        "type": "string"
      }
    },
    "required": [
      "a_filename",
      "b_props_json"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
