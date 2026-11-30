---
tool: webfetch
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-webfetch-concise.md
evidence_paths:
  - system-prompts/tool-description-webfetch-concise.md
  - system-prompts/tool-description-webfetch-private-url-warning.md
  - system-prompts/tool-description-webfetch.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `webfetch`

## 1. Description（模型可见描述）

### webfetch-concise

<!--
name: "Tool Description: WebFetch (concise)"
description: "Concise tool description for WebFetch covering URL fetching, private URL limitations, redirects, and caching"
ccVersion: "2.1.329"
variables:
  - "WEBFETCH_OBSERVABLE_ACTION_NOTE"
  - "FORMAT_CONCISE_ARTIFACT_LINK_NOTE_FN"
  - "ARTIFACT_LINK_HANDLING_MODE"
  - "GET_WEBFETCH_MCP_TOOL_CONFIG_FN"
  - "WEBFETCH_CACHE_TTL_FN"
-->
${WEBFETCH_OBSERVABLE_ACTION_NOTE}Fetches a URL, converts the page to markdown, and answers `prompt` against it using a small fast model.

- Fails on authenticated/private URLs — use an authenticated MCP tool or `gh` for those instead.${FORMAT_CONCISE_ARTIFACT_LINK_NOTE_FN(ARTIFACT_LINK_HANDLING_MODE)}
- Fails on localhost and other hostnames without a dot${GET_WEBFETCH_MCP_TOOL_CONFIG_FN()?"":"; for a local server, use curl via Bash"}.
- HTTP is upgraded to HTTPS. Cross-host redirects are returned to you rather than followed; call again with the redirect URL.
- Responses are cached for ${WEBFETCH_CACHE_TTL_FN()} per URL.

### webfetch-private-url-warning

<!--
name: "Tool Description: WebFetch private URL warning"
description: "Warns that WebFetch fails for authenticated or private URLs and includes the standard WebFetch usage notes"
ccVersion: "2.1.299"
variables:
  - "WEBFETCH_OBSERVABLE_ACTION_NOTE"
  - "FORMAT_ARTIFACT_LINK_NOTE_FN"
  - "ARTIFACT_LINK_HANDLING_MODE"
  - "WEBFETCH_TOOL_DESCRIPTION_BLOCK_FN"
-->
${WEBFETCH_OBSERVABLE_ACTION_NOTE}IMPORTANT: WebFetch WILL FAIL for authenticated or private URLs. Before using this tool, check if the URL points to an authenticated service (e.g. Google Docs, Confluence, Jira, GitHub). If so, look for a specialized MCP tool that provides authenticated access.
${FORMAT_ARTIFACT_LINK_NOTE_FN(ARTIFACT_LINK_HANDLING_MODE)}${WEBFETCH_TOOL_DESCRIPTION_BLOCK_FN()}

### webfetch

<!--
name: "Tool Description: WebFetch"
description: "Tool description for web fetch functionality"
ccVersion: "2.1.329"
variables:
  - "GET_WEBFETCH_MCP_TOOL_CONFIG_FN"
  - "WEBFETCH_CACHE_TTL_FN"
-->

- Fetches content from a specified URL and processes it using an AI model
- Takes a URL and a prompt as input
- Fetches the URL content, converts HTML to markdown
- Processes the content with the prompt using a small, fast model
- Returns the model's response about the content
- Use this tool when you need to retrieve and analyze web content

Usage notes:
${GET_WEBFETCH_MCP_TOOL_CONFIG_FN()?"":`  - IMPORTANT: If an MCP-provided web fetch tool is available, prefer using that tool instead of this one, as it may have fewer restrictions.
`}  - The URL must be a fully-formed valid URL
  - HTTP URLs will be automatically upgraded to HTTPS
  - localhost and other hostnames without a dot are not supported${GET_WEBFETCH_MCP_TOOL_CONFIG_FN()?"":"; for a local server, use curl via Bash"}
  - The prompt should describe what information you want to extract from the page
  - This tool is read-only and does not modify any files
  - Results may be summarized if the content is very large
  - Includes a self-cleaning cache (entries expire after ${WEBFETCH_CACHE_TTL_FN()}) for faster responses when repeatedly accessing the same URL
  - When a URL redirects to a different host, the tool will inform you and provide the redirect URL in a special format. You should then make a new WebFetch request with the redirect URL to fetch the content.
  - For GitHub URLs, prefer using the gh CLI via Bash instead (e.g., gh pr view, gh issue view, gh api).

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
