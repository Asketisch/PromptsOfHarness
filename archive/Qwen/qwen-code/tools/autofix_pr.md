---
tool: autofix_pr
harness: qwen-code
source_path: packages/core/src/tools/autofix-pr.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `autofix_pr`

## 1. Description（模型可见描述）

Dynamically built via `[
        'Runs one `qwen autofix-pr` helper of the /autofix-pr skill and returns the JSON line it prints. Use it only as that skill says; outside it, never.',
        'A failed call is the helper refusing. Its result starts with `autofix-pr <command> refused: ` and then the helper\'s coded line {"refused","next","message"}: act on its `next` as the skill says, never work around it. A refusal without that line is a refusal still: handle it as the skill says. Run calls one at a time.',
        '`command: "unattended"` asks the user whether the fix agent of a watch this session runs may run its commands without asking; `command: "attended"` takes that back, asking nothing.',
      ].join(' ')`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The helper to run. |
| `pr` | `integer` | No | `-` | The pull request number (optional for status). |
| `repo` | `string` | No | `-` | <owner>/<repo> (prepare, snapshot): --repo. |
| `host` | `string` | No | `-` | GitHub host (prepare, snapshot): --host. |
| `take_over` | `boolean` | No | `-` | --take-over (prepare, cleanup). |
| `in_place` | `boolean` | No | `-` | --in-place (prepare): fix in the user's own checkout of the PR head branch — foreground, nothing ever discarded (attended unless prepared with autonomous: true and authorCanPush: true). |
| `auto_workspace` | `boolean` | No | `-` | --auto-workspace (prepare): automatically select in-place in a clean PR linked worktree (or attachable detached HEAD) or fall back to an isolated worktree inside the session workspace. |
| `watch` | `boolean` | No | `-` | --watch (prepare, with --in-place or --auto-workspace): record consent for scheduled rounds. |
| `strict` | `boolean` | No | `-` | --strict (prepare): require full-PR audits and real-environment verification without changing approval mode. |
| `autonomous` | `boolean` | No | `-` | --autonomous (prepare): authorize autonomous execution without per-round prompts (requires authorCanPush === true). |
| `task` | `string` | No | `-` | The round's task id (snapshot, ci-log, push, sync, reply, rerun, round-begin, round-finish): --task. |
| `run_id` | `string` | No | `-` | The workflow run id (ci-log, rerun). |
| `job_ids` | `array` | No | `-` | Failed Actions job ids from `ci_failed.jobId` (ci-log --job-ids) to fetch directly without listing every job of the run. |
| `lines` | `integer` | No | `-` | ci-log / round-begin --lines. |
| `no_brief` | `boolean` | No | `-` | round-begin --no-brief: disable automatic generation of .qwen/tmp/autofix-pr-<pr>-brief.md. |
| `plan` | `string` | No | `-` | Path of the reply plan (reply, round-finish). Omit when passing inline `plan_data`. |
| `plan_data` | `object` | No | `-` | Inline reply plan JSON object (reply, round-finish); atomically written to .qwen/tmp/autofix-pr-<pr>-plan.json when `plan` is omitted. |
| `no_post` | `boolean` | No | `-` | reply / round-finish --no-post. |
| `no_resolve` | `boolean` | No | `-` | reply / round-finish / schedule --no-resolve. |
| `discard` | `boolean` | No | `-` | sync / round-begin / round-finish (with skip_push) --discard. |
| `skip_push` | `boolean` | No | `-` | round-finish --skip-push. |
| `every` | `integer` | No | `-` | schedule --every <minutes>. |
| `no_reply` | `boolean` | No | `-` | schedule --no-reply. |
| `instructions` | `boolean` | No | `-` | schedule --instructions. |
| `again` | `boolean` | No | `-` | schedule --again. |
| `attempt` | `string` | No | `-` | The background fix's attempt, from its completion notification (fix-end): --attempt. |
| `snapshot_round` | `string` | No | `-` | push / round-finish --snapshot-round (the roundId from the initiating snapshot, round-begin, or fix-end). |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          command: {
            type: 'string',
            enum: [...AUTOFIX_PR_COMMANDS],
            description: 'The helper to run.',
          },
          pr: {
            type: 'integer',
            description: 'The pull request number (optional for status).',
          },
          repo: {
            type: 'string',
            description: '<owner>/<repo> (prepare, snapshot): --repo.',
          },
          host: {
            type: 'string',
            description: 'GitHub host (prepare, snapshot): --host.',
          },
          take_over: {
            type: 'boolean',
            description: '--take-over (prepare, cleanup).',
          },
          in_place: {
            type: 'boolean',
            description:
              "--in-place (prepare): fix in the user's own checkout of the PR head branch — foreground, nothing ever discarded (attended unless prepared with autonomous: true and authorCanPush: true).",
          },
          auto_workspace: {
            type: 'boolean',
            description:
              '--auto-workspace (prepare): automatically select in-place in a clean PR linked worktree (or attachable detached HEAD) or fall back to an isolated worktree inside the session workspace.',
          },
          watch: {
            type: 'boolean',
            description:
              '--watch (prepare, with --in-place or --auto-workspace): record consent for scheduled rounds.',
          },
          strict: {
            type: 'boolean',
            description:
              '--strict (prepare): require full-PR audits and real-environment verification without changing approval mode.',
          },
          autonomous: {
            type: 'boolean',
            description:
              '--autonomous (prepare): authorize autonomous execution without per-round prompts (requires authorCanPush === true).',
          },
          task: {
            type: 'string',
            description:
              "The round's task id (snapshot, ci-log, push, sync, reply, rerun, round-begin, round-finish): --task.",
          },
          run_id: {
            type: 'string',
            description: 'The workflow run id (ci-log, rerun).',
          },
          job_ids: {
            type: 'array',
            items: { type: 'integer' },
            description:
              'Failed Actions job ids from `ci_failed.jobId` (ci-log --job-ids) to fetch directly without listing every job of the run.',
          },
          lines: {
            type: 'integer',
            description: 'ci-log / round-begin --lines.',
          },
          no_brief: {
            type: 'boolean',
            description:
              'round-begin --no-brief: disable automatic generation of .qwen/tmp/autofix-pr-<pr>-brief.md.',
          },
          plan: {
            type: 'string',
            description:
              'Path of the reply plan (reply, round-finish). Omit when passing inline `plan_data`.',
          },
          plan_data: {
            type: 'object',
            description:
              'Inline reply plan JSON object (reply, round-finish); atomically written to .qwen/tmp/autofix-pr-<pr>-plan.json when `plan` is omitted.',
          },
          no_post: {
            type: 'boolean',
            description: 'reply / round-finish --no-post.',
          },
          no_resolve: {
            type: 'boolean',
            description: 'reply / round-finish / schedule --no-resolve.',
          },
          discard: {
            type: 'boolean',
            description:
              'sync / round-begin / round-finish (with skip_push) --discard.',
          },
          skip_push: {
            type: 'boolean',
            description: 'round-finish --skip-push.',
          },
          every: {
            type: 'integer',
            description: 'schedule --every <minutes>.',
          },
          no_reply: {
            type: 'boolean',
            description: 'schedule --no-reply.',
          },
          instructions: {
            type: 'boolean',
            description: 'schedule --instructions.',
          },
          again: {
            type: 'boolean',
            description: 'schedule --again.',
          },
          attempt: {
            type: 'string',
            description:
              "The background fix's attempt, from its completion notification (fix-end): --attempt.",
          },
          snapshot_round: {
            type: 'string',
            description:
              'push / round-finish --snapshot-round (the roundId from the initiating snapshot, round-begin, or fix-end).',
          },
        },
        required: ['command'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Execute`
