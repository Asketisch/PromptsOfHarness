---
agent: explore
name: Explore
harness: glm-leaks
source_path: GLM/agents/Explore.md
read_only: true
tools:
  - Read
  - Bash
  - WebFetch
  - WebSearch
  - TodoWrite
color: cyan
source: built-in
injectAgentsMd: false
---

# `Explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `Read`, `Bash`, `WebFetch`, `WebSearch`, `TodoWrite` |
| color | `cyan` |
| source | `built-in` |
| injectAgentsMd | `False` |
