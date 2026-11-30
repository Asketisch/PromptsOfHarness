---
agent: plan
name: Plan
harness: claude-code
source_path: Anthropic/claude-code/agents/Plan.md
model: inherit
read_only: true
disallowed_tools:
  - Agent
  - Artifact
  - ArtifactComments
  - ArtifactData
  - ArtifactCheck
  - ExitPlanMode
  - Edit
  - Write
  - NotebookEdit
omitClaudeMd: true
---

# `Plan` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Plan` |
| Model Routing | `inherit` |
| Read Only | `True` |
| Allowed Tools | *(inherits parent session tools)* |
| Disallowed Tools | `Agent`, `Artifact`, `ArtifactComments`, `ArtifactData`, `ArtifactCheck`, `ExitPlanMode`, `Edit`, `Write`, `NotebookEdit` |
| omitClaudeMd | `True` |
