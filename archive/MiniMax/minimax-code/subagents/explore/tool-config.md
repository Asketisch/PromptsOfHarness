---
agent: explore
name: explore
harness: minimax-code
source_path: packages/local-runtime-v2/assets/agents/explore/system-prompt.md.hbs
evidence_paths:
  - packages/local-runtime-v2/assets/agents/explore/system-prompt.md.hbs
  - packages/local-runtime-v2/assets/agents/builtin-agents.json
  - packages/local-runtime-v2/assets/agents/explore/agent.md
  - packages/local-runtime-v2/assets/agents/explore/PERSONA.md
  - packages/local-runtime-v2/assets/agents/explore/PERSONA-zh.md
mode: subagent
read_only: true
tools:
  - bash
  - read
  - grep
  - glob
  - web_fetch
  - skill
  - save_run_code_script
builtinTools: []
features:
  mavis: false
  delegation: false
  webSearch: true
---

# `explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `bash`, `read`, `grep`, `glob`, `web_fetch`, `skill`, `save_run_code_script` |
| builtinTools | `[]` |
| features | `{'mavis': False, 'delegation': False, 'webSearch': True}` |
