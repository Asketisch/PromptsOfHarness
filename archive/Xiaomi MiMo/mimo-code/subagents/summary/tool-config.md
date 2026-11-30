---
agent: summary
name: summary
harness: mimo-code
source_path: packages/cli/src/agent/agent.ts
evidence_paths:
  - packages/cli/src/agent/agent.ts
  - packages/cli/src/agent/prompt/summary.txt
mode: subagent
model: inherit
read_only: true
tools: []
hidden: true
---

# `summary` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `summary` |
| Model Routing | `inherit` |
| Read Only | `True` |
| Allowed Tools | *(none / empty allowlist)* |
| hidden | `True` |
