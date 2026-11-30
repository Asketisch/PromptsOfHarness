---
tool: swarm
harness: antigravity
source_path: Google/antigravity/antigravity-cli.md
evidence_paths:
  - Google/antigravity/antigravity-cli.md
  - Google/antigravity/antigravity-ide.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - antigravity-cli
  - antigravity-ide
---

# `swarm`

## 1. Description（模型可见描述）

### antigravity-cli

Manage the swarm of agents working with you on the shared message board. ONLY call this tool when the user explicitly invoked `/swarm`, a skill you read explicitly instructs you to call it, or this conversation already has an active swarm. NEVER start or inspect a swarm on your own (do not call `add`, `title`, `status`, or `models` unprompted); use `invoke_subagent` for normal subagent delegation instead. Actions: `add` spawns a worker under a roster name (or `<name>-1`..`<name>-<k>` when `tasks` or `n` is set), pinned to a model, and posts `brief` on the board as an @mention of it, which is where the swarm sees its assignment -- by default a worker starts fresh and sees nothing of this conversation, so the brief must say what it owns and what done looks like; pass `fork:"<member>"` (or `"coordinator"`) to branch the new worker from that member's conversation history instead. `workspace:"share"` gives each worker its own working copy of your repository, for authors who edit or build at the same time as others; `"branch"` gives an isolated clone; readers and verifiers keep the default `inherit`. Briefs are public: every member can read them. `models` lists the models to choose from (`all:true` lists every model `add` accepts); with no model, a worker runs on your own model, which is what to use unless the user asks for another. `status` lists every member, the model it runs on, and its state: `waiting` is asleep on the board, costing nothing until somebody posts; `working` is somewhere in a turn; `stopped` is not loaded (e.g. after a restart) and a post naming it revives it; `killed` is gone. `model` switches a `waiting` worker (or yourself, when `name` is your own name or omitted) to another model, keeping its conversation: it is told of the switch, resumes any unfinished work on the new model, and runs on it from then on. Use it only when a worker or you run out of quota or capacity, or the user asks for another model, and say why; never `kill` and `add` instead. `kill` ends a worker PERMANENTLY and deletes its own workspace, so land its work first (uploaded for review, or its branch merged into your working copy; push to a remote only when the user asks): a killed worker cannot be revived, so use it when the work is over, never as a pause -- bringing one back means `add`ing a new worker with a new conversation. `title` names the swarm. Workers may call `status`, `models` and `add` too, to bring in helpers for their own work: the helper's brief is posted as you, it works in your workspace (or a share/branch of it), and should report back to you by name. A worker may `kill` only the workers it added, and `model` itself or the workers it added; killing a worker does not kill its helpers. The coordinator may `kill` any worker and `model` itself or any worker, and `title` is the coordinator's alone.

### antigravity-ide

