---
agent: explore
name: Explore
harness: zcode
source_path: apps/zcode-cli/packages/core/src/subagent/explore.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/subagent/explore.ts
  - apps/zcode-cli/packages/core/src/subagent/explore-tools.ts
  - apps/zcode-cli/packages/core/src/subagent/profile.ts
  - apps/zcode-cli/packages/core/src/subagent/system-prompt.ts
read_only: true
tools:
  - ToolSearch
  - DeferredToolCall
  - Bash
  - Glob
  - Grep
  - Read
  - WebFetch
  - WebSearch
  - TodoWrite
color: cyan
injectAgentsMd: false
embedded_search_tools:
  - ToolSearch
  - DeferredToolCall
  - Bash
  - Read
  - WebFetch
  - WebSearch
  - TodoWrite
---

# `Explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `ToolSearch`, `DeferredToolCall`, `Bash`, `Glob`, `Grep`, `Read`, `WebFetch`, `WebSearch`, `TodoWrite` |
| color | `cyan` |
| injectAgentsMd | `False` |
| embedded_search_tools | `['ToolSearch', 'DeferredToolCall', 'Bash', 'Read', 'WebFetch', 'WebSearch', 'TodoWrite']` |
