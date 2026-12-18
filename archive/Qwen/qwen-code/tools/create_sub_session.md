---
tool: create_sub_session
harness: qwen-code
source_path: packages/core/src/tools/create-sub-session.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `create_sub_session`

## 1. Description（模型可见描述）

Run a prompt in a separate sub-session. Omit `sessionId` to create ' +
        'a fresh session with its own context and transcript. Give a new ' +
        'sub-session a self-contained prompt.

' +
        'ONLY available when running under `qwen serve` (daemon mode); it is ' +
        'not declared at all in plain interactive or headless sessions.

' +
        '## Completion modes
' +
        '- `first-turn` (default): waits for the turn started by this prompt ' +
        'and returns its result.
' +
        '- `sent`: returns without waiting for the result. A follow-up ' +
        'returns once queued. When the sub-session runs in another workspace, or ' +
        'when you follow one up, you are told when it finishes, with its ' +
        'result. That result comes back on its own, so do not ask the ' +
        'sub-session to report back (for example with send_message).

' +
        '## Workspace and isolation
' +
        'Omit `workspace` to inherit the current workspace. Use `isolation: "worktree"` for parallel edits, not another workspace. Only select another workspace at the user’s explicit request.
' +
        'Set `workspace` to run the sub-session in another workspace ' +
        "registered with this daemon, with that workspace's own instructions, " +
        'skills and settings. A selector for the current workspace follows ' +
        'the ordinary permission flow; explicitly named workspaces stay ' +
        'blocked in Plan mode. Cross-workspace calls need one-time ' +
        'approval in default/auto-edit, use the classifier in auto, and are ' +
        'auto-approved in yolo; deny and explicit ask rules still apply. ' +
        'Both workspaces must be trusted; an unknown name is refused with ' +
        'the list of workspaces you can use.' +
        '

' +
        '## Stacked worktrees
' +
        'With `isolation: "worktree"`, set `baseSessionId` to stack on another ' +
        "session in this workspace: the new checkout starts at that session's " +
        'committed HEAD (never its uncommitted edits) and records its branch ' +
        'as the base, so the change overview shows only the new work. Or set ' +
        '`baseRef` to start from an existing branch, tag or commit. The two ' +
        'are mutually exclusive, and an unresolvable base is refused rather ' +
        'than silently falling back to the parent HEAD.
' +
        '`dependsOnSessionIds` records read-only stack metadata for the ' +
        'session list; `baseSessionId` is merged into it. It does not order ' +
        'or block execution — the parent session coordinates that itself.' +
        '

' +
        '## Another daemon
' +
        'Set `daemon` to the name of a daemon the operator linked, and ' +
        '`workspace` to a workspace on it, to run the sub-session there ' +
        "under that daemon's own runtime. The same approval rules apply. " +
        'To continue a sub-session started here through the same link, ' +
        'include its `sessionId` with the same `daemon` and `workspace`.' +
        '

' +
        '## Following up
' +
        'Set `sessionId` to send the prompt to an existing session instead ' +
        "of creating a new one. It keeps that session's context. On this " +
        'daemon you can name any other active session. The destination must ' +
        'support follow-ups and have a compatible approval mode. ' +
        'Also set `workspace` if it is ' +
        'in another workspace.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `prompt` | `string` | Yes | `-` | The prompt to run. Give a new sub-session all the context |
