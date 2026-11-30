---
tool: dc_write
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `dc_write`

## 1. Description（模型可见描述）

Write (or wholly rewrite) a Design Component. The template streams into the live preview as you write it; the logic applies on completion. For small changes to an existing DC prefer dc_html_str_replace / dc_js_str_replace.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `a_filename` | `string` | Yes | `-` | Project-relative path ending in .dc.html, e.g. "Dashboard.dc.html". |
| `b_dc_html` | `string` | Yes | `-` | The template (the markup between <x-dc> and </x-dc>). No <x-dc> tags, document wrapper, or <script> blocks. |
| `c_dc_js` | `string` | Yes | `-` | The logic class source (`class Component extends DCLogic { … }`), no <script> tag. "" for template-only DCs. |
| `d_props_json` | `string` | No | `-` | Optional data-props JSON: {"$preview":{…}, "<propName>":{editor,default,tsType,…}}. Omit for full-page DCs with no props. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "dc_write",
  "parameters": {
    "properties": {
      "a_filename": {
        "description": "Project-relative path ending in .dc.html, e.g. "Dashboard.dc.html".",
        "type": "string"
      },
      "b_dc_html": {
        "description": "The template (the markup between <x-dc> and </x-dc>). No <x-dc> tags, document wrapper, or <script> blocks.",
        "type": "string"
      },
      "c_dc_js": {
        "description": "The logic class source (`class Component extends DCLogic { … }`), no <script> tag. "" for template-only DCs.",
        "type": "string"
      },
      "d_props_json": {
        "description": "Optional data-props JSON: {"$preview":{…}, "<propName>":{editor,default,tsType,…}}. Omit for full-page DCs with no props.",
        "type": "string"
      }
    },
    "required": [
      "a_filename",
      "b_dc_html",
      "c_dc_js"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
