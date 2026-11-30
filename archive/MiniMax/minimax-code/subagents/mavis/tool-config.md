---
agent: mavis
name: mavis
harness: minimax-code
source_path: packages/local-runtime-v2/assets/agents/mavis/system-prompt.md.hbs
evidence_paths:
  - packages/local-runtime-v2/assets/agents/mavis/system-prompt.md.hbs
  - packages/local-runtime-v2/assets/agents/builtin-agents.json
  - packages/local-runtime-v2/assets/agents/mavis/PERSONA.md
  - packages/local-runtime-v2/assets/agents/mavis/PERSONA-zh.md
mode: primary
read_only: false
---

# `mavis` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `mavis` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | *(inherits parent session tools)* |
