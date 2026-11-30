---
tool: exit_worktree
harness: qwen-code
source_path: packages/core/src/tools/exit-worktree.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `exit_worktree`

## 1. Description（模型可见描述）

Exits a worktree previously created by ${ToolNames.ENTER_WORKTREE}.

## Behavior

- `action='keep'` — preserves the worktree directory and branch on disk so it can be revisited later. Use when work is in progress and the user might come back to it.
- `action='remove'` — deletes the worktree directory and branch. **Refuses to run** if the worktree contains uncommitted changes (tracked or untracked) unless `discard_changes: true` is set. Use when the work is committed (or intentionally being discarded).

## When to Use

Only invoke this tool when the user explicitly asks to leave or clean up a worktree (e.g. "exit the worktree", "remove that worktree", "we're done with the worktree"). Always pass the same `name` that was used with `${ToolNames.ENTER_WORKTREE}`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | Yes | `-` | Slug of the worktree to exit (must match the name used in enter_worktree). |
| `action` | `string` | Yes | `-` | "keep" preserves the worktree on disk; "remove" deletes it and its branch. |
| `discard_changes` | `boolean` | No | `-` | When action="remove", must be true to delete a worktree with uncommitted changes. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          name: {
            type: 'string',
            description:
              'Slug of the worktree to exit (must match the name used in enter_worktree).',
          },
          action: {
            type: 'string',
            enum: ['keep', 'remove'],
            description:
              '"keep" preserves the worktree on disk; "remove" deletes it and its branch.',
          },
          discard_changes: {
            type: 'boolean',
            description:
              'When action="remove", must be true to delete a worktree with uncommitted changes.',
          },
        },
        required: ['name', 'action'],
        additionalProperties: false,
        $schema: 'http://json-schema.org/draft-07/schema#',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
