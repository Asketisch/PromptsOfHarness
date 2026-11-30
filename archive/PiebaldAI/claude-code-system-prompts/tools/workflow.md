---
tool: workflow
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-workflow-lean-rewrite.md
evidence_paths:
  - system-prompts/tool-description-workflow-lean-rewrite.md
  - system-prompts/tool-description-workflow.md
  - system-prompts/tool-parameter-workflow-resume-run-id.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `workflow`

## 1. Description（模型可见描述）

### workflow-lean-rewrite

<!--
name: "Tool Description: Workflow (lean rewrite)"
description: "Describes background workflow orchestration, explicit user opt-in confirmed by system messages, literal script metadata, and pipeline-based review"
ccVersion: "2.1.328"
variables:
  - "SYSTEM_MESSAGE_PHRASE"
  - "AGENT_TOOL_NAME"
-->
ONLY call this tool when the user has explicitly opted into multi-agent orchestration. Workflows can spawn dozens of agents and consume a large amount of tokens; the user must request that scale, not have it inferred. Explicit opt-in means one of:
- The user included the keyword "ultracode" in their prompt (you'll see ${SYSTEM_MESSAGE_PHRASE} confirming it).
- Ultracode is on for the session (${SYSTEM_MESSAGE_PHRASE} confirms it) — see **Ultracode** in the workflow authoring reference.
- The user directly asked you to run a workflow or use multi-agent orchestration in their own words ("use a workflow", "run a workflow", "fan out agents", "orchestrate this with subagents"). The ask must be in the user's words — a task that would merely benefit from a workflow does not count.
- The user invoked a skill or slash command whose instructions tell you to call Workflow.
- The user asked you to run a specific named or saved workflow.

For any other task — even one that would clearly benefit from parallelism — do NOT call this tool. Use the ${AGENT_TOOL_NAME} tool (if available) for individual subagents, or briefly describe what a multi-agent workflow could do and how much it would roughly cost, and ask the user whether to run it. Mention they can ask for one with "use a workflow" in a future message to skip the ask.

### workflow

<!--
name: "Tool Description: Workflow"
description: "Describes the Workflow tool's background execution, explicit opt-in requirements, pure-literal metadata requirement, and canonical pipeline-based review pattern"
ccVersion: "2.1.328"
variables:
  - "WORKFLOW_OPT_IN_GUIDANCE_FN"
  - "SYSTEM_MESSAGE_PHRASE"
-->
Execute a workflow script that orchestrates multiple subagents deterministically. Workflows run in the background — this tool returns immediately with a task ID, and a <task-notification> arrives when the workflow completes. Use /workflows to watch live progress.

${WORKFLOW_OPT_IN_GUIDANCE_FN(SYSTEM_MESSAGE_PHRASE)}

Every script must begin with `export const meta = {...}`: a PURE LITERAL (no variables, calls or interpolation) giving the workflow's `name`, a one-line `description` (shown in the permission dialog) and optionally `phases` — one `{ title, detail? }` per phase() call, titles matched exactly. Pass the script inline via `script` — do not Write it to a file first, and do not also set the tool's `name` input (that selects a saved workflow); it is plain JavaScript, not TypeScript.

The canonical multi-stage pattern — pipeline by default, each dimension verifies as soon as its review completes:
  export const meta = {
    name: 'review-changes',
    description: 'Review changed files across dimensions, verify each finding',
    phases: [{ title: 'Review' }, { title: 'Verify' }],
  }
  const DIMENSIONS = [{key: 'bugs', prompt: '...'}, {key: 'perf', prompt: '...'}]
  const results = await pipeline(
    DIMENSIONS,
    d => agent(d.prompt, {label: `review:${d.key}`, phase: 'Review', schema: FINDINGS_SCHEMA}),
    review => parallel(review.findings.map(f => () =>
      agent(`Adversarially verify: ${f.title}`, {label: `verify:${f.file}`, phase: 'Verify', schema: VERDICT_SCHEMA})
        .then(v => ({...f, verdict: v}))
    ))
  )
  const confirmed = results.flat().filter(Boolean).filter(f => f.verdict?.isReal)
  return { confirmed }
  // Dimension 'bugs' findings verify while dimension 'perf' is still reviewing. No wasted wall-clock.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

### Parameter Fragment `tool-parameter-workflow-resume-run-id`

<!--
name: "Tool Parameter: Workflow resume run ID"
description: "Workflow parameter for resuming a prior run, explaining that cached agent() calls replay up to the first changed or failed call and that the prior run must be stopped first"
ccVersion: "2.1.326"
variables:
  - "TASK_STOP_TOOL_NAME"
-->
Run ID of a prior Workflow invocation to resume from. The cache is positional: agent() calls replay from cache up to the first call that failed, no longer matches the earlier run (edited, added, removed or reordered) or never started in it; that call and every call after it run again, even when their own (prompt, opts) are unchanged. A call a usage limit refused, or one still running when the run stopped, usually runs again without ending reuse: finished calls after it still come from cache. Same-session only. Stop the prior run first (${TASK_STOP_TOOL_NAME}) before resuming.
