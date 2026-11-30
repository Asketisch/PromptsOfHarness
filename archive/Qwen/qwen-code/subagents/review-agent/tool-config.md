---
agent: review-agent
name: review-agent
harness: qwen-code
source_path: packages/core/src/subagents/builtin-agents.ts
evidence_paths:
  - packages/core/src/subagents/builtin-agents.ts
  - packages/core/src/tools/tool-names.ts
read_only: true
tools:
  - ReadFile
  - Grep
  - Glob
  - Shell
  - WriteFile
  - Edit
---

# `review-agent` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `review-agent` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `ReadFile`, `Grep`, `Glob`, `Shell`, `WriteFile`, `Edit` |
