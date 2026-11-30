---
agent: general-purpose
name: general-purpose
harness: zcode
source_path: apps/zcode-cli/packages/core/src/subagent/general-purpose.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/subagent/general-purpose.ts
  - apps/zcode-cli/packages/core/src/subagent/profile.ts
  - apps/zcode-cli/packages/core/src/subagent/system-prompt.ts
read_only: false
tools: "*"
color: blue
injectAgentsMd: true
---

# `general-purpose` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `general-purpose` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `*` |
| color | `blue` |
| injectAgentsMd | `True` |
