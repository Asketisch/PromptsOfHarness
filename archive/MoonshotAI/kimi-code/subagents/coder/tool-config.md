---
agent: coder
name: coder
harness: kimi-code
source_path: packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts
evidence_paths:
  - packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts
  - packages/agent-core-v2/src/session/agentLifecycle/profile/explore-overlay.md
  - packages/agent-core-v2/src/app/agentProfileCatalog/profile-shared.ts
read_only: false
tools:
  - NotifyUser
  - Bash
  - CronCreate
  - CronDelete
  - CronList
  - Edit
  - Glob
  - Grep
  - Read
  - ReadMediaFile
  - Skill
  - TaskList
  - TaskOutput
  - TaskStop
  - TodoList
  - WaitFor
  - WebSearch
  - FetchURL
  - Write
  - mcp__*
---

# `coder` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `coder` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `NotifyUser`, `Bash`, `CronCreate`, `CronDelete`, `CronList`, `Edit`, `Glob`, `Grep`, `Read`, `ReadMediaFile`, `Skill`, `TaskList`, `TaskOutput`, `TaskStop`, `TodoList`, `WaitFor`, `WebSearch`, `FetchURL`, `Write`, `mcp__*` |
