---
agent: worker
name: worker
harness: minimax-code
source_path: packages/local-runtime-v2/assets/agents/worker/system-prompt.md.hbs
evidence_paths:
  - packages/local-runtime-v2/assets/agents/worker/system-prompt.md.hbs
  - packages/local-runtime-v2/assets/agents/builtin-agents.json
  - packages/local-runtime-v2/assets/agents/worker/agent.md
  - packages/local-runtime-v2/assets/agents/worker/PERSONA.md
  - packages/local-runtime-v2/assets/agents/worker/PERSONA-zh.md
mode: subagent
read_only: false
tools:
  - read
  - write
  - edit
  - bash
  - task_query
  - task_output
  - task_stop
  - grep
  - glob
  - todowrite
  - web_fetch
  - website_deploy
  - skill
  - save_run_code_script
features:
  delegation: false
  webSearch: true
---

# `worker` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `worker` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `read`, `write`, `edit`, `bash`, `task_query`, `task_output`, `task_stop`, `grep`, `glob`, `todowrite`, `web_fetch`, `website_deploy`, `skill`, `save_run_code_script` |
| features | `{'delegation': False, 'webSearch': True}` |
