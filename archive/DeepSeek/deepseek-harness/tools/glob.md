---
tool: glob
harness: deepseek-harness
source_path: packages/fs/tool-fs-search/src/glob.ts
evidence_paths:
  - packages/fs/tool-fs-search/src/glob.ts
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

# `glob`

## 1. Description（模型可见描述）

### tool-fs-search

Find files, not directories, whose paths match a glob pattern, including hidden and ignored files.

### Replay (advanced-toolchain-scoped)

Find files, not directories, whose paths match a glob pattern, including hidden and ignored files. Returns up to 100 paths in modification-time order; a larger result keeps the first paths and reports where the complete list was saved.

### Replay (fs-glob-sampling)

Find files, not directories, whose paths match a glob pattern, including hidden and ignored files. Returns up to 4 paths in modification-time order; a larger result is sampled across top-level entries and reports where the complete list was saved.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pattern` | `string` | Yes | `-` | Glob pattern to match file paths against (e.g. "**/*.ts", "src/**/*.test.js"). |
| `path` | `string` | No | `-` | Directory to search in. Defaults to the session workspace; a relative path resolves against it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      pattern: {
        type: 'string',
        required: true,
        description: 'Glob pattern to match file paths against (e.g. "**/*.ts", "src/**/*.test.js"). '
          + 'A pattern with no "/" matches the basename at any depth, so "*" and "*.ts" both search the whole tree; include a separator to anchor the depth.',
      },
      path: { type: 'string', description: 'Directory to search in. Defaults to the session workspace; a relative path resolves against it.' },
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
          root: { type: 'string', required: true },
          paths: { type: 'array', required: true, items: { type: 'string' } },
        },
      },
      render: (_args, value) => [{ type: 'text', text: renderGlobPaths(value.paths, caps, value.root) }],
      presentationMeta: (_args, value) => {
        const page = globCardPage(value.paths, caps, value.root)
        return globSearchMeta({ items: page.items, truncated: page.truncated, seen: value.paths.length }, caps.maxMetaBytes)
      },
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
