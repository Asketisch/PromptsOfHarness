---
tool: pwsh
harness: deepseek-harness
source_path: packages/shell/tool-pwsh-persistent/src/index.ts
evidence_paths:
  - packages/shell/tool-pwsh-persistent/src/index.ts
  - packages/shell/tool-pwsh/src/index.ts
  - snapshots/session/persistent-pwsh-tool-turn/tool-schemas.expected.json
  - snapshots/session/pwsh-tool-turn/tool-schemas.expected.json
schema_origin: dsl
output_contract: structured-and-rendered
---

# `pwsh`

## 1. Description（模型可见描述）

### tool-pwsh-persistent

The PowerShell command to run. Relative path is preferred in the command.

### tool-pwsh

Clear, concise description of what this command does in active voice,

### Replay (persistent-pwsh-tool-turn)

Run commands in a persistent PowerShell shell. State, including the current directory and exported environment variables, persists across calls for this agent.

### Replay (pwsh-tool-turn)

Execute a PowerShell command (`pwsh -Command`) and return its stdout/stderr. Each call runs in a fresh pwsh process; pass `workdir` instead of using `cd`. Paths use native Windows form (`C:\...`); read environment variables with `$env:NAME`. Managed `$env:DSH_*` variables expose current harness environment facts. Long output is truncated to its tail; the full output is saved to a file whose path is reported when available. On Windows a force-killed command settles as `[exit code: 1]` without a signal marker — treat it as an interruption, not a command failure. Provide `description` before `command` in the arguments. Before any delete or move, verify that the resolved absolute target path is the intended one; never run it against a computed path you have not checked. Do not assign to automatic variables such as `$HOME`; variable names are case-insensitive, so `$home` is the same read-only variable. Commands may run under a file sandbox; a blocked file operation is reported as `[sandbox: file access denied under <mode> mode]`, a policy denial: do not retry another way. Under the Windows sandbox, read-only pwsh runs in PowerShell ConstrainedLanguage mode, while workspace-write stays in FullLanguage unless host policy says otherwise. In read-only, prefer cmdlets and core types (`[string]`, `[datetime]`, `[regex]`, `[guid]`); .NET static calls (`[System.IO.*]::`, `[math]::`), `Add-Type`, COM objects, and reflection fail with "only core types" errors. `-f` formatting, property access, and core cmdlets work. In both confined modes, programs cannot open named pipes, so a command that captures another program's output through piped stdio (Node.js `child_process.spawn`/`exec` with the default `stdio: 'pipe'`) fails with EPERM, while `stdio: 'inherit'` and `stdio: 'ignore'` spawns work and PowerShell's own pipelines are unaffected. That EPERM is the documented boundary: do not retry the command another way — escalate the exact command once or restructure it to avoid capturing output.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The PowerShell command to run. Relative path is preferred in the command. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
      command: {
        type: 'string',
        required: true,
        description: 'The PowerShell command to run. Relative path is preferred in the command.',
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
      schema: { type: 'string' },
      render: (_args, value) => [{ type: 'text', text: value }],
    }
```

</details>

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

Section `tool:pwsh` (`packages/shell/tool-pwsh/src/index.ts`):

Non-zero exits are reported as `[exit code: N]` markers; investigate failures before moving on.

- Included in initial session snapshot `snapshots/session/persistent-pwsh-tool-turn/tool-schemas.expected.json`.

- Included in initial session snapshot `snapshots/session/pwsh-tool-turn/tool-schemas.expected.json`.
