---
tool: enable
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-enable-claude-app-browser-shared-description.md
evidence_paths:
  - system-prompts/tool-description-enable-claude-app-browser-shared-description.md
  - system-prompts/tool-description-enable-claude-app-browser.md
  - system-prompts/tool-description-enable-claude-in-chrome-shared-description.md
  - system-prompts/tool-description-enable-claude-in-chrome.md
  - system-prompts/tool-description-enable-computer-use-shared-description.md
  - system-prompts/tool-description-enable-computer-use.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `enable`

## 1. Description（模型可见描述）

### enable-claude-app-browser-shared-description

<!--
name: "Tool Description: Enable Claude app browser (shared description)"
description: "Feature-gated variant of the Claude app browser enable-tool description, used instead of the standard one when its rollout flag is on; also covers steps inside skills or user-requested tasks and notes that calling it adds the browser and on-computer file tools, possibly a turn later"
ccVersion: "2.1.288"
-->
Enable the browser built into the Claude desktop app on the user's computer for this conversation. If you already have tools whose names contain Claude_Browser__, use those directly instead of calling this. Otherwise call it once, before any other Claude app browser tool, when the user asks you to do something in the Claude app's own browser or on a website that needs their own sign-in, when a step in a skill or task the user asked you to carry out needs that browser or such a website, or when the user explicitly asks for that browser. If the tools it turns on, or the tools for files on that computer, are missing from your tool list, calling it is how they are added, possibly a turn later. Do not call it for questions you can answer from the conversation or with web search, or merely because a request mentions a website.

### enable-claude-app-browser

<!--
name: "Tool Description: Enable Claude app browser"
description: "Describes the tool that enables the Claude desktop app's built-in browser for the conversation, to call once before other Claude app browser tools when the user needs that browser or their own sign-in, and not when those tools are already present"
ccVersion: "2.1.284"
-->
Enable the browser built into the Claude desktop app on the user's computer for this conversation. If you already have tools whose names contain Claude_Browser__, use those directly instead of calling this. Otherwise call it once, before any other Claude app browser tool, when the user asks you to do something in the Claude app's own browser or on a website that needs their own sign-in, or explicitly asks for that browser. Do not call it for questions you can answer from the conversation or with web search, or merely because a request mentions a website.

### enable-claude-in-chrome-shared-description

<!--
name: "Tool Description: Enable Claude in Chrome (shared description)"
description: "Feature-gated variant of the Claude in Chrome enable-tool description, used instead of the standard one when its rollout flag is on; also covers steps inside skills or user-requested tasks and notes that calling it adds the Chrome and on-computer file tools, possibly a turn later"
ccVersion: "2.1.288"
-->
Enable Claude in Chrome, the Claude extension in the Chrome browser on the user's own computer, for this conversation. If you already have tools whose names contain claude-in-chrome__ or Claude_in_Chrome__, use those directly instead of calling this. Otherwise call it once, before any other Claude in Chrome tool, when the user asks you to do something in their browser or on a website that needs their own sign-in, when a step in a skill or task the user asked you to carry out needs their browser or such a website, or when the user explicitly asks for Claude in Chrome. If the tools it turns on, or the tools for files on that computer, are missing from your tool list, calling it is how they are added, possibly a turn later. Do not call it for questions you can answer from the conversation or with web search, or merely because a request mentions a website.

### enable-claude-in-chrome

<!--
name: "Tool Description: Enable Claude in Chrome"
description: "Describes the tool that enables the Claude in Chrome extension for the conversation, to call once before other Claude in Chrome tools when the user needs their own browser or sign-in, and not when those tools are already present"
ccVersion: "2.1.284"
-->
Enable Claude in Chrome, the Claude extension in the Chrome browser on the user's own computer, for this conversation. If you already have tools whose names contain claude-in-chrome__ or Claude_in_Chrome__, use those directly instead of calling this. Otherwise call it once, before any other Claude in Chrome tool, when the user asks you to do something in their browser or on a website that needs their own sign-in, or explicitly asks for Claude in Chrome. Do not call it for questions you can answer from the conversation or with web search, or merely because a request mentions a website.

### enable-computer-use-shared-description

<!--
name: "Tool Description: Enable computer use (shared description)"
description: "Feature-gated variant of the computer-use enable-tool description, used instead of the standard one when its rollout flag is on; also covers steps inside skills or user-requested tasks and notes that calling it adds the computer-use and on-computer file tools, possibly a turn later"
ccVersion: "2.1.288"
-->
Enable computer use on the user's own computer for this conversation, so you can see its screen and work in its applications (take screenshots, click, type, scroll, open apps). If you already have tools whose names start with mcp__remote-devices__computer_, use those directly instead of calling this. Otherwise call it once, before any other computer-use tool, when the user asks you to do something in an application on their computer, when a step in a skill or task the user asked you to carry out needs an application on their computer, or when the user explicitly asks you to use their computer or their screen. If the tools it turns on, or the tools for files on that computer, are missing from your tool list, calling it is how they are added, possibly a turn later. Do not call it for questions you can answer from the conversation or with web search, for work that only needs their web browser, or merely because a request mentions an application.

### enable-computer-use

<!--
name: "Tool Description: Enable computer use"
description: "Describes the tool that enables computer use on the user's own computer for the conversation, to call once before other computer-use tools when the user wants work done in their applications or screen, and not for browser-only work"
ccVersion: "2.1.284"
-->
Enable computer use on the user's own computer for this conversation, so you can see its screen and work in its applications (take screenshots, click, type, scroll, open apps). If you already have tools whose names start with mcp__remote-devices__computer_, use those directly instead of calling this. Otherwise call it once, before any other computer-use tool, when the user asks you to do something in an application on their computer, or explicitly asks you to use their computer or their screen. Do not call it for questions you can answer from the conversation or with web search, for work that only needs their web browser, or merely because a request mentions an application.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
