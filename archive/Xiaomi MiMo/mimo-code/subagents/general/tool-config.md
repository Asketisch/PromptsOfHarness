---
agent: general
name: general
harness: mimo-code
source_path: packages/cli/src/agent/agent.ts
evidence_paths:
  - packages/cli/src/agent/agent.ts
  - packages/cli/src/agent/prompt/general.txt
mode: subagent
model: inherit
read_only: false
tools: "*"
completionGate: true
---

# `general` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `general` |
| Model Routing | `inherit` |
| Read Only | `False` |
| Allowed Tools | `*` |
| completionGate | `True` |