| `completion` | `string` | No | `-` | 'first-turn' (default) waits for this prompt's turn and |
| `model` | `string` | No | `-` | Optional model service id. Omit to use the target workspace sub-session policy; |
| `name` | `string` | No | `-` | Optional display name for the sub-session in the session list. |
| `isolation` | `string` | No | `-` | New local session only. Create a separate Git checkout from the parent HEAD without uncommitted edits. Omit workspace, daemon and sessionId. Not a filesystem sandbox. |
| `baseSessionId` | `string` | No | `-` | Stack on another session in this workspace: create the worktree at that session's committed HEAD and record its branch as the base, so the change overview shows only this session's own work. Requires isolation: "worktree". Mutually exclusive with baseRef. The session must be in this workspace with a live Git checkout; it is never resumed or modified. |
| `baseRef` | `string` | No | `-` | Create the worktree at an existing Git revision in this workspace (branch, tag, commit SHA, or an ancestor selector such as HEAD~1). Requires isolation: "worktree". Mutually exclusive with baseSessionId. It must resolve to exactly one commit — no ranges, reflog selectors or options. |
| `dependsOnSessionIds` | `array` | No | `-` | Read-only stack metadata: up to ${MAX_SUB_SESSION_DEPENDENCIES} session ids this one builds on, shown in the session list. Requires isolation: "worktree". baseSessionId is merged in automatically. It does NOT schedule, block or order execution; the parent session coordinates that itself. |
| `workspace` | `string` | No | `-` | Registered absolute path or ID only for user-requested cross-workspace work. Omit by default. Not for isolation. |
| `daemon` | `string` | No | `-` | Optional name of a linked daemon to run the sub-session on. |
| `sessionId` | `string` | No | `-` | Optional id of an existing session to send this prompt to |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          prompt: {
            type: 'string',
            description:
              'The prompt to run. Give a new sub-session all the context ' +
              "it needs. A follow-up can use the target session's prior turns.",
          },
          completion: {
            type: 'string',
            enum: ['sent', 'first-turn'],
            description:
              "'first-turn' (default) waits for this prompt's turn and " +
              "returns its result. 'sent' submits the prompt and returns " +
              'without waiting for the result.',
          },
          model: {
            type: 'string',
            description:
              'Optional model service id. Omit to use the target workspace sub-session policy; ' +
              'when no policy overrides it, local same-workspace launches inherit the current ' +
              'model and reasoning effort (including worktrees), while other workspaces or ' +
              'daemons use destination defaults. Must be a non-empty string of at most ' +
              `${MAX_CRON_TASK_ROUTING_ID_LENGTH} characters without control ` +
              'characters; the daemon rejects the call otherwise.',
          },
          name: {
            type: 'string',
            description:
              'Optional display name for the sub-session in the session list.',
          },
          isolation: {
            type: 'string',
            enum: ['worktree'],
            description:
              'New local session only. Create a separate Git checkout from the parent HEAD without uncommitted edits. Omit workspace, daemon and sessionId. Not a filesystem sandbox.',
          },
          baseSessionId: {
            type: 'string',
            description:
              'Stack on another session in this workspace: create the worktree at that session\'s committed HEAD and record its branch as the base, so the change overview shows only this session\'s own work. Requires isolation: "worktree". Mutually exclusive with baseRef. The session must be in this workspace with a live Git checkout; it is never resumed or modified.',
          },
          baseRef: {
            type: 'string',
            description:
              'Create the worktree at an existing Git revision in this workspace (branch, tag, commit SHA, or an ancestor selector such as HEAD~1). Requires isolation: "worktree". Mutually exclusive with baseSessionId. It must resolve to exactly one commit — no ranges, reflog selectors or options.',
          },
          dependsOnSessionIds: {
            type: 'array',
            items: { type: 'string' },
            maxItems: MAX_SUB_SESSION_DEPENDENCIES,
            description: `Read-only stack metadata: up to ${MAX_SUB_SESSION_DEPENDENCIES} session ids this one builds on, shown in the session list. Requires isolation: "worktree". baseSessionId is merged in automatically. It does NOT schedule, block or order execution; the parent session coordinates that itself.`,
          },
          workspace: {
            type: 'string',
            description:
              'Registered absolute path or ID only for user-requested cross-workspace work. Omit by default. Not for isolation.',
          },
          daemon: {
            type: 'string',
            description:
              'Optional name of a linked daemon to run the sub-session on. ' +
              'Requires `workspace`, which then names a workspace on that daemon.',
          },
          sessionId: {
            type: 'string',
            description:
              'Optional id of an existing session to send this prompt to ' +
              'instead of creating a new one. Cannot be combined ' +
              'with `model` or `name`.',
          },
        },
        required: ['prompt'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Other`
