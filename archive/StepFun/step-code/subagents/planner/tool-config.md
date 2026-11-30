---
agent: planner
name: planner
harness: step-code
source_path: packages/coding-agent/src/features/step-subagent-agents.ts
mode: builtin
read_only: true
tools:
  - read_file
  - find_files
  - search_files
  - list_directory
  - run_command
---

# `planner` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `planner` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `read_file`, `find_files`, `search_files`, `list_directory`, `run_command` |
