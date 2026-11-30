---
agent: distill
name: distill
harness: mimo-code
source_path: packages/cli/src/agent/agent.ts
evidence_paths:
  - packages/cli/src/agent/agent.ts
  - packages/cli/src/agent/prompt/distill.txt
mode: subagent
model: inherit
read_only: false
tools:
  - read
  - write
  - edit
  - apply_patch
  - read_image
  - view_image
  - glob
  - grep
  - memory
  - bash
  - exec
hidden: true
---

# `distill` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `distill` |
| Model Routing | `inherit` |
| Read Only | `False` |
| Allowed Tools | `read`, `write`, `edit`, `apply_patch`, `read_image`, `view_image`, `glob`, `grep`, `memory`, `bash`, `exec` |
| hidden | `True` |
