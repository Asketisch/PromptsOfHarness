---
tool: ResolveWorkflowQuestion
harness: glm-leaks
source_path: GLM/zcode-desktop/zcode-desktop.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - zcode-desktop
---

# `ResolveWorkflowQuestion`

## 1. Description（模型可见描述）

Answers a blocking question that a subagent escalated from inside a RUNNING dynamic-workflow run.

- Takes question_id — the ID from the escalation notification (it looks like `dwfq-...`). If that notification was lost, GetWorkflowRun lists the questions a run still owes an answer to.
- The run keeps running the whole time: only the subagent that asked is parked on its call, while every other subagent and the script's control flow keep going. Your answer becomes that call's result verbatim and the subagent continues from there.
- Answer directly and actionably. If you are not sure, look at the run first with GetWorkflowRun, or ask the user with AskUserQuestion, then come back and answer — nothing answers on your behalf, and the subagent waits indefinitely.
- If the question reveals the SCRIPT is structurally broken (a broken gate, wrong control flow), a sentence cannot fix that: cancel the run and continue with a revised script via CreateWorkflow's `resume_from`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `question_id` | `string` | Yes | `-` | The question ID from the escalation notification, or from GetWorkflowRun's pending questions (looks like `dwfq-...`) |
| `answer` | `string` | Yes | `-` | The answer text, delivered verbatim to the subagent that asked |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "type": "object",
  "properties": {
    "question_id": {
      "type": "string",
      "minLength": 1,
      "description": "The question ID from the escalation notification, or from GetWorkflowRun's pending questions (looks like `dwfq-...`)"
    },
    "answer": {
      "type": "string",
      "minLength": 1,
      "description": "The answer text, delivered verbatim to the subagent that asked"
    }
  },
  "required": [
    "question_id",
    "answer"
  ],
  "additionalProperties": false,
  "$schema": "https://json-schema.org/draft/2020-12/schema"
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
