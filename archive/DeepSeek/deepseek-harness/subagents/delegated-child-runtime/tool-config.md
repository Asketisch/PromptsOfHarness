---
agent: delegated-child-runtime
name: subagent
harness: deepseek-harness
source_path: packages/subagent/subagent/src/child-agent.ts
evidence_paths:
  - packages/subagent/subagent/src/child-agent.ts
  - packages/subagent/tool-subagent/src/index.ts
  - packages/subagent/subagent/src/structured.ts
tools: configurable via preset / ToolRestriction
default_max_depth: 1
providers:
  - spawn
  - acp
---

# `subagent` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `subagent` |
| Model Routing | `inherit / runtime default` |
| Read Only | `unspecified` |
| Allowed Tools | `configurable via preset / ToolRestriction` |
| default_max_depth | `1` |
| providers | `['spawn', 'acp']` |
