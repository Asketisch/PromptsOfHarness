---
agent: agent
name: agent
harness: kimi-code
source_path: packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts
evidence_paths:
  - packages/agent-core-v2/src/session/agentLifecycle/profile/profiles.ts
  - packages/agent-core-v2/src/session/agentLifecycle/profile/explore-overlay.md
  - packages/agent-core-v2/src/app/agentProfileCatalog/profile-shared.ts
read_only: false
tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Bash
  - TaskList
  - TaskOutput
  - TaskStop
  - WaitFor
  - CronCreate
  - CronList
  - CronDelete
  - ReadMediaFile
  - TodoList
  - Skill
  - WebSearch
  - Agent
  - AgentSwarm
  - FetchURL
  - AskUserQuestion
  - NotifyUser
  - ExitPlanMode
  - CreateGoal
  - GetGoal
  - SetGoalBudget
  - UpdateGoal
  - TowerInit
  - TowerPlan
  - TowerSpawn
  - TowerMerge
  - TowerRebase
  - TowerTeardown
  - TowerSend
  - TowerInbox
  - TowerFinding
  - TowerReview
  - TowerMission
  - TowerStatus
  - mcp__*
---

# `agent` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `agent` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `Read`, `Write`, `Edit`, `Grep`, `Glob`, `Bash`, `TaskList`, `TaskOutput`, `TaskStop`, `WaitFor`, `CronCreate`, `CronList`, `CronDelete`, `ReadMediaFile`, `TodoList`, `Skill`, `WebSearch`, `Agent`, `AgentSwarm`, `FetchURL`, `AskUserQuestion`, `NotifyUser`, `ExitPlanMode`, `CreateGoal`, `GetGoal`, `SetGoalBudget`, `UpdateGoal`, `TowerInit`, `TowerPlan`, `TowerSpawn`, `TowerMerge`, `TowerRebase`, `TowerTeardown`, `TowerSend`, `TowerInbox`, `TowerFinding`, `TowerReview`, `TowerMission`, `TowerStatus`, `mcp__*` |
