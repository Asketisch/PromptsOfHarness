## 工具说明

Propose a terminal status for the existing goal, or—only when explicitly requested by the user or explicitly written in the goal objective—update its limits (token budget, request limit, time limit). Always set `mode` to choose exactly one operation per call; fields belonging to the other mode are ignored.
Terminal mode (`mode: "status"`): pass `status` and optional `summary`; follow the rules documented on the `status` field. The host settles the proposal after this turn. An accepted `blocked` proposal ends the turn. After an accepted `complete` proposal, do not call any more tools (they are refused): write one final reply to the user in the same turn that says what was accomplished, where each deliverable file is, and how to use it when that is not obvious; declare every deliverable file with delivery markup (<media /> tags inside <deliver-assets>) and write its path in the text; do not claim that verification has passed or that the result is verified, because the host verifies after this reply; describe checks you ran as checks, not as verification.
Budget mode (`mode: "token_budget"`): call `get_goal` immediately before `update_goal`, then pass `expected_goal_id`, `expected_updated_at`, and only the limits you change: `token_budget` (tokens), `request_limit` (model requests), `active_seconds_limit` (execution time in seconds). Each is a positive integer, or `null` to clear that limit; omit a limit you are not changing (do not pass `null` for it). Token usage counts cache reads too: each request re-reads the cached context, so set the cap with that in mind. A successful update does not end the turn and may reactivate a token-limited goal. During the goal's own turns a budget update only fills limits that are not set yet: limits the user already set are kept.
Do not combine the two modes. This tool cannot directly pause, resume, or edit the objective.

---

## 字段说明 1

Which single operation this call performs. Always set this field. `status`: propose a terminal status; every field other than `status` and `summary` is ignored. `token_budget`: update the goal limits; every field other than `token_budget`, `request_limit`, `active_seconds_limit`, `expected_goal_id`, and `expected_updated_at` is ignored.

---

## 字段说明 2

Terminal mode only. Set to `complete` only when the objective is achieved and no required work remains. When all executable work is finished and only a passive wait for the user's next arbitrary message remains, treat the wait as a stop condition and set `complete`. An explicit safety or policy refusal may be set to `blocked` immediately and does not require the three-turn threshold. For every other blocker, set to `blocked` only after the same blocking condition has recurred for at least three consecutive goal turns and the agent is at an impasse. After a previously blocked goal is resumed, a safety/policy refusal remains immediate; every other blocker starts a fresh blocked audit.

---

## 字段说明 3

Recommended when status is `complete`: briefly state what was accomplished and where the evidence lives. The host passes this claim to an independent verifier as untrusted data; it is not shown to the user and does not replace the final reply.

---

## 字段说明 4

Budget mode only. New positive integer token cap. Convert the explicit user request to an integer before calling; use null to clear the cap.

---

## 字段说明 5

Budget mode only. New positive integer cap on the goal's model requests (each model call counts as one, wrap-up included); use null to clear it.

---

## 字段说明 6

Budget mode only. New positive integer cap on the goal's execution time, in seconds (for example 7200 for two hours); use null to clear it.

---

## 字段说明 7

Budget mode only. Exact goalId returned by the immediately preceding get_goal call.

---

## 字段说明 8

Budget mode only. Exact updatedAt returned by the immediately preceding get_goal call.
