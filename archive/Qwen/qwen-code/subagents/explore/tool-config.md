---
agent: explore
name: Explore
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
  - WebFetch
  - Skill
  - Lsp
---

# `Explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `ReadFile`, `Grep`, `Glob`, `Shell`, `WebFetch`, `Skill`, `Lsp` |
