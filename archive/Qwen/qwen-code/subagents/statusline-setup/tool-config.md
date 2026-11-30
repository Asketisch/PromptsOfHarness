---
agent: statusline-setup
name: statusline-setup
harness: qwen-code
source_path: packages/core/src/subagents/builtin-agents.ts
evidence_paths:
  - packages/core/src/subagents/builtin-agents.ts
  - packages/core/src/tools/tool-names.ts
read_only: false
tools:
  - ReadFile
  - WriteFile
  - Edit
color: orange
---

# `statusline-setup` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `statusline-setup` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `ReadFile`, `WriteFile`, `Edit` |
| color | `orange` |
