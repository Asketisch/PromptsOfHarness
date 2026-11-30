---
tool: cowork
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-cowork-onboarding-role-picker.md
evidence_paths:
  - system-prompts/tool-description-cowork-onboarding-role-picker.md
  - system-prompts/tool-description-cowork-plugin-creation.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `cowork`

## 1. Description（模型可见描述）

### cowork-onboarding-role-picker

<!--
name: "Tool Description: Cowork onboarding role picker"
description: "Describes the Cowork onboarding role-picker tool that returns a selected or typed role and should only be used while setting up Cowork for the user's job function"
ccVersion: "2.1.172"
-->
Render a clickable role-picker chip row during Cowork onboarding. Call this when asking the user what kind of work they do so they can pick their role and get a matching plugin installed. The role list is hardcoded in the frontend — call with no args.

The call blocks until the user responds. Three resolution paths all land in the tool result: chip click or free-form typed answer → {"role": "Legal"} or {"role": "paralegal"}; X button → {"dismissed": true}. An empty object {} means the user approved without picking a role — treat it like a dismissal. Free-form roles may not match the chip list — search the marketplace with whatever string you get.

Do NOT call this in normal conversation. Only call this when explicitly helping the user set up Cowork for their role/job function.

### cowork-plugin-creation

<!--
name: "Tool Description: Cowork plugin creation"
description: "Describes the command for creating or customizing Cowork plugins for an organization"
ccVersion: "2.1.173"
-->
Create a new Cowork plugin from scratch, or customize an installed plugin for a specific organization. Use when: customize plugin, set up plugin, configure plugin, tailor plugin, adjust plugin settings, customize plugin connectors, customize plugin skill, tweak plugin, modify plugin configuration, create a plugin, build a plugin, make a new plugin, develop a plugin, scaffold a plugin.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
