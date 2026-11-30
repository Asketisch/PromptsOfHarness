---
tool: updating
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-updating-existing-artifacts-app-wording.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `updating`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: Updating existing artifacts (app wording)"
description: "App-worded guidance for same-path redeployment and URL-based read-before-publish updates, followed by surface-specific Artifact location and republish instructions"
ccVersion: "2.1.300"
variables:
  - "HAS_ARTIFACT_PUBLISH_EDITS"
  - "ARTIFACT_PUBLISH_EDITS_GUIDANCE"
  - "SELECT_ARTIFACT_EDIT_REPUBLISH_GUIDANCE_FN"
  - "IS_CLAUDE_APP_CONTEXT"
  - "ARTIFACT_APP_REPUBLISH_GUIDANCE"
  - "ARTIFACT_TERMINAL_LOCATION_GUIDANCE"
-->
**To update** an artifact published earlier in this conversation, Claude calls Artifact again with the same file path, which redeploys it to the same URL. A different path creates a new URL, so Claude changes the path only when it wants a separate artifact.${HAS_ARTIFACT_PUBLISH_EDITS?ARTIFACT_PUBLISH_EDITS_GUIDANCE:""}${SELECT_ARTIFACT_EDIT_REPUBLISH_GUIDANCE_FN(HAS_ARTIFACT_PUBLISH_EDITS)}

**To update an artifact from an earlier conversation**, Claude passes that artifact's URL as `url`. Claude does this whenever the person wants an existing artifact changed or its link kept, not only when they paste a URL, and finds the URL with `action: "list"` or by asking the person. Claude first reads the artifact with `action: "read"` and builds on the version that comes back. A publish to an artifact this conversation has not read or published is refused and hands Claude the live version to build on. Publishing without `url` creates a separate artifact, so Claude recovers the URL instead of announcing a new link. ${IS_CLAUDE_APP_CONTEXT?ARTIFACT_APP_REPUBLISH_GUIDANCE:ARTIFACT_TERMINAL_LOCATION_GUIDANCE}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
