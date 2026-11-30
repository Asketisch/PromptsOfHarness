---
agent: title
name: title
harness: mimo-code
source_path: packages/cli/src/agent/agent.ts
evidence_paths:
  - packages/cli/src/agent/agent.ts
  - packages/cli/src/agent/prompt/title.txt
mode: subagent
model: lite
read_only: true
tools: []
hidden: true
---

# `title` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `title` |
| Model Routing | `lite` |
| Read Only | `True` |
| Allowed Tools | *(none / empty allowlist)* |
| hidden | `True` |
