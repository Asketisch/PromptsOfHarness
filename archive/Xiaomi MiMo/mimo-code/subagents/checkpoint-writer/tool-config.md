---
agent: checkpoint-writer
name: checkpoint-writer
harness: mimo-code
source_path: packages/cli/src/agent/agent.ts
mode: subagent
model: inherit
read_only: false
tools: "*"
hidden: true
---

# `checkpoint-writer` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `checkpoint-writer` |
| Model Routing | `inherit` |
| Read Only | `False` |
| Allowed Tools | `*` |
| hidden | `True` |
