---
tool: read_image
harness: deepseek-harness
source_path: packages/fs/tool-fs/src/read-image.ts
evidence_paths:
  - packages/fs/tool-fs/src/read-image.ts
  - snapshots/session/advanced-toolchain-scoped/tool-schemas.expected.json
  - snapshots/session/advanced-toolchain/tool-schemas.expected.json
  - snapshots/session/agent-instructions/tool-schemas.expected.json
  - snapshots/session/apply-patch-update/tool-schemas.expected.json
  - snapshots/session/browser-use-chrome-devtools-mcp/tool-schemas.expected.json
  - snapshots/session/browser-use-playwright-mcp/tool-schemas.expected.json
  - snapshots/session/browser-use-stagehand-native/tool-schemas.expected.json
  - snapshots/session/compaction-recovery/tool-schemas.expected.json
  - snapshots/session/complete-prompt-in-history/tool-schemas.expected.json
  - snapshots/session/computer-use-cua-driver-mcp/tool-schemas.expected.json
  - snapshots/session/computer-use-cua-driver-native/tool-schemas.expected.json
  - snapshots/session/cordis-inspect-jsdoc/tool-schemas.expected.json
  - snapshots/session/cua-native/tool-schemas.expected.json
  - snapshots/session/cua-run-code-scoped/tool-schemas.expected.json
  - snapshots/session/cua-run-code/tool-schemas.expected.json
  - snapshots/session/dynamic-tool-updates/tool-schemas.expected.json
  - snapshots/session/fs-glob-sampling/tool-schemas.expected.json
  - snapshots/session/linear-plugin/tool-schemas.expected.json
  - snapshots/session/lsp-definition/tool-schemas.expected.json
  - snapshots/session/mcp-oauth-error/tool-schemas.expected.json
  - snapshots/session/mcp-resources/tool-schemas.expected.json
  - snapshots/session/mcp-template-error/tool-schemas.expected.json
  - snapshots/session/mcp-tool-loading/tool-schemas.expected.json
  - snapshots/session/model-switch-overflow-recovery/tool-schemas.expected.json
  - snapshots/session/multimodal-spill-ends/tool-schemas.expected.json
  - snapshots/session/notion-plugin/tool-schemas.expected.json
  - snapshots/session/office-progressive-native/tool-schemas.expected.json
  - snapshots/session/office-skills/tool-schemas.expected.json
  - snapshots/session/persistent-pwsh-tool-turn/tool-schemas.expected.json
  - snapshots/session/pi-ai-image-limits/tool-schemas.expected.json
  - snapshots/session/plugin-manager-mcp/tool-schemas.expected.json
  - snapshots/session/plugin-manager/tool-schemas.expected.json
  - snapshots/session/product-subagent-both/tool-schemas.expected.json
  - snapshots/session/product-subagent-codex/tool-schemas.expected.json
  - snapshots/session/product-subagent-oar/tool-schemas.expected.json
  - snapshots/session/product-subagent-result-diagnostic/tool-schemas.expected.json
  - snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json
  - snapshots/session/pwsh-tool-turn/tool-schemas.expected.json
  - snapshots/session/ralph-loop/tool-schemas.expected.json
  - snapshots/session/session-list-tools/tool-schemas.expected.json
  - snapshots/session/session-query-spill/tool-schemas.expected.json
  - snapshots/session/source-task-input/tool-schemas.expected.json
  - snapshots/session/subagent-acp-diagnostic/tool-schemas.expected.json
  - snapshots/session/subagent-agent-preset/tool-schemas.expected.json
  - snapshots/session/subagent-child-question-rejection/tool-schemas.expected.json
  - snapshots/session/subagent-structured-parent/tool-schemas.expected.json
  - snapshots/session/team-targets/tool-schemas.expected.json
  - snapshots/session/tencent-docs-plugin/tool-schemas.expected.json
  - snapshots/session/terminal-panel-tools/tool-schemas.expected.json
  - snapshots/session/text-turn/tool-schemas.expected.json
  - snapshots/session/timeline-plan/tool-schemas.expected.json
  - snapshots/session/web-fetch/tool-schemas.expected.json
  - snapshots/session/workspace-dependencies/tool-schemas.expected.json
  - snapshots/session/worktree/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `read_image`

## 1. Description（模型可见描述）

### tool-fs

Read a PNG/JPEG/WebP/GIF file and return the image itself.

### Replay (advanced-toolchain-scoped)

Read a PNG/JPEG/WebP/GIF file and return the image itself. Large images are downscaled automatically; do not install image libraries or create thumbnails to inspect an image.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | Path to the image file, resolved by the filesystem backend. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      file_path: { type: 'string', required: true, description: 'Path to the image file, resolved by the filesystem backend.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: {
        type: 'object',
        additionalProperties: false,
        properties: {
          path: { type: 'string', required: true, description: 'Canonical absolute path in the filesystem execution world.' },
          image: IMAGE_VALUE_SCHEMA,
        },
      },
      render: (_args, value) => imageReadContent(value),
      // Persist the resolved path only. The attachment reference is NOT copied
      // here: the settled `content` already carries the image block with the
      // complete reference, so a second copy would keep two records of one fact —
      // and a `tools/post-execute` hook that legitimately replaces the content
      // would leave the stale copy behind, showing an image the result no longer
      // returns. The path needs its own structured record because the content
      // carries it only as model-facing envelope text, which the client does not
      // parse.
      presentationMeta: (_args, value) => ({ path: value.path }),
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/advanced-toolchain-scoped/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/advanced-toolchain/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/agent-instructions/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/apply-patch-update/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/browser-use-chrome-devtools-mcp/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/browser-use-playwright-mcp/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/browser-use-stagehand-native/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/compaction-recovery/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/complete-prompt-in-history/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/computer-use-cua-driver-mcp/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/computer-use-cua-driver-native/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/cordis-inspect-jsdoc/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/cua-native/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/cua-run-code-scoped/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/cua-run-code/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/dynamic-tool-updates/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/fs-glob-sampling/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/linear-plugin/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/lsp-definition/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/mcp-oauth-error/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/mcp-resources/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/mcp-template-error/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/mcp-tool-loading/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/model-switch-overflow-recovery/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/multimodal-spill-ends/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/notion-plugin/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/office-progressive-native/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/office-skills/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/persistent-pwsh-tool-turn/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/pi-ai-image-limits/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/plugin-manager-mcp/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/plugin-manager/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/product-subagent-both/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/product-subagent-codex/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/product-subagent-oar/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/product-subagent-result-diagnostic/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/pty-tools-sandbox-backend/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/pwsh-tool-turn/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/ralph-loop/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/session-list-tools/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/session-query-spill/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/source-task-input/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/subagent-acp-diagnostic/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/subagent-agent-preset/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/subagent-child-question-rejection/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/subagent-structured-parent/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/tencent-docs-plugin/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/text-turn/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/web-fetch/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/workspace-dependencies/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/worktree/tool-schemas.expected.json`.
