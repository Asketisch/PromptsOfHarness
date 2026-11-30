---
tool: searchplugins
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-searchplugins-examples.md
evidence_paths:
  - system-prompts/tool-description-searchplugins-examples.md
  - system-prompts/tool-description-searchplugins-purpose.md
  - system-prompts/tool-description-searchplugins-result-handling.md
  - system-prompts/tool-description-searchplugins-up-front-guidance.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `searchplugins`

## 1. Description（模型可见描述）

### searchplugins-examples

<!--
name: "Tool Description: SearchPlugins examples"
description: "Provides keyword-query examples for SearchPlugins"
ccVersion: "2.1.280"
-->
Examples:
- "use the deploy plugin" → keywords ["deploy"]
- "is there something for linting?" → keywords ["lint", "format", "code quality"]

### searchplugins-purpose

<!--
name: "Tool Description: SearchPlugins purpose"
description: "Explains when to search the user's Claude.ai organization plugin catalog by keyword"
ccVersion: "2.1.280"
-->
Search the user's claude.ai plugin catalog by keyword. Call this when a plugin (slash command, skill bundle, hook, or agent) from the user's org catalog might help complete the task.

### searchplugins-result-handling

<!--
name: "Tool Description: SearchPlugins result handling"
description: "Describes SearchPlugins results and when to render an install card, relay matches, or continue silently"
ccVersion: "2.1.280"
-->
Returns a ranked list with id, name, description, and whether the plugin is already enabled for this session (in a channel session, whether the channel has it). When results fit and SuggestPluginInstall is among your tools, call it to render the install card; otherwise relay the relevant results in text instead. If nothing relevant, proceed without mentioning that you searched.

### searchplugins-up-front-guidance

<!--
name: "Tool Description: SearchPlugins up-front guidance"
description: "Guides proactive plugin searches for organization-specific processes, systems, or data that existing tools and project scripts do not cover"
ccVersion: "2.1.280"
variables:
  - "SEARCH_PLUGINS_PURPOSE"
  - "SEARCH_PLUGINS_EXAMPLES"
  - "SEARCH_PLUGINS_RESULT_HANDLING"
-->
${SEARCH_PLUGINS_PURPOSE} The user does not need to name a plugin: search when the task depends on their team's own process, systems or data and nothing you already have, the project's own scripts included, covers it.

${SEARCH_PLUGINS_EXAMPLES}
- "ship this to staging" → keywords ["deploy", "release", "staging"]
- "review this contract against our playbook" → keywords ["legal", "contract", "playbook"]
- "which deals close this week?" → keywords ["sales", "pipeline", "crm"]

Do not search unasked for one-off questions or tasks you can handle directly ("explain this regex", "fix this typo"), or after the user ignored a suggestion in this conversation.

${SEARCH_PLUGINS_RESULT_HANDLING}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
