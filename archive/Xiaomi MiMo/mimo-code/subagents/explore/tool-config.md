---
agent: explore
name: explore
harness: mimo-code
source_path: packages/cli/src/agent/agent.ts
evidence_paths:
  - packages/cli/src/agent/agent.ts
  - packages/cli/src/agent/prompt/explore.txt
mode: subagent
model: inherit
read_only: true
tools:
  - grep
  - glob
  - list
  - bash
  - exec
  - webfetch
  - websearch
  - codesearch
  - read
---

# `explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `explore` |
| Model Routing | `inherit` |
| Read Only | `True` |
| Allowed Tools | `grep`, `glob`, `list`, `bash`, `exec`, `webfetch`, `websearch`, `codesearch`, `read` |
