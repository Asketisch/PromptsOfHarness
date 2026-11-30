---
agent: explore
name: explore
harness: kimi-code
source_path: packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts
evidence_paths:
  - packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts
  - packages/agent-core-v2/src/session/agentLifecycle/profile/explore-overlay.md
  - packages/agent-core-v2/src/app/agentProfileCatalog/profile-shared.ts
read_only: true
tools:
  - NotifyUser
  - Bash
  - Read
  - ReadMediaFile
  - Glob
  - Grep
  - WebSearch
  - FetchURL
---

# `explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `NotifyUser`, `Bash`, `Read`, `ReadMediaFile`, `Glob`, `Grep`, `WebSearch`, `FetchURL` |
