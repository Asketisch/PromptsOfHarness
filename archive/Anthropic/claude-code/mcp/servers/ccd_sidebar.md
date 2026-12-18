# MCP Server: `ccd_sidebar`

#### `mcp__ccd_sidebar__create_group`

Same as create_section. The sidebar calls these "sections": use that word with the user, and prefer that tool.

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

Create a sidebar section to file sessions under and return its id. It starts empty; file sessions into it with move_sessions. If a section already has that name, its id comes back with existed: true and nothing is created. Use the name the user asked for, and prefer an existing section (list_sections) over a near-duplicate. An older sidebar without sections switches its Group by to show it.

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

Same as delete_section; the sessions are kept. The sidebar calls these "sections": use that word with the user, and prefer that tool. In default mode the app asks the user to approve each call; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks. Only call it when the user asked to remove that section.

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

Delete a section you or the user created (kind "manual" in list_sections); its sessions go back among the other sessions and nothing else is deleted. Built-ins cannot be deleted. In default mode the app asks the user to approve each call; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks. Only call it when the user asked to remove that section.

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

#### `mcp__ccd_sidebar__list_groups`

List the sections the user or you made in the Code-tab sidebar, in sidebar order. The sidebar calls these "sections": use that word with the user, and prefer list_sections, which also tells which are hidden.

Returns a JSON array of {id, name, session_count, order}. `session_count` counts the local Code sessions filed there, pinned and archived ones included. Cloud sessions and terminal sessions that the app has not taken over are not counted, so one with 0 can still hold some. The ids match list_sessions' `group.id`. Fails while no app window has reported them yet — that is unknown, not empty.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__list_sections`

List the Code-tab sidebar's sections in order: the built-in ones (ids "pinned", "routines" for scheduled tasks, and "sessions", the list of all other sessions, headed Recents or by its grouping) plus each section the user or you made (kind "manual"; list_groups gives the same ids).

Returns a JSON array of {id, kind, name, order, collapsed, shown} with the view in set_view's words (sort_by "user_order": the user dragged the rows into place) and, for manual sections only, session_count. Built-ins have an empty name (the app labels them). shown is false for a section that is switched off or that this sidebar lacks, so don't point the user at it; only the user can file into, rename, delete or show a hidden manual section. An empty section can also be out of sight while show_empty_groups is false. Fails while no app window is open.

```yaml
{
  "type": "object",
  "properties": {},
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_sidebar__mark_completed`

Acknowledge a session's "needs input" or "failed" sidebar dot so it reads as completed ("self" for this session), the same as the row menu's "Mark as completed". The dot comes back if the session needs attention again. Refused, as in the menu, while the session works or a prompt waits for the user, so "self" rarely applies. Also clears an unread dot; does not archive or stop anything.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode; do it only when the user asked.",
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

File sessions under a sidebar section that you or the user made (section_id from list_sections; group_id takes the same ids), or take them out of theirs (section_id "sessions", or group_id null). Accepts up to 100 session ids from list_sessions ("self" for this session). Moving any session but this one asks the user first in default mode; do it only when the user asked. Filing a pinned session unpins it so the move is visible; taking it out keeps the pin. Rows nested under a moved session go along; the user can file a nested row on its own from its menu, this tool can't. Archived sessions, scheduled task runs that nobody wrote in and a nested session named without its parent stay where they are: the rest move, and the result says which stayed. An older sidebar without sections switches its Group by to show the move.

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
      "description": "Destination id, or null to take the sessions out of their sections. Optional when section_id is given."
    },
    "section_id": {
      "description": "Destination section id from list_sections (a "manual" section), or "sessions" to take them out of their sections. Use instead of group_id.",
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

Same as rename_section. The sidebar calls these "sections": use that word with the user, and prefer that tool. In default mode the app asks the user to approve each call; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks. Only call it when the user asked to rename that section.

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

Rename a section you or the user created (kind "manual" in list_sections); the built-in ones cannot be renamed. In default mode the app asks the user to approve each call; in auto mode the permission classifier decides, and in bypass permissions mode nothing asks. Only call it when the user asked to rename that section.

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

Pin or unpin a session in the Code-tab sidebar ("self" for this session). A pinned session is listed with the pins, along with the sessions nested under it, and is kept out of automatic archiving. A scheduled task's run that nobody wrote in, or a side chat that has no sidebar row, can't be pinned.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode; do it only when the user asked.",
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

Mark a session unread (blue dot) or read in the sidebar ("self" for this session). Marking read also clears a dot the user set by hand. While a session works, its dot shows only once the turn ends.

```yaml
{
  "type": "object",
  "properties": {
    "session_id": {
      "description": "A sessionId from list_sessions, or the literal string "self" for this session. Changing another session asks the user first in default mode; do it only when the user asked.",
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

Change how the Code-tab sidebar lists sessions: its Group and sort menu. Pass only the fields to change:
- group_by: "date" | "state" (Status) | "project" (Folder) | "environment" | "none". It arranges the sessions outside the user's sections, which keep their own place.
- sort_by: "recency" (Last updated) | "created" | "alpha" (Name); ascending: true for oldest first or A to Z (send sort_by with it: the direction applies to whichever sort is set). A section in "user_order" keeps that order.
- show_metadata, show_empty_groups, show_side_chats: boxes of the Show menu. Only the user shows or hides Scheduled or a section.
- section_id: optional, from list_sections. A "manual" section, and "routines", take their own group_by ("date" | "state" | "none"), sort_by and ascending; a manual one show_metadata too. The result carries section_shown: false when that section is switched off.

The sidebar lists active sessions only; archived ones are on the Sessions page. group_by "custom", status and last_activity (days, 0 = all, with group_by "state") belong to an older sidebar without sections, which in turn refuses "environment", ascending and the Show boxes.  
Returns the settings as they stand afterwards; not_applied names what this window does not offer.

```yaml
{
  "type": "object",
  "properties": {
    "group_by": {
      "type": "string",
      "enum": [
        "date",
        "state",
        "project",
        "environment",
        "none",
        "custom"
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
    "ascending": {
      "type": "boolean"
    },
    "show_metadata": {
      "type": "boolean"
    },
    "show_empty_groups": {
      "type": "boolean"
    },
    "show_side_chats": {
      "type": "boolean"
    },
    "section_id": {
      "description": "Optional section id from list_sections.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
