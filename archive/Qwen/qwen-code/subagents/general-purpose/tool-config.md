---
agent: general-purpose
name: general-purpose
harness: qwen-code
source_path: packages/core/src/subagents/builtin-agents.ts
evidence_paths:
  - packages/core/src/subagents/builtin-agents.ts
  - packages/core/src/tools/tool-names.ts
read_only: false
tools: "*"
---

# `general-purpose` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `general-purpose` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `*` |
