# MCP Server: `ccd_sidebar`

#### `mcp__ccd_sidebar__create_group`

Create a custom sidebar group and return its id. The group starts empty; file sessions into it with move_sessions. Group names are the user's own labels — use the name they asked for, and prefer moving sessions into an existing group (list_groups) over creating a near-duplicate.

```yaml
{
  "type": "object",
  "properties": {
    "name": {
      "description": "Display name (1–200 characters).",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__delete_group`

Delete a custom sidebar group. Its sessions are not touched — they fall back to Ungrouped. In default mode the app asks the user to approve each call; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks. Only call it when the user asked to remove that group.

```yaml
{
  "type": "object",
  "properties": {
    "group_id": {
      "description": "Group id from list_groups.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__list_groups`

List the user's custom sidebar groups in the Code tab, in sidebar order.

Returns a JSON array of {id, name, session_count, order}. `session_count` counts the local Code sessions filed under the group (a pinned session keeps its group). Use the ids with move_sessions / rename_group / delete_group, or match list_sessions' `group.id`. Fails while no app window has reported groups yet — that is unknown, not empty.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__mark_completed`

Acknowledge a session's "needs input" or "failed" sidebar dot so it reads as completed ("self" for this session), the same as the row menu's "Mark as completed". The dot comes back on its own if the session later needs attention again. Does not archive or stop anything.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__move_sessions`

File one or more sessions under a custom sidebar group, or pass group_id null to move them back to Ungrouped. Accepts up to 100 session ids from list_sessions ("self" for this session). Moving any session but this one asks the user first in default mode. Moving a pinned session into a group unpins it so the move is visible; moving to Ungrouped keeps a pin. If the sidebar is not grouped in a way that shows custom groups, it switches to one that does.

```yaml
{
  "type": "object",
  "properties": {
    "session_ids": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Session ids from list_sessions ("self" for this session)."
    },
    "group_id": {
      "description": "Destination group id from list_groups, or null for Ungrouped."
    }
  },
  "required": [
    "session_ids",
    "group_id"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__rename_group`

Rename a custom sidebar group. In default mode the app asks the user to approve each rename; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks.

```yaml
{
  "type": "object",
  "properties": {
    "group_id": {
      "description": "Group id from list_groups.",
      "type": "string"
    },
    "name": {
      "description": "New display name (1–200 characters).",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__set_pinned`

Pin or unpin a session in the Code-tab sidebar ("self" for this session). A pinned session is shown under Pinned above every group and is kept out of automatic archiving.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode.",
      "type": "string"
    },
    "pinned": {
      "type": "boolean"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__set_unread`

Mark a session unread (blue dot) or read in the sidebar ("self" for this session). Marking read also clears a dot the user set by hand.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode.",
      "type": "string"
    },
    "unread": {
      "type": "boolean"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__set_view`

Change how the Code-tab sidebar lists sessions — the same settings as its filter menu. Pass only the fields to change:
- group_by: "date" | "project" | "state" | "custom" | "none" ("project" groups by folder; "state" needs the status filter at "active" and sets it)
- status: "active" | "archived" | "all"
- sort_by: "recency" | "alpha" | "created" (recency = last activity, alpha = name, created = date created)
- last_activity: 0 | 1 | 3 | 7 | 30 days (0 = all; only applied while group_by is "state")

Returns the settings as they stand afterwards.

```yaml
{
  "type": "object",
  "properties": {
    "group_by": {
      "type": "string",
      "enum": [
        "date",
        "project",
        "state",
        "custom",
        "none"
      ]
    },
    "status": {
      "type": "string",
      "enum": [
        "active",
        "archived",
        "all"
      ]
    },
    "sort_by": {
      "type": "string",
      "enum": [
        "recency",
        "alpha",
        "created"
      ]
    },
    "last_activity": {
      "type": "number"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__create_group`

Create a custom sidebar group and return its id. The group starts empty; file sessions into it with move_sessions. Group names are the user's own labels — use the name they asked for, and prefer moving sessions into an existing group (list_groups) over creating a near-duplicate.

```yaml
{
  "type": "object",
  "properties": {
    "name": {
      "description": "Display name (1–200 characters).",
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__create_section`

Create a sidebar section the user can file sessions under (the same record as create_group: a custom group, shown as its own headed section where the sidebar lays sessions out in sections) and return its id. It starts empty; file sessions into it with move_sessions (section_id). Prefer an existing section (list_sections) over a near-duplicate, and use the name the user asked for.

```yaml
{
  "type": "object",
  "properties": {
    "name": {
      "description": "Display name (1–200 characters).",
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__delete_group`

Delete a custom sidebar group. Its sessions are not touched — they fall back to Ungrouped. In default mode the app asks the user to approve each call; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks. Only call it when the user asked to remove that group.

```yaml
{
  "type": "object",
  "properties": {
    "group_id": {
      "description": "Group id from list_groups.",
      "type": "string"
    }
  },
  "required": [
    "group_id"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__delete_section`

Delete a section you or the user created (kind "manual" in list_sections); its sessions move back to Sessions (Ungrouped) and nothing else is deleted. Built-ins cannot be deleted. Gated exactly as delete_group: only call it when the user asked to remove that section.

```yaml
{
  "type": "object",
  "properties": {
    "section_id": {
      "description": "Section id from list_sections.",
      "type": "string"
    }
  },
  "required": [
    "section_id"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__list_sections`

List the Code-tab sidebar's sections in order: the built-in sections (ids "pinned", "routines" for scheduled tasks, and "sessions") plus one section per custom group (kind "manual"; its id is the group's id, so list_groups ids work here too).

Returns a JSON array of {id, kind, name, order, session_count, group_by, sort_by, ascending, collapsed, shown}. Built-ins have an empty name (the app labels them). shown is false for a section the user has switched off: the sidebar does not draw it, so don't point the user at it. Fails while no app window is open.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__mark_completed`

Acknowledge a session's "needs input" or "failed" sidebar dot so it reads as completed ("self" for this session), the same as the row menu's "Mark as completed". The dot comes back on its own if the session later needs attention again. Does not archive or stop anything.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode.",
      "type": "string"
    }
  },
  "required": [
    "session_id"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__move_sessions`

File one or more sessions under a custom sidebar group, or pass group_id null to move them back to Ungrouped. Accepts up to 100 session ids from list_sessions ("self" for this session). Moving any session but this one asks the user first in default mode. Moving a pinned session into a group unpins it so the move is visible; moving to Ungrouped keeps a pin. If the sidebar is not grouped in a way that shows custom groups, it switches to one that does. section_id may be passed instead of group_id: a section from list_sections that you or the user created (its id is its group's), or "sessions" for Ungrouped.

```yaml
{
  "type": "object",
  "properties": {
    "session_ids": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Session ids from list_sessions ("self" for this session)."
    },
    "group_id": {
      "description": "Destination group id from list_groups, or null for Ungrouped. Optional when section_id is given."
    },
    "section_id": {
      "description": "Destination section id from list_sections (a "manual" section), or "sessions" for Ungrouped. Use instead of group_id.",
      "type": "string"
    }
  },
  "required": [
    "session_ids"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__rename_group`

Rename a custom sidebar group. In default mode the app asks the user to approve each rename; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks.

```yaml
{
  "type": "object",
  "properties": {
    "group_id": {
      "description": "Group id from list_groups.",
      "type": "string"
    },
    "name": {
      "description": "New display name (1–200 characters).",
      "type": "string"
    }
  },
  "required": [
    "group_id",
    "name"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__rename_section`

Rename a section you or the user created (kind "manual" in list_sections); the built-in sections cannot be renamed. Asks the user exactly as rename_group does.

```yaml
{
  "type": "object",
  "properties": {
    "section_id": {
      "description": "Section id from list_sections.",
      "type": "string"
    },
    "name": {
      "description": "New display name (1–200 characters).",
      "type": "string"
    }
  },
  "required": [
    "section_id",
    "name"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__set_pinned`

Pin or unpin a session in the Code-tab sidebar ("self" for this session). A pinned session is shown under Pinned above every group and is kept out of automatic archiving.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode.",
      "type": "string"
    },
    "pinned": {
      "type": "boolean"
    }
  },
  "required": [
    "session_id",
    "pinned"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__set_unread`

Mark a session unread (blue dot) or read in the sidebar ("self" for this session). Marking read also clears a dot the user set by hand.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode.",
      "type": "string"
    },
    "unread": {
      "type": "boolean"
    }
  },
  "required": [
    "session_id",
    "unread"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__set_view`

Change how the Code-tab sidebar lists sessions — the same settings as its filter menu. Pass only the fields to change:
- group_by: "date" | "project" | "state" | "custom" | "none" ("project" groups by folder, or by environment where the sidebar lays sessions out in sections; "custom" is refused in that layout, whose groups are always their own sections; "state" needs the status filter at "active" and sets it)
- status: "active" | "archived" | "all" (only "active" where the sidebar lays sessions out in sections: archived sessions are on the Sessions page there, and another value is refused)
- sort_by: "recency" | "alpha" | "created" (recency = last activity, alpha = name, created = date created)
- last_activity: 0 | 1 | 3 | 7 | 30 days (0 = all; only applied while group_by is "state"; refused in the sections layout, which shows every age)
- section_id: optional, from list_sections. Absent or "sessions" changes the whole list as above. A section you or the user created ("manual") and the built-in section with id "routines" take their own group_by ("date" | "state" | "none"; "project" is refused there, it groups the whole column) and sort_by, and in the sections layout list their rows that way. The built-in section with id "pinned" saves group_by and sort_by but does not apply them to its list. status / last_activity are refused with any section_id but "sessions". The result carries section_shown: false when the user has that section switched off.

Returns the settings as they stand afterwards.

```yaml
{
  "type": "object",
  "properties": {
    "group_by": {
      "type": "string",
      "enum": [
        "date",
        "project",
        "state",
        "custom",
        "none"
      ]
    },
    "status": {
      "type": "string",
      "enum": [
        "active",
        "archived",
        "all"
      ]
    },
    "sort_by": {
      "type": "string",
      "enum": [
        "recency",
        "alpha",
        "created"
      ]
    },
    "last_activity": {
      "type": "number"
    },
    "section_id": {
      "description": "Optional section id from list_sections.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
