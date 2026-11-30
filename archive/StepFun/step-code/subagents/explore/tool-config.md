---
agent: explore
name: explore
harness: step-code
source_path: packages/coding-agent/src/features/step-subagent-agents.ts
mode: builtin
read_only: true
tools:
  - read_file
  - find_files
  - search_files
  - list_directory
---

# `explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `read_file`, `find_files`, `search_files`, `list_directory` |
