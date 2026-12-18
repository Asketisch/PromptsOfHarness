---
tool: enter_worktree
harness: deepseek-harness
source_path: packages/experimental/tool-worktree/src/index.ts
evidence_paths:
  - packages/experimental/tool-worktree/src/index.ts
  - snapshots/session/worktree-change-host/tool-schemas.expected.json
  - snapshots/session/worktree/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `enter_worktree`

## 1. Description（模型可见描述）

Change this session's working directory to a Git worktree of the checkout it is in. An existing worktree named name is entered as it is. Otherwise a new branch and worktree are created from a local commit, branch, or tag, and uncommitted files stay in the source checkout. exit_worktree returns to the source checkout.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `name` | `string` | No | `-` | Worktree to enter, also the branch name and checkout directory of a new one: a few lowercase words joined by hyphens that describe the task, such as fix-login-retry. Omit to create a worktree with a generated name. |
| `from` | `string` | No | `-` | Local commit, branch, or tag a new worktree starts from. Defaults to HEAD; no fetch is performed. Fails when the worktree already exists. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      name: { type: 'string', description: 'Worktree to enter, also the branch name and checkout directory of a new one: a few lowercase words joined by hyphens that describe the task, such as fix-login-retry. Omit to create a worktree with a generated name.' },
      from: { type: 'string', description: 'Local commit, branch, or tag a new worktree starts from. Defaults to HEAD; no fetch is performed. Fails when the worktree already exists.' },
    }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Explicit `defineTool({ output: { schema, render } })` contract with typed schema and model renderer.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
{
      schema: ENTERED_SCHEMA,
      render: (_args, value) => [{ type: 'text', text: JSON.stringify(value) }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Included in initial session snapshot `snapshots/session/worktree-change-host/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/worktree/tool-schemas.expected.json`.
