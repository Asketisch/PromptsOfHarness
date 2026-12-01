---
agent: verifier
name: verifier
harness: minimax-code
source_path: packages/local-runtime-v2/assets/agents/verifier/system-prompt.md.hbs
evidence_paths:
  - packages/local-runtime-v2/assets/agents/verifier/system-prompt.md.hbs
  - packages/local-runtime-v2/assets/agents/builtin-agents.json
  - packages/local-runtime-v2/assets/agents/verifier/agent.md
  - packages/local-runtime-v2/assets/agents/verifier/PERSONA.md
  - packages/local-runtime-v2/assets/agents/verifier/PERSONA-zh.md
mode: subagent
read_only: true
tools:
  - read
  - grep
  - glob
  - bash
  - task_query
  - task_output
  - task_stop
  - web_fetch
  - skill
  - save_run_code_script
builtinTools: []
features:
  mavis: false
  delegation: false
  webSearch: true
---

# `verifier` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `verifier` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `read`, `grep`, `glob`, `bash`, `task_query`, `task_output`, `task_stop`, `web_fetch`, `skill`, `save_run_code_script` |
| builtinTools | `[]` |
| features | `{'mavis': False, 'delegation': False, 'webSearch': True}` |
