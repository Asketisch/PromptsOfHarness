---
tool: list_plugin_accounts
harness: antigravity
source_path: Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-ide
---

# `list_plugin_accounts`

## 1. Description（模型可见描述）

List the accounts the user has connected for installed plugins: each plugin's auth providers, their sign-in status, the identity signed in as, and the CLIs they power. Use this to check whether the user is signed in before running a plugin CLI, and to tell the user exactly which provider to reconnect in the Plugins Manager when authentication fails. When a provider has multiple accounts connected, select one for a sandboxed CLI command by prefixing the command with AGY_ACCOUNT=`<account>` (an account name from this tool's output); without the prefix, the default account is used. Accounts may carry a user-chosen label such as "personal" or "work"; when the user refers to an account by its label, pass that account's name (not the label) as AGY_ACCOUNT.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "list_plugin_accounts",
  "parameters": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {},
    "additionalProperties": false,
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
