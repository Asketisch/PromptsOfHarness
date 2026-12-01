---
tool: enter_worktree
harness: qwen-code
source_path: packages/core/src/tools/enter-worktree.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `enter_worktree`

## 1. Description（模型可见描述）

Creates an isolated git worktree under the configured `worktree.root` directory (default `<projectRoot>/.qwen/worktrees/<slug>`) and returns its absolute path so subsequent file edits, shell commands, and other tools can operate inside it.

## When to Use

Only invoke this tool when the user **explicitly asks for a worktree** — e.g. "start a worktree", "use a worktree", "work in a worktree", "create a worktree".

## When NOT to Use

Do NOT call this tool when the user simply asks to fix a bug, implement a feature, create a branch, or check out code — those tasks belong to the regular working directory unless the user specifically mentions worktrees.

## Behavior

- Requires the current project to be a git repository.
- Creates a new branch `worktree-<slug>` based on the current branch.
- Returns the absolute `worktreePath`. From that point on, route every file path you create or edit through this directory; absolute paths are recommended.
- The worktree persists across the session until `exit_worktree` is invoked.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | No | `-` | Optional slug (letters, digits, dot, underscore, hyphen; max 64 chars). Auto-generated when omitted. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          name: {
            type: 'string',
            description:
              'Optional slug (letters, digits, dot, underscore, hyphen; max 64 chars). Auto-generated when omitted.',
          },
        },
        additionalProperties: false,
        $schema: 'http://json-schema.org/draft-07/schema#',
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
