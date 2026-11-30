---
agent: claude-code
name: claude-code
harness: qwen-code
source_path: packages/core/src/subagents/builtin-agents.ts
evidence_paths:
  - packages/core/src/subagents/builtin-agents.ts
  - packages/core/src/tools/tool-names.ts
read_only: false
executor_kind: acp
executor_command: claude-agent-acp
---

# `claude-code` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `claude-code` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | *(inherits parent session tools)* |
| executor_kind | `acp` |
| executor_command | `claude-agent-acp` |
