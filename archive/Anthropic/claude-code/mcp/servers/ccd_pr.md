# MCP Server: `ccd_pr`

#### `mcp__ccd_pr__bind_pr`

Bind this session to a PR the PR bar did not pick up (fork remote, GitHub Enterprise host, PR opened elsewhere) by its URL. The repository must be this checkout's origin or one the user's sessions already have a PR bound from. Restores a dismissed open PR. The user is asked to approve (in auto mode the app may approve without asking, judging from the conversation, except to restore a PR the user dismissed; in bypass permissions mode it does not ask), so bind only a PR the user asked you to track.

```yaml
{
  "type": "object",
  "properties": {
    "url": {
      "description": "The pull request URL, e.g. https://github.com/owner/repo/pull/123.",
      "type": "string"
    },
    "_consent": {
      "description": "Set by the app. Do not set it.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__get_status`

Read the pull request bound to a Code session in this app (default "self") and its CI monitor: PR number/url/state/branches, CI check counts and failing check names, review decision, mergeability, and the auto_fix / auto_merge / auto_archive_on_close switches. Served from the app's cache. Use after `gh pr create` instead of polling `gh pr checks`.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "The session to read: the literal string "self" (default) or a sessionId from ccd_session_mgmt list_sessions.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__set_auto_merge`

Enable or disable GitHub auto-merge on the bound PR at url (github.com only). Enabling lands code without another look, so the user is asked to approve (in auto mode the app may approve without asking, and in bypass permissions mode it does not ask); only call it when the user asked for auto-merge. Disabling also leaves a merge queue.

```yaml
{
  "type": "object",
  "properties": {
    "enabled": {
      "description": "true to enable auto-merge, false to disable it.",
      "type": "boolean"
    },
    "merge_method": {
      "type": "string",
      "enum": [
        "squash",
        "merge",
        "rebase"
      ],
      "description": "How GitHub merges when enabling: "squash" (default), "merge" or "rebase". Ignored on merge-queue branches, which use the queue's method."
    },
    "url": {
      "description": "The bound pull request's URL, as get_status reports it.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__set_monitor`

Turn this session's CI monitor switches on or off for its bound, open PR (the CI popover's checkboxes). auto_fix: the app wakes this session with a `<ci-monitor-event>` on CI failures, merge conflicts and review comments. address_comments must equal auto_fix on this machine. auto_archive_on_close: archive this session once the PR merges or closes. Pass only the switches to change, and the PR's url with auto_fix. The user is asked to approve each call (in auto mode the app may approve without asking, and in bypass permissions mode it does not ask), so only call it when the user asked for that switch.

```yaml
{
  "type": "object",
  "properties": {
    "auto_fix": {
      "description": "Wake this session on CI failures, merge conflicts and review comments.",
      "type": "boolean"
    },
    "address_comments": {
      "description": "Review-comment delivery. On this machine it is the same switch as auto_fix and must equal it when passed.",
      "type": "boolean"
    },
    "auto_archive_on_close": {
      "description": "Archive this session once its PR merges or closes.",
      "type": "boolean"
    },
    "url": {
      "description": "The bound pull request's URL, as get_status reports it. Required with auto_fix.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__unbind_pr`

Dismiss the bound PR at url from this session's PR bar (the bar's ×): the monitor stops watching it; bind_pr restores it. The user is asked to approve (in auto mode the app may approve without asking, and in bypass permissions mode it does not ask).

```yaml
{
  "type": "object",
  "properties": {
    "url": {
      "description": "The bound pull request's URL, as get_status reports it.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__bind_pr`

Bind this session to a PR the PR bar did not pick up (fork remote, GitHub Enterprise host, PR opened elsewhere) by its URL. The repository must be this checkout's origin or one the user's sessions already have a PR bound from. Restores a dismissed open PR. The user is asked to approve (in auto mode the app may approve without asking, judging from the conversation, except to restore a PR the user dismissed; in bypass permissions mode it does not ask), so bind only a PR the user asked you to track.

```yaml
{
  "type": "object",
  "properties": {
    "url": {
      "description": "The pull request URL, e.g. https://github.com/owner/repo/pull/123.",
      "type": "string"
    },
    "_consent": {
      "description": "Set by the app. Do not set it.",
      "type": "string"
    }
  },
  "required": [
    "url"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__set_auto_merge`

Enable or disable GitHub auto-merge on the bound PR at url (github.com only). Enabling lands code without another look, so the user is asked to approve (in auto mode the app may approve without asking, and in bypass permissions mode it does not ask); only call it when the user asked for auto-merge. Disabling also leaves a merge queue.

```yaml
{
  "type": "object",
  "properties": {
    "enabled": {
      "description": "true to enable auto-merge, false to disable it.",
      "type": "boolean"
    },
    "merge_method": {
      "type": "string",
      "enum": [
        "squash",
        "merge",
        "rebase"
      ],
      "description": "How GitHub merges when enabling: "squash" (default), "merge" or "rebase". Ignored on merge-queue branches, which use the queue's method."
    },
    "url": {
      "description": "The bound pull request's URL, as get_status reports it.",
      "type": "string"
    }
  },
  "required": [
    "enabled",
    "url"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__set_monitor`

Set this session's CI monitor switches for its bound, open PR. auto_fix: the app wakes this session with a `<ci-monitor-event>` on CI failures, merge conflicts and review comments; it can be turned on only for a PR that the user's GitHub account (the one gh is signed in with) opened and whose base repository that account can push to. address_comments must equal auto_fix on this machine. auto_archive_on_close: archive this session once the PR merges or closes. Pass only the switches to change, and the PR's url with auto_fix. The user is asked to approve each call (in auto mode the app may approve without asking, and in bypass permissions mode it does not ask), so only call it when the user asked for that switch.

```yaml
{
  "type": "object",
  "properties": {
    "auto_fix": {
      "description": "Wake this session on CI failures, merge conflicts and review comments.",
      "type": "boolean"
    },
    "address_comments": {
      "description": "Review-comment delivery. On this machine it is the same switch as auto_fix and must equal it when passed.",
      "type": "boolean"
    },
    "auto_archive_on_close": {
      "description": "Archive this session once its PR merges or closes.",
      "type": "boolean"
    },
    "url": {
      "description": "The bound pull request's URL, as get_status reports it. Required with auto_fix.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_pr__unbind_pr`

Dismiss the bound PR at url from this session's PR bar (the bar's ×): the monitor stops watching it; bind_pr restores it. The user is asked to approve (in auto mode the app may approve without asking, and in bypass permissions mode it does not ask).

```yaml
{
  "type": "object",
  "properties": {
    "url": {
      "description": "The bound pull request's URL, as get_status reports it.",
      "type": "string"
    }
  },
  "required": [
    "url"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
