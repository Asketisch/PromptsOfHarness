Update the current goal.

## Parameters

- `goal_id` — Exact id returned by get_goal.
- `revision` — Exact positive revision returned by get_goal.
- `action` — edit, pause, and resume require a direct top-level human request. complete and blocked are also allowed during an automatic continuation of this goal; blocked is rejected before the configured minimum round count.
- `objective` — Replacement objective; valid only with action edit.
- `max_goal_rounds` — Replacement cap; valid only with action edit.
- `blocked_reason` — Required only with action blocked: the concrete condition that persisted across rounds and blocks progress.