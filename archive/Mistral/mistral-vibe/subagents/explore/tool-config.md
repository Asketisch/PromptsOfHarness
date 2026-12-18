---
agent: explore
name: Explore
harness: mistral-vibe
source_path: vibe/core/agents/models.py
evidence_paths:
  - vibe/core/agents/models.py
  - vibe/core/prompts/explore.md
  - vibe/agents.py
mode: builtin-subagent
read_only: true
tools:
  - grep
  - read_file
  - skill
safety: safe
---

# `Explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `grep`, `read_file`, `skill` |
| agent | `explore` |
| safety | `safe` |
