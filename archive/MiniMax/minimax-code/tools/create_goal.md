## 工具说明

Create a goal only when explicitly requested by the user or system/developer instructions; do not infer goals from ordinary tasks. Fails if an unfinished goal exists; use update_goal for terminal proposals or an explicitly requested token-budget change.

---

## 字段说明 1

Required. The concrete objective to start pursuing. This starts a new active goal when no goal exists or replaces the current goal when it is complete.

---

## 字段说明 2

Optional positive token budget for the goal. Omit unless the user explicitly asked for a cap. When set, the runtime automatically marks the goal as `budget_limited` and stops auto-continuation the moment cumulative model tokens reach this value. Token usage counts input, cache writes, cache reads and output of every request, and each request re-reads the cached context, so usage grows much faster than the new text exchanged; size the budget for that.
