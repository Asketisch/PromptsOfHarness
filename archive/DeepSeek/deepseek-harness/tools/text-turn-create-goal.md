Create a persisted goal that keeps this session working across automatic continuation rounds. Use it when the direct human request is a long-running objective, even if the user did not say "goal"; not for single-turn work.

## Parameters

- `objective` — The concrete completion objective inferred from the direct human request.
- `max_goal_rounds` — Optional positive safe-integer limit on automatic continuation rounds.