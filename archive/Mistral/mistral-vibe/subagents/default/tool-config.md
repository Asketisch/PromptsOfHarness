---
agent: default
name: Default
harness: mistral-vibe
source_path: vibe/core/agents/models.py
evidence_paths:
  - vibe/core/agents/models.py
  - vibe/agents.py
mode: builtin-agent
read_only: false
safety: neutral
---

# `Default` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Default` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | *(inherits parent session tools)* |
| agent | `default` |
| safety | `neutral` |