Manage the swarm of agents working with you on the shared message board. Actions: `add` spawns a worker under a roster name (or `<name>-1`..`<name>-<k>` when `tasks` or `n` is set), pinned to a model, and posts `brief` on the board as an @mention of it, which is where the swarm sees its assignment -- by default a worker starts fresh and sees nothing of this conversation, so the brief must say what it owns and what done looks like; pass `fork:"<member>"` (or `"coordinator"`) to branch the new worker from that member's conversation history instead. `workspace:"share"` gives each worker its own working copy of your repository, for authors who edit or build at the same time as others; `"branch"` gives an isolated clone; readers and verifiers keep the default `inherit`. Briefs are public: every member can read them. `models` lists the models to choose from (`all:true` lists every model `add` accepts); with no model, a worker runs on your own model, which is what to use unless the user asks for another. `status` lists every member, the model it runs on, and its state: `waiting` is asleep on the board, costing nothing until somebody posts; `working` is somewhere in a turn; `stopped` is not loaded (e.g. after a restart) and a post naming it revives it; `killed` is gone. `model` switches a `waiting` worker (or yourself, when `name` is your own name or omitted) to another model, keeping its conversation: it is told of the switch, resumes any unfinished work on the new model, and runs on it from then on. Use it only when a worker or you run out of quota or capacity, or the user asks for another model, and say why; never `kill` and `add` instead. `kill` ends a worker PERMANENTLY and deletes its own workspace, so land its work first (uploaded for review, or its branch merged into your working copy; push to a remote only when the user asks): a killed worker cannot be revived, so use it when the work is over, never as a pause -- bringing one back means `add`ing a new worker with a new conversation. `title` names the swarm. Workers may call `status`, `models` and `add` too, to bring in helpers for their own work: the helper's brief is posted as you, it works in your workspace (or a share/branch of it), and should report back to you by name. A worker may `kill` only the workers it added, and `model` itself or the workers it added; killing a worker does not kill its helpers. The coordinator may `kill` any worker and `model` itself or any worker, and `title` is the coordinator's alone.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `action` | `string (`status`, `models`, `add`, `model`, `kill`, `title`)` | Yes | `-` | What to do: status, models, add, model, kill or title. |
| `name` | `string` | No | `-` | Roster name of the worker, for add, model and kill (or base name when n > 1 or tasks is set). Worker names: lowercase, starting with a letter or digit, up to 24 of a-z, 0-9, - and _ (including any -<k> suffix); not all, coordinator or coordinator-*. |
| `n` | `integer` | No | `-` | Optional number of homogeneous copies to spawn (<name>-1 through <name>-<n>), for add when the user explicitly asks for multiple agents sharing one role and brief. Omit (defaults to 1) to spawn a single named worker. |
| `model` | `string` | No | `-` | Model to pin this worker to, for add and model: a model name listed by the models action, or its display name. Leave it unset to use your own model, unless the user asks for another. |
| `all` | `boolean` | No | `-` | For models: list every model add accepts, not just the suggested ones. |
| `brief` | `string` | No | `-` | The worker's assignment, for add: what it owns and what done looks like. Posted publicly on the board. |
| `tasks` | `array` | No | `-` | Optional per-worker slice targets for add when spawning a sharded group (<name>-1 through <name>-<len(tasks)>), each combined with the shared brief. Omit for normal single-worker add calls. |
| `workspace` | `string (`inherit`, `share`, `branch`)` | No | `-` | Where each worker works, for add. inherit (default) is your own workspace. share gives each worker its own working copy of your repository; branch gives each an isolated clone. kill deletes a share or branch workspace. |
| `fork` | `string` | No | `-` | Optional roster name of an existing member (or "coordinator") whose conversation history the new worker forks from instead of starting fresh. |
| `title` | `string` | No | `-` | A short title for the swarm, for the UI. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "swarm",
  "parameters": {
    "type": "object",
    "properties": {
      "action": {
        "type": "string",
        "enum": [
          "status",
          "models",
          "add",
          "model",
          "kill",
          "title"
        ],
        "description": "What to do: status, models, add, model, kill or title."
      },
      "name": {
        "type": "string",
        "description": "Roster name of the worker, for add, model and kill (or base name when n > 1 or tasks is set). Worker names: lowercase, starting with a letter or digit, up to 24 of a-z, 0-9, - and _ (including any -<k> suffix); not all, coordinator or coordinator-*."
      },
      "n": {
        "type": "integer",
        "minimum": 1,
        "description": "Optional number of homogeneous copies to spawn (<name>-1 through <name>-<n>), for add when the user explicitly asks for multiple agents sharing one role and brief. Omit (defaults to 1) to spawn a single named worker."
      },
      "model": {
        "type": "string",
        "description": "Model to pin this worker to, for add and model: a model name listed by the models action, or its display name. Leave it unset to use your own model, unless the user asks for another."
      },
      "all": {
        "type": "boolean",
        "description": "For models: list every model add accepts, not just the suggested ones."
      },
      "brief": {
        "type": "string",
        "description": "The worker's assignment, for add: what it owns and what done looks like. Posted publicly on the board."
      },
      "tasks": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Optional per-worker slice targets for add when spawning a sharded group (<name>-1 through <name>-<len(tasks)>), each combined with the shared brief. Omit for normal single-worker add calls."
      },
      "workspace": {
        "type": "string",
        "enum": [
          "inherit",
          "share",
          "branch"
        ],
        "description": "Where each worker works, for add. inherit (default) is your own workspace. share gives each worker its own working copy of your repository; branch gives each an isolated clone. kill deletes a share or branch workspace."
      },
      "fork": {
        "type": "string",
        "description": "Optional roster name of an existing member (or "coordinator") whose conversation history the new worker forks from instead of starting fresh."
      },
      "title": {
        "type": "string",
        "description": "A short title for the swarm, for the UI."
      }
    },
    "required": [
      "action"
    ]
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
