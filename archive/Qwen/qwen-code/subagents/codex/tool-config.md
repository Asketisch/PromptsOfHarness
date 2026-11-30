---
agent: codex
name: codex
harness: qwen-code
source_path: packages/core/src/subagents/builtin-agents.ts
evidence_paths:
  - packages/core/src/subagents/builtin-agents.ts
  - packages/core/src/tools/tool-names.ts
read_only: false
executor_kind: codex
executor_command: codex
---

# `codex` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `codex` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | *(inherits parent session tools)* |
| executor_kind | `codex` |
| executor_command | `codex` |
