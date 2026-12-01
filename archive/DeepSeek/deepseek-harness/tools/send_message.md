---
tool: send_message
harness: deepseek-harness
source_path: packages/subagent/tool-subagent-control/src/index.ts
evidence_paths:
  - packages/subagent/tool-subagent-control/src/index.ts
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
  - snapshots/session/team-session-mode/tool-schemas.expected.json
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

# `send_message`

## 1. Description（模型可见描述）

### tool-subagent-control

Send a message to an agent. A working agent receives it at its next step; an idle agent starts a new turn with it.

### Replay (advanced-toolchain-scoped)

Send a message to an agent. A working agent receives it at its next step; an idle agent starts a new turn with it. Returns delivery confirmation.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `agent` | `string` | Yes | `-` | The name of another agent in your subagent tree, as shown by list_agents. |
| `message` | `string` | Yes | `-` | The message to deliver to the agent. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      agent: {
        type: 'string',
        required: true,
        description: 'The name of another agent in your subagent tree, as shown by list_agents.',
      },
      message: {
        type: 'string',
        required: true,
        description: 'The message to deliver to the agent.',
      },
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
          messageId: { type: 'string', required: true },
        },
      },
      render: (args, _value) => [{
        type: 'text',
        text: `message delivered to agent ${args.agent}`,
      }],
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

- Included in initial session snapshot `snapshots/session/team-session-mode/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/team-targets/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/tencent-docs-plugin/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/terminal-panel-tools/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/text-turn/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/timeline-plan/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/web-fetch/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/workspace-dependencies/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/worktree/tool-schemas.expected.json`.
