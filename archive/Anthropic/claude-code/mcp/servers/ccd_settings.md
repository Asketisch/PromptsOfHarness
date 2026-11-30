# MCP Server: `ccd_settings`

#### `mcp__ccd_settings__get_settings`

Read the user's Code tab preferences in this app: session auto-archiving, branch prefix, notifications, keep-awake, prompt suggestions, the Remote Control default for new sessions and the default output style. Each comes back with its current value, the values set_setting accepts, one line on what it does, and, when it can't be changed from here right now, why (locked). Also reports, read-only, facts you often need and can never change here: this session's default permission mode, whether bypass or auto mode is disabled by policy, the worktree location and whether Claude's browser tools are on. No approval is needed. Call it before set_setting, or when the user asks what their settings are.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_settings__set_setting`

Change ONE of the user's Code tab preferences, by its get_settings key: for example key "auto_archive_on_pr_close", value true after the user says "archive my sessions once their PRs merge". Only the keys get_settings lists as settable. Security and trust settings (permission modes, sandboxing, browser tools, allowed sites, trusted hosts, computer use) can't be changed here; tell the user where in Settings instead. The user approves each change on a card showing the setting with its current and new value (in auto mode the app may decide from the conversation; in bypass permissions mode it does not ask), so call it only for a change the user asked for. It is refused, with the reason, when the value isn't allowed, the setting is locked by the organization or unavailable here, or it already has that value.

```yaml
{
  "type": "object",
  "properties": {
    "key": {
      "type": "string",
      "enum": [
        "auto_archive_on_pr_close",
        "auto_archive_inactive_days",
        "branch_prefix",
        "permission_request_notifications",
        "question_notifications",
        "task_complete_notifications",
        "connect_new_sessions_to_remote_control",
        "output_style",
        "draw_attention_on_notifications",
        "notification_sound",
        "keep_awake_while_working",
        "keep_awake_on_battery",
        "prompt_suggestions"
      ],
      "description": "The setting to change, as get_settings names it."
    },
    "value": {
      "description": "The new value: true or false for switches, a whole number of days for auto_archive_inactive_days, or a string (a notification level, a branch prefix, an output style name). get_settings lists what each key accepts."
    },
    "_consent": {
      "description": "Set by the app. Never set this yourself.",
      "type": "string"
    }
  },
  "required": [
    "key",
    "value"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
