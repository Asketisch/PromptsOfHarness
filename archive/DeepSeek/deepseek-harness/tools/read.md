---
tool: read
harness: deepseek-harness
source_path: packages/fs/tool-fs/src/read.ts
evidence_paths:
  - packages/fs/tool-fs/src/read.ts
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

# `read`

## 1. Description（模型可见描述）

Read a UTF-8 text file and return line-numbered content.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | Path to read, resolved by the filesystem backend. |
| `offset` | `number` | No | `-` | 1-based first line to return. Defaults to 1. |
| `limit` | `number` | No | `-` | Maximum number of lines to return. Defaults to ${caps.limit}. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      file_path: { type: 'string', required: true, description: 'Path to read, resolved by the filesystem backend.' },
      offset: { type: 'number', description: '1-based first line to return. Defaults to 1.' },
      limit: { type: 'number', description: `Maximum number of lines to return. Defaults to ${caps.limit}.` },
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
          offset: { type: 'integer', required: true },
          lines: {
            type: 'array',
            required: true,
            items: {
              type: 'object',
              additionalProperties: false,
              properties: {
                number: { type: 'integer', required: true },
                text: { type: 'string', required: true },
              },
            },
          },
          totalLines: { type: 'integer', required: true },
        },
      },
      render: (args, value) => {
        const input = parseReadArgs(args, caps.limit)
        const endLine = value.lines.at(-1)?.number ?? Math.max(0, value.offset - 1)
        const truncatedByBytes = value.lines.length < input.limit && endLine < value.totalLines
        return [{
          type: 'text',
          text: formatReadOutput(value.path, {
            offset: value.offset,
            lines: value.lines,
            totalLines: value.totalLines,
            ...truncatedByBytes ? { truncatedByBytes: true } : {},
          }),
        }]
      },
      // Project the structured window into persisted `meta` so a UI's read card
      // survives replay: the raw canonical output object is not on the wire, only
      // the model-facing text, from which the line/lang data cannot be recovered.
      presentationMeta: (_args, value) => {
        const lang = langFromPath(value.path)
        return {
          path: value.path,
          offset: value.offset,
          lines: value.lines.map(({ number, text }) => ({ number, text })),
          totalLines: value.totalLines,
          ...lang === undefined ? {} : { lang },
        }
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
