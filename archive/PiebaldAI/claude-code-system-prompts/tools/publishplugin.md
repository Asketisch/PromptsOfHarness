---
tool: publishplugin
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-publishplugin-file-listing-and-consent-flow.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `publishplugin`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: PublishPlugin file listing and consent flow"
description: "Explains that PublishPlugin lists the plugin's own files, shows the person the folder, organization, count, size and file names, sends nothing before their yes in any permission mode, and writes a manifest first for folders without one"
ccVersion: "2.1.292"
-->
The tool lists the plugin's own files (what `.gitignore` names, secrets, links, `.git` and installed packages stay on the machine), shows the person the folder, the organization, the count and size and the files by name (past twenty, the rest counted), and asks them. Nothing is sent before their yes, in any permission mode; where nobody can be asked, the tool refuses. For a folder with no manifest it writes one first (a name from the folder, version 0.1.0, your `description`), shown in full in the same question.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
