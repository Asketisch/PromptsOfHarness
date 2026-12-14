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
| `in_place` | `boolean` | No | `-` | --in-place (prepare): fix in the user's own checkout of the PR head branch — attended, never unattended or background, nothing ever discarded. |
| `watch` | `boolean` | No | `-` | --watch (prepare, with --in-place): record consent for scheduled in-place rounds. |
| `task` | `string` | No | `-` | The round's task id (snapshot, ci-log, push, sync, reply, rerun): --task. |
| `run_id` | `string` | No | `-` | The workflow run id (ci-log, rerun). |
| `job_ids` | `array` | No | `-` | Failed Actions job ids from `ci_failed.jobId` (ci-log --job-ids) to fetch directly without listing every job of the run. |
| `lines` | `integer` | No | `-` | ci-log --lines. |
| `plan` | `string` | No | `-` | Path of the reply plan (reply). |
| `no_post` | `boolean` | No | `-` | reply --no-post. |
| `no_resolve` | `boolean` | No | `-` | reply / schedule --no-resolve. |
| `discard` | `boolean` | No | `-` | sync --discard. |
| `every` | `integer` | No | `-` | schedule --every <minutes>. |
| `no_reply` | `boolean` | No | `-` | schedule --no-reply. |
| `instructions` | `boolean` | No | `-` | schedule --instructions. |
| `again` | `boolean` | No | `-` | schedule --again. |
| `attempt` | `string` | No | `-` | The background fix's attempt, from its completion notification (fix-end): --attempt. |
| `snapshot_round` | `string` | No | `-` | push --snapshot-round (the roundId from the initiating snapshot or fix-end). |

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
              "--in-place (prepare): fix in the user's own checkout of the PR head branch — attended, never unattended or background, nothing ever discarded.",
          },
          watch: {
            type: 'boolean',
            description:
              '--watch (prepare, with --in-place): record consent for scheduled in-place rounds.',
          },
          task: {
            type: 'string',
            description:
              "The round's task id (snapshot, ci-log, push, sync, reply, rerun): --task.",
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
            description: 'ci-log --lines.',
          },
          plan: {
            type: 'string',
            description: 'Path of the reply plan (reply).',
          },
          no_post: {
            type: 'boolean',
            description: 'reply --no-post.',
          },
          no_resolve: {
            type: 'boolean',
            description: 'reply / schedule --no-resolve.',
          },
          discard: {
            type: 'boolean',
            description: 'sync --discard.',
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
              'push --snapshot-round (the roundId from the initiating snapshot or fix-end).',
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
