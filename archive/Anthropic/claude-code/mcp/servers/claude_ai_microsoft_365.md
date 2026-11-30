# MCP Server: `claude_ai_Microsoft_365`

#### `mcp__claude_ai_Microsoft_365__chat_message_search`

Searches Microsoft Teams messages across every 1:1 chat, group chat, meeting chat, and Teams channel the signed-in user is a member of. Results include messages sent by ANY participant in those chats and channels, not only the signed-in user — call get_me first if you need to know who the signed-in user is. Filters: sender, recipient, send-date range, and attachments. Returns max 25 messages per request. Requires the ChannelMessage.Read.All permission (with Chat.Read); without it every call fails. If the response includes a final item with `nextOffset`, there are more results — pass that value as the `offset` parameter to fetch the next page. Always start with offset: 0. When a reliable total is available, that item also includes `totalResultCount` (the number of results across all pages).

```yaml
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "minLength": 1,
      "description": "Keywords to search message text, in Keyword Query Language (KQL): words, "quoted phrases", OR, NOT. Use '*' for NO keyword (any filters still apply). Do NOT put 'from:', 'to:', or date terms such as 'sent:' here; use sender, recipient, afterDateTime, and beforeDateTime instead."
    },
    "offset": {
      "type": "integer",
      "minimum": 0,
      "maximum": 1000,
      "description": "Starting index for pagination. Start at 0 and pass the `nextOffset` value from the prior response to fetch the next page. Default: 0"
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 25,
      "description": "Maximum number of results to return (default: 25, max: 25)"
    },
    "sender": {
      "type": "string",
      "description": "Filter by sender: email address, display name, or the part of the address before '@'"
    },
    "recipient": {
      "type": "string",
      "description": "Filter by recipient: email address, display name, or the part of the address before '@'. Channel posts have NO recipients, so this filter excludes them."
    },
    "afterDateTime": {
      "type": "string",
      "description": "Only messages sent at or after this date/time. A date alone starts at midnight; a time without a zone uses the user's mailbox time zone. Accepts natural language: 'yesterday', 'last week', 'March 15 2024', ISO dates, etc."
    },
    "beforeDateTime": {
      "type": "string",
      "description": "Only messages sent before this date/time. A date alone INCLUDES that whole day; a time without a zone uses the user's mailbox time zone. Accepts natural language: 'today', 'next month', ISO dates, etc."
    },
    "hasAttachment": {
      "type": "boolean",
      "description": "Filter messages with or without attachments"
    }
  },
  "required": [
    "query"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__find_meeting_availability`

Find available meeting times when all participants are free. Searches within specified date range and returns best time slots based on availability. Current user is automatically included as organizer. Returns max 50 suggestions ranked by confidence. The beforeDateTime and afterDateTime inputs must be formatted in UTC. Each meetingTimeSlot in the response carries a dateTime (wall-clock) paired with the timeZone it is expressed in (the user's Outlook mailbox time zone, or UTC when that is unavailable). nowDateTimeLocalized is the current time in that same zone. When outputting these times to the user, Claude should present the dateTime together with the timeZone shown; do not apply a further UTC-to-local conversion unless the user is known to be in a different zone. When Claude receives the result, nowDateTime represents the authoritative current time (Claude's system prompt may contain an inaccurate date relative to the user's locale). If nowDateTime reveals that Claude's understanding of 'now' differs significantly from the actual current time, and if this would change how relative time references in the user's request should be interpreted (e.g., 'tomorrow', 'later today', 'next week'), Claude should make a new API request with corrected UTC date/times. For example: if Claude's system prompt says today is January 1 and the user asks for 'tomorrow', Claude would initially search January 2. But if nowDateTime reveals it's actually 6:00 AM January 2 in the user's time zone, Claude should make a new request searching January 3 instead. If Graph could not read some participants' calendars, those emails are listed in unavailableParticipants and marked 'unknown' in each slot's attendeeAvailability; treat their availability as unconfirmed.

```yaml
{
  "type": "object",
  "properties": {
    "participants": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "minItems": 1,
      "description": "List of participant email addresses. The current user is automatically included as organizer"
    },
    "afterDateTime": {
      "type": "string",
      "format": "date-time",
      "description": "Start of time range to search for availability (ISO 8601 format in UTC: YYYY-MM-DDTHH:mm:ssZ)"
    },
    "beforeDateTime": {
      "type": "string",
      "format": "date-time",
      "description": "End of time range to search for availability (ISO 8601 format in UTC: YYYY-MM-DDTHH:mm:ssZ)"
    },
    "duration": {
      "type": "number",
      "minimum": 15,
      "maximum": 480,
      "default": 60,
      "description": "Meeting duration in minutes"
    },
    "maxCandidates": {
      "type": "number",
      "minimum": 1,
      "maximum": 50,
      "default": 3,
      "description": "Maximum number of time slots to return"
    },
    "isOrganizerOptional": {
      "type": "boolean",
      "default": false,
      "description": "Whether the organizer (current user) attendance is optional"
    }
  },
  "required": [
    "participants",
    "afterDateTime",
    "beforeDateTime"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__get_granted_scopes`

Return the Microsoft 365 (Microsoft Graph) delegated permissions, also called scopes, that Microsoft Entra currently grants this connector for the signed-in account, as a list of names such as Mail.Read. Use this when the user asks to test or verify the Microsoft 365 connection, asks what the connector is allowed to access for them, or is an administrator setting the connector up for their organization. If Microsoft will not issue a token for this account at all (for example, an administrator has not approved the app for the organization), the call fails with an error that says why, including the AADSTS error code and the Entra trace id an administrator can look up when Entra reported them. Read-only; takes no parameters.

```yaml
{
  "type": "object",
  "properties": {},
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__get_me`

Return the signed-in user's own Microsoft 365 profile (displayName, mail, userPrincipalName, id, jobTitle). Use this to learn who the current user is — for example, before filtering searches to 'my' messages or events, or when personalising a response. The mail field is the canonical primary SMTP address; it can be null for guest or unlicensed accounts, in which case userPrincipalName is the best available identifier.

```yaml
{
  "type": "object",
  "properties": {},
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_batch_delete_messages`

Move up to 50 messages to Deleted Items in one operation. This is a recoverable soft delete — permanent deletion is not supported — and the result records each message's previous folder so it can be restored. Messages already directly in Deleted Items are left untouched. Acts on your own mailbox (/me) ONLY: ids from a shared or delegated mailbox search (a mailboxOwnerEmail / ?owner=-suffixed result) are not reachable here and will be reported as not found. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageIds": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 512,
        "pattern": "^[A-Za-z0-9+/=_-]+$"
      },
      "minItems": 1,
      "maxItems": 50,
      "description": "Ids of the messages to move to Deleted Items (from outlook_email_search results against YOUR OWN mailbox — shared/delegated-mailbox ids are not reachable under /me and are reported as not found). Capped at 50."
    }
  },
  "required": [
    "messageIds"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_batch_modify_labels`

Add/remove labels (Outlook categories) across an explicit list of messages, and/or move them to a folder. Categories are read-modify-written per message; category and move outcomes are reported per message and independently. Trash-family destinations are rejected — this tool files, it does not delete. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageIds": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 512,
        "pattern": "^[A-Za-z0-9+/=_-]+$"
      },
      "minItems": 1,
      "maxItems": 5,
      "description": "The messages to relabel (max 5 per call)."
    },
    "addCategories": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255
      },
      "maxItems": 20,
      "description": "Category names to add to every listed message."
    },
    "removeCategories": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255
      },
      "maxItems": 20,
      "description": "Category names to remove from every listed message."
    },
    "moveToFolderId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "Optionally move every listed message to this folder. Trash-family destinations are rejected — this tool files, it does not delete."
    }
  },
  "required": [
    "messageIds"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_calendar_search`

Search Outlook calendar events with flexible filters. Returns event metadata (subject, time, attendees, etc) - use read_resource tool with returned URIs for full details. Each event's start/end are returned as {dateTime, timeZone} pairs where dateTime is a wall-clock string in the named timeZone (the user's Outlook mailbox time zone, or UTC when unavailable); present it together with the timeZone and do not re-interpret dateTime as UTC. Supports natural language dates like 'tomorrow', 'next week', 'July 4th 2024'. All filters use AND logic (must match ALL criteria). Date range: max 5 years, defaults to 1 year past to 1 year future. To search a delegated or shared calendar (e.g. an executive's calendar you have access to), pass calendarOwnerEmail with their email address. The query string is required. To search everything use the wildcard (*) operator. Returns max 25 events per request. If the response includes a final item with `nextOffset`, there are more results — pass that value as the `offset` parameter to fetch the next page. Always start with offset: 0. When a reliable total is available, that item also includes `totalResultCount` (the number of results across all pages).

```yaml
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "Text to search for in event subject, body, or location. Use '*' or omit for all events. Empty string returns all events."
    },
    "calendarName": {
      "type": "string",
      "description": "Name of specific calendar to search in (case-insensitive). Omit to search default calendar."
    },
    "calendarOwnerEmail": {
      "type": "string",
      "format": "email",
      "description": "Email address of another user whose calendar to search (for delegated/shared calendar access). Use when the user asks about someone else's calendar (e.g. an executive's calendar that an assistant has delegate access to). Omit to search your own calendars."
    },
    "organizer": {
      "type": "string",
      "description": "Email address (full or partial) of event organizer to filter by"
    },
    "attendee": {
      "type": "string",
      "description": "Email address (full or partial) of attendee to filter by. Matches any attendee in the event."
    },
    "afterDateTime": {
      "type": "string",
      "description": "Return events starting after this date/time. Accepts natural language: 'tomorrow', 'next Monday', 'July 4th 2024', ISO dates, etc. Default: 1 year ago"
    },
    "beforeDateTime": {
      "type": "string",
      "description": "Return events ending before this date/time. Accepts natural language: 'next week', 'December 31st', ISO dates, etc. Default: 1 year from now"
    },
    "order": {
      "type": "string",
      "enum": [
        "newest",
        "oldest"
      ],
      "description": "Sort results by event start time: 'newest' (latest start first) or 'oldest' (earliest start first). When omitted, results use Graph's default ordering (chronological earliest-first when any date/calendar/organizer/attendee filter is set; relevance-ranked for pure free-text `query`). Setting `order` always uses the date-range path, so results are bounded by afterDateTime/beforeDateTime (or the 1-year-each-way default)."
    },
    "offset": {
      "type": "number",
      "minimum": 0,
      "maximum": 1000,
      "description": "Number of results to skip for pagination. Start at 0 and pass the `nextOffset` value from the prior response to fetch the next page. Default: 0"
    },
    "limit": {
      "type": "number",
      "minimum": 1,
      "maximum": 25,
      "description": "Maximum number of events to return. Default: 10, Max: 25"
    }
  },
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_create_draft`

Create a draft email in the signed-in user's Outlook Drafts folder. All fields are optional on a draft (body and bodyType must be supplied together); use outlook_update_draft to fill in fields later and outlook_send_draft to send. For any message with paragraphs, lists, or links, pass HTML and set bodyType to 'html' so the formatting is preserved in Outlook. HTML bodies containing anything outside the outbound allowlist are rejected (not silently rewritten). Drafts created via Graph do not include the user's Outlook signature. If the organization uses a server-side signature service, leave the signature out of the body since it is applied at send time; otherwise append the signature only if the user supplies it. Total recipients across to/cc/bcc is capped at 50. The draft is stamped with the X-AI-Generated attribution header. Returns the draft's immutable message id and a webLink for opening it in Outlook. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "to": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "Recipient email addresses (optional on a draft)"
    },
    "cc": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "CC recipient email addresses"
    },
    "bcc": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "BCC recipient email addresses"
    },
    "subject": {
      "type": "string",
      "maxLength": 255,
      "description": "Email subject line (optional on a draft)"
    },
    "body": {
      "type": "string",
      "maxLength": 500000,
      "description": "Email body. For any message with paragraphs, lists, or links, pass HTML (each paragraph in <p>...</p>, line breaks as <br>) and set bodyType to 'html' so the formatting is preserved in Outlook. Optional on a draft."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "description": "Body content type. Use 'html' for any message that has paragraphs, lists, links, or emphasis. Required when body is supplied; rejected when body is omitted (same contract as outlook_update_draft — no implicit default). 'html' must use only the allowlist (headings, paragraphs, links, lists, b/i/strong/em/strike, code, tables, br/hr, div, pre); bodies containing anything else — scripts, iframes, event handlers, images, span/font/blockquote, comments or other <!...>/<?...?> markup — are rejected, not stripped."
    }
  },
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_create_event`

Create a calendar event on the signed-in user's Outlook calendar. If attendees are supplied, invitation emails are sent to each of them automatically. HTML bodies are sanitized before sending. Attendee count is capped at 50. Returns the event's immutable id and a webLink for opening it in Outlook. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "subject": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Event title/subject."
    },
    "start": {
      "type": "object",
      "properties": {
        "dateTime": {
          "type": "string",
          "pattern": '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d{1,7})?)?$'
        },
        "timeZone": {
          "type": "string",
          "minLength": 1,
          "description": "Time zone name. Accepts Windows time-zone names (e.g. 'Pacific Standard Time') or common IANA names (e.g. 'America/Los_Angeles'); IANA names are mapped to Windows names before sending."
        }
      },
      "required": [
        "dateTime",
        "timeZone"
      ],
      "additionalProperties": false,
      "description": "Event start as {dateTime, timeZone}. dateTime is ISO 8601 local time (no offset); timeZone is a Windows or common IANA name."
    },
    "end": {
      "type": "object",
      "properties": {
        "dateTime": {
          "type": "string",
          "pattern": '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d{1,7})?)?$'
        },
        "timeZone": {
          "type": "string",
          "minLength": 1,
          "description": "Time zone name. Accepts Windows time-zone names (e.g. 'Pacific Standard Time') or common IANA names (e.g. 'America/Los_Angeles'); IANA names are mapped to Windows names before sending."
        }
      },
      "required": [
        "dateTime",
        "timeZone"
      ],
      "additionalProperties": false,
      "description": "Event end as {dateTime, timeZone}. Must be after start."
    },
    "body": {
      "type": "string",
      "maxLength": 500000,
      "description": "Event body/description."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "default": "text",
      "description": "Body content type. 'html' is sanitized (scripts/iframes/event handlers stripped) before sending."
    },
    "attendees": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "email": {
            "type": "string",
            "format": "email"
          },
          "name": {
            "type": "string",
            "maxLength": 256
          },
          "type": {
            "type": "string",
            "enum": [
              "required",
              "optional",
              "resource"
            ],
            "default": "required",
            "description": "Attendee type; use 'resource' for rooms/equipment."
          }
        },
        "required": [
          "email"
        ],
        "additionalProperties": false
      },
      "maxItems": 50,
      "description": "Attendees. Each attendee receives an invitation email automatically. Use type 'resource' for rooms/equipment."
    },
    "location": {
      "type": "string",
      "maxLength": 512,
      "description": "Location display name."
    },
    "isOnlineMeeting": {
      "type": "boolean",
      "description": "If true, create a Teams meeting. Graph adds the join info to the event; this cannot be removed afterwards."
    },
    "showAs": {
      "type": "string",
      "enum": [
        "free",
        "tentative",
        "busy",
        "oof",
        "workingElsewhere"
      ],
      "description": "Free/busy status the event shows on the organizer's calendar."
    },
    "sensitivity": {
      "type": "string",
      "enum": [
        "normal",
        "personal",
        "private",
        "confidential"
      ]
    },
    "importance": {
      "type": "string",
      "enum": [
        "low",
        "normal",
        "high"
      ]
    },
    "responseRequested": {
      "type": "boolean",
      "description": "Whether attendees are asked to send a response."
    },
    "calendarId": {
      "anyOf": [
        {
          "type": "string",
          "const": ""
        },
        {
          "type": "string",
          "maxLength": 512,
          "pattern": "^[A-Za-z0-9+/=_-]+$"
        }
      ],
      "description": "Id of a non-default calendar to create the event in. Omit (or pass an empty string) for the signed-in user's default calendar."
    }
  },
  "required": [
    "subject",
    "start",
    "end"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_create_filter`

Create an inbox rule (mail filter) in the signed-in user's Outlook mailbox. The rule runs server-side on incoming inbox mail. Conditions: sender address, sender/subject contains, attachments, importance (at least one required). Actions: move or copy to a folder, apply labels (categories), mark as read, set importance, stop processing later rules (at least one required). Forwarding, redirecting, and deleting actions are deliberately not supported, and folder targets may not be Deleted Items, Junk, or recoverable-items folders. Unless a sequence is given, the rule is created with a high sequence so it is ordered after typical existing rules (Outlook numbers rules from 1); ordering among rules sharing that sequence is unspecified. Set sequence only when the user explicitly asks for rule ordering; stopProcessingRules is rejected when combined with an explicit sequence (it would let the rule suppress existing rules), and contains-condition strings must be selective (at least 2 characters including a letter or digit). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "displayName": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Name of the inbox rule."
    },
    "conditions": {
      "type": "object",
      "properties": {
        "fromAddresses": {
          "type": "array",
          "items": {
            "type": "string",
            "format": "email"
          },
          "minItems": 1,
          "maxItems": 50,
          "description": "Match messages from any of these exact sender addresses."
        },
        "senderContains": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1,
            "maxLength": 255
          },
          "minItems": 1,
          "maxItems": 20,
          "description": "Match when the sender's name or address contains any of these strings."
        },
        "subjectContains": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1,
            "maxLength": 255
          },
          "minItems": 1,
          "maxItems": 20,
          "description": "Match when the subject contains any of these strings."
        },
        "hasAttachments": {
          "type": "boolean",
          "const": true,
          "description": "true: match only messages with attachments. Omit to not filter on attachments. false is not accepted: Graph documents this predicate as true-only, and an ignored false would create a rule matching every message."
        },
        "importance": {
          "type": "string",
          "enum": [
            "low",
            "high"
          ],
          "description": "Match only messages with this importance (low or high; matching on the default 'normal' is not supported — it would match nearly all mail)."
        }
      },
      "additionalProperties": false,
      "description": "When the rule fires. At least one condition is required."
    },
    "actions": {
      "type": "object",
      "properties": {
        "moveToFolderId": {
          "type": "string",
          "minLength": 1,
          "maxLength": 512,
          "description": "Move the message to this folder (folder id from the Outlook folder resource). Deleted Items, Junk, and recoverable-items folders are not allowed."
        },
        "copyToFolderId": {
          "type": "string",
          "minLength": 1,
          "maxLength": 512,
          "description": "Copy the message to this folder (folder id). Deleted Items, Junk, and recoverable-items folders are not allowed."
        },
        "assignCategories": {
          "type": "array",
          "items": {
            "type": "string",
            "minLength": 1,
            "maxLength": 255
          },
          "minItems": 1,
          "maxItems": 20,
          "description": "Apply these Outlook category names to the message (categories can be managed with the category tools where available, or in Outlook settings)."
        },
        "markAsRead": {
          "type": "boolean",
          "description": "Mark the message as read."
        },
        "markImportance": {
          "type": "string",
          "enum": [
            "low",
            "normal",
            "high"
          ],
          "description": "Set the message's importance."
        },
        "stopProcessingRules": {
          "type": "boolean",
          "description": "Stop evaluating later rules when this rule matches."
        }
      },
      "additionalProperties": false,
      "description": "What the rule does. At least one action is required."
    },
    "sequence": {
      "type": "integer",
      "minimum": 1,
      "maximum": 1000,
      "description": "Rule execution order — lower runs first. Omit to order the rule after typical existing rules (an effectively-last sequence is sent; ordering among rules sharing it is unspecified)."
    },
    "isEnabled": {
      "type": "boolean",
      "default": true,
      "description": "Whether the rule is active on creation."
    }
  },
  "required": [
    "displayName",
    "conditions",
    "actions"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_create_label`

Create a label in the signed-in user's Outlook mailbox. Outlook labels are categories — colored tags that can be applied to messages (and events) without moving them — not folders. The label is created in the mailbox's master category list with an optional color. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "displayName": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Name of the label (Outlook category) to create. Must be unique in the mailbox."
    },
    "color": {
      "type": "string",
      "enum": [
        "red",
        "orange",
        "brown",
        "yellow",
        "green",
        "teal",
        "olive",
        "blue",
        "purple",
        "cranberry",
        "steel",
        "darkSteel",
        "gray",
        "darkGray",
        "black",
        "darkRed",
        "darkOrange",
        "darkBrown",
        "darkYellow",
        "darkGreen",
        "darkTeal",
        "darkOlive",
        "darkBlue",
        "darkPurple",
        "darkCranberry"
      ],
      "description": "Optional label color. Omit for no color. One of: red, orange, brown, yellow, green, teal, olive, blue, purple, cranberry, steel, darkSteel, gray, darkGray, black, darkRed, darkOrange, darkBrown, darkYellow, darkGreen, darkTeal, darkOlive, darkBlue, darkPurple, darkCranberry"
    }
  },
  "required": [
    "displayName"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_create_reply_all_draft`

Create a reply-all draft threaded into an existing message's conversation. The draft is created in the signed-in user's Drafts folder with the original sender and all other recipients in To and Cc, the quoted original body, and the conversation id and reference headers set so the eventual reply threads correctly. Supply body + bodyType to prepend formatted reply content above the quoted original (for any message with paragraphs, lists, or links, pass HTML and set bodyType to 'html'); or supply comment for a one-line plain-text note. Nothing is sent; use outlook_update_draft to edit further and outlook_send_draft to send. Returns the draft's immutable message id and a webLink. The draft is stamped with the X-AI-Generated attribution header. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the message to reply to (as returned by outlook_email_search or the read resource tool)."
    },
    "comment": {
      "type": "string",
      "maxLength": 10000,
      "description": "Optional plain-text note prepended above the quoted original. For formatted content use body + bodyType instead."
    },
    "body": {
      "type": "string",
      "maxLength": 500000,
      "description": "Reply body to prepend above the quoted original. For any message with paragraphs, lists, or links, pass HTML (each paragraph in <p>...</p>, line breaks as <br>) and set bodyType to 'html' so the formatting is preserved in Outlook. Mutually exclusive with comment."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "description": "Body content type. Use 'html' for any message that has paragraphs, lists, links, or emphasis. Required when body is supplied; rejected when body is omitted. 'html' must use only the allowlist (headings, paragraphs, links, lists, b/i/strong/em/strike, code, tables, br/hr, div, pre); bodies containing anything else (scripts, iframes, event handlers, images, span/font/blockquote, comments or other <!...>/<?...?> markup) are rejected, not stripped."
    }
  },
  "required": [
    "messageId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_create_reply_draft`

Create a reply draft threaded into an existing message's conversation. The draft is created in the signed-in user's Drafts folder with the original sender in To, the quoted original body, and the conversation id and reference headers set so the eventual reply threads correctly. Supply body + bodyType to prepend formatted reply content above the quoted original (for any message with paragraphs, lists, or links, pass HTML and set bodyType to 'html'); or supply comment for a one-line plain-text note. Nothing is sent; use outlook_update_draft to edit further and outlook_send_draft to send. Returns the draft's immutable message id and a webLink. The draft is stamped with the X-AI-Generated attribution header. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the message to reply to (as returned by outlook_email_search or the read resource tool)."
    },
    "comment": {
      "type": "string",
      "maxLength": 10000,
      "description": "Optional plain-text note prepended above the quoted original. For formatted content use body + bodyType instead."
    },
    "body": {
      "type": "string",
      "maxLength": 500000,
      "description": "Reply body to prepend above the quoted original. For any message with paragraphs, lists, or links, pass HTML (each paragraph in <p>...</p>, line breaks as <br>) and set bodyType to 'html' so the formatting is preserved in Outlook. Mutually exclusive with comment."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "description": "Body content type. Use 'html' for any message that has paragraphs, lists, links, or emphasis. Required when body is supplied; rejected when body is omitted. 'html' must use only the allowlist (headings, paragraphs, links, lists, b/i/strong/em/strike, code, tables, br/hr, div, pre); bodies containing anything else (scripts, iframes, event handlers, images, span/font/blockquote, comments or other <!...>/<?...?> markup) are rejected, not stripped."
    }
  },
  "required": [
    "messageId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_delete_draft`

Move a draft in the signed-in user's Outlook mailbox to Deleted Items (recoverable). Refuses to act on a message that is not a draft. Returns success if the draft is already gone. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the draft message to delete (as returned by outlook_create_draft)."
    }
  },
  "required": [
    "messageId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_delete_event`

Delete a calendar event from the signed-in user's own calendar. If the user is the organizer, a cancellation email is sent to any attendees (with the optional comment); if the user is an attendee, the event is removed from their own calendar only. The event moves to Deleted Items (recoverable), but the cancellation email cannot be unsent. Returns success if the event is not in the user's calendar (including already gone). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "eventId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the event to delete (as returned by outlook_create_event or outlook_calendar_search). For recurring events, pass the series-master id to cancel the whole series, or an individual occurrence id to cancel one occurrence."
    },
    "comment": {
      "type": "string",
      "maxLength": 1024,
      "description": "Optional plain-text note included in the cancellation email to attendees. Only used when the signed-in user is the organizer."
    }
  },
  "required": [
    "eventId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_delete_filter`

Delete an inbox rule (filter) by id. Destructive for automation only — it removes the rule, never mail. Deleting an id that no longer exists succeeds with nothing to do (idempotent per id). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "ruleId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the inbox rule to delete (a messageRule id — from the rule-creation tool where available, or GET /me/mailFolders/inbox/messageRules)."
    }
  },
  "required": [
    "ruleId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_delete_label`

Delete a label: remove a category from the master list (messages keep their existing category strings — only the definition goes), or delete an EMPTY mail folder (a folder with messages or subfolders is refused — move or empty it first; folder deletes need the Mail.ReadWrite scope at call time). Deleting an id that no longer exists succeeds with nothing to do. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "kind": {
      "type": "string",
      "enum": [
        "category",
        "folder"
      ],
      "description": "What the label is: an Outlook category (removes the tag definition only) or a mail folder (must be empty)."
    },
    "labelId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The category id (from outlook_create_label) or mail folder id."
    }
  },
  "required": [
    "kind",
    "labelId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_email_search`

Search Outlook mail by text, sender, recipient, date, folder or shared mailbox. Read full emails with the read_resource tool on the returned URIs. Filters combine with AND, except three combinations that are rejected. When a request would need one, drop a parameter instead of sending it. (1) `order: "oldest"` with `query` or `recipient`. For the earliest, drop `order` and compare dates across all pages. `order: "newest"` with either is accepted but not applied: for the latest emails about a topic send `query` (add `afterDateTime` only if the user gave a time window; never invent an old date) and sort the returned dates yourself, checking later pages. (2) With `folderName`: a date (`afterDateTime`/`beforeDateTime`) together with `query` or `recipient`. In the user's own mailbox, omit `folderName`, search all folders, and tell the user you did. (3) With `mailboxOwnerEmail`: any `recipient`, or `query` together with `sender` or a date. Keep `mailboxOwnerEmail` (and any `folderName`), drop `recipient` and `query`, send any `sender`/date filters, and check the returned subjects and recipients; retry with `query` alone (no `sender` or dates) only if nothing useful comes back. For 'emails I sent to X' or 'the last thing I emailed X', send `recipient` with no `folderName` or `order`, keep hits whose `sender` is the user or starts with `/O=`, pick the newest, and narrow with `afterDateTime` if the page is full. Send at least one of `query`, `sender`, `recipient`, a date, `folderName`, `mailboxOwnerEmail` or `order`; for the newest Inbox emails, send `order: "newest"` alone. If the response includes a final item with `nextOffset`, there are more results — pass that value as the `offset` parameter to fetch the next page. Always start with offset: 0. When a reliable total is available, that item also includes `totalResultCount` (the number of results across all pages). If the final item includes `nextCursor` instead of `nextOffset`, pass that value as the `cursor` parameter (and omit `offset`). Always start with no cursor.

```yaml
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "description": "Text to search for in email subject, body, or attachments. Omit it, or send '*', to search by the other parameters only. The text must have balanced ( ) and an even number of " — wrap a phrase in double quotes (e.g. '"thanks :)"') to search literal parentheses — unless it is sent with `folderName` or `mailboxOwnerEmail` and no `sender` or `recipient`; then it is not checked and its double quotes are removed. Refused with `order: "oldest"` (leave out `order`), with a date when `folderName` or `mailboxOwnerEmail` is set, and with `sender` when `mailboxOwnerEmail` is set; then leave out `query` in a shared mailbox, `folderName` in the user's own."
    },
    "folderName": {
      "type": "string",
      "description": "Name of a specific Outlook mail folder to search in (case-insensitive). Common folders 'Inbox', 'Sent Items', 'Drafts', 'Deleted Items', 'Archive', 'Junk Email', 'Outbox' are recognized directly (locale-independent; works for delegated mailboxes). Any other name is looked up by enumerating the mailbox's folders. Use ONLY when the user explicitly names a mail folder. Do NOT use this to filter by a person's name — use 'sender' or 'recipient' instead. Omit to search all folders (with `order`, see its Inbox default). With it, a date (`afterDateTime`/`beforeDateTime`) is refused if `query` or `recipient` is also sent: in the user's own mailbox, leave out `folderName` then."
    },
    "mailboxOwnerEmail": {
      "type": "string",
      "format": "email",
      "description": "Email address of a shared mailbox or another user's mailbox you have delegated access to. Omit to search your own mailbox. Requires Mail.Read.Shared permission. Refused with any `recipient`, and with `query` plus `sender` or a date: keep this and leave out `recipient`, and `query` when a `sender` or date is sent."
    },
    "sender": {
      "type": "string",
      "description": "Sender to filter by: an email address, a domain, or a full display name. With `folderName`, `mailboxOwnerEmail` or `order` and no `query` or `recipient`, it matches any part of the sender's email address and never a display name. Otherwise it goes to the search index, where a full address or the full display name is the safest form and a fragment such as the first letters of an address may not match. A full address can miss some mail from someone in the user's own organization. If results from the user's own mailbox look incomplete, also try the display name without `folderName` and `order`; in a shared mailbox only the address form works. With `mailboxOwnerEmail`, it is refused together with `query`: leave out `query`."
    },
    "recipient": {
      "type": "string",
      "description": "Email address of a recipient to filter by. Matches TO, CC, or BCC recipients. Without `folderName` it searches every folder, including Sent Items. Refused with `mailboxOwnerEmail` (leave out `recipient`), with `order: "oldest"` (leave out `order`), and with a date when `folderName` is set (leave out `folderName`)."
    },
    "afterDateTime": {
      "type": "string",
      "description": "Return emails received after this date/time. Accepts natural language: 'yesterday', 'last week', 'March 15 2024', ISO dates, etc. With `folderName` or `mailboxOwnerEmail`, it is refused together with `query` or `recipient`: keep the date and leave out `folderName` (own mailbox) or `query`/`recipient` (shared mailbox)."
    },
    "beforeDateTime": {
      "type": "string",
      "description": "Return emails received before this date/time. Accepts natural language: 'today', 'next month', ISO dates, etc. With `folderName` or `mailboxOwnerEmail`, it is refused together with `query` or `recipient`: keep the date and leave out `folderName` (own mailbox) or `query`/`recipient` (shared mailbox)."
    },
    "order": {
      "type": "string",
      "enum": [
        "newest",
        "oldest"
      ],
      "description": "Sort results by received date: 'newest' (most recent first) or 'oldest' (earliest first). Without `query` or `recipient`, it sorts the Inbox unless `folderName` names another folder (e.g. 'Sent Items'); with them, see the tool description. When omitted, a `folderName` or `mailboxOwnerEmail` search without `query` or `recipient` returns newest first; other searches are not guaranteed to be in date order. `"oldest"` is refused with `query` or `recipient`: leave out `order` then."
    },
    "offset": {
      "type": "number",
      "minimum": 0,
      "maximum": 1000,
      "description": "Number of results to skip; see the paging note in the tool description. Default: 0. Ignored when `cursor` is set, and ignored by searches in a folder or shared mailbox that include `query` or `recipient`, which page by `cursor`."
    },
    "cursor": {
      "type": "string",
      "description": "Opaque pagination cursor returned in a prior response as `nextCursor`. Pass it back unchanged to fetch the next page; other parameters, including `limit`, are ignored when set."
    },
    "limit": {
      "type": "number",
      "minimum": 1,
      "maximum": 25,
      "description": "Maximum number of emails to return. Default: 10, Max: 25"
    }
  },
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_find_available_time`

Find open time slots for a meeting between the signed-in user and the given participants. Searches the given UTC date range and returns up to maxCandidates slots ranked by confidence. Each returned slot's start and end are {dateTime, timeZone} objects in exactly the shape event creation accepts, so if outlook_create_event is available a chosen slot can be passed straight to it. Inputs are UTC. Each output slot's dateTime is a wall-clock time in the paired timeZone (the user's Outlook mailbox zone, or UTC when that is unavailable); present dateTime together with its timeZone and do not apply a further UTC-to-local conversion unless the user is known to be in a different zone. The result's nowDateTime is the authoritative current time; if it differs materially from Claude's assumed 'now', re-issue the search with corrected dates before interpreting relative references like 'tomorrow'. Suggestions are NOT confined to working hours (activityDomain is unrestricted, not the Graph default of 'work'), so filter out-of-hours slots yourself if appropriate. If Graph could not read some participants' calendars, those emails are listed in unavailableParticipants and marked 'unknown' in each slot's attendeeAvailability; treat their availability as unconfirmed.

```yaml
{
  "type": "object",
  "properties": {
    "participants": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "default": [],
      "description": "Participant email addresses (max 50). The signed-in user is always included as organizer. Omit or pass an empty list to search the organizer's own availability."
    },
    "afterDateTime": {
      "type": "string",
      "format": "date-time",
      "description": "Start of the search range (ISO 8601 UTC: YYYY-MM-DDTHH:mm:ssZ)"
    },
    "beforeDateTime": {
      "type": "string",
      "format": "date-time",
      "description": "End of the search range (ISO 8601 UTC: YYYY-MM-DDTHH:mm:ssZ)"
    },
    "durationMinutes": {
      "type": "integer",
      "minimum": 15,
      "maximum": 480,
      "default": 60,
      "description": "Meeting duration in minutes"
    },
    "maxCandidates": {
      "type": "integer",
      "minimum": 1,
      "maximum": 50,
      "default": 10,
      "description": "Maximum number of time slots to return"
    },
    "isOrganizerOptional": {
      "type": "boolean",
      "default": false,
      "description": "Whether the organizer (signed-in user) attendance is optional"
    }
  },
  "required": [
    "afterDateTime",
    "beforeDateTime"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_forward_mail`

Forward an existing message from the signed-in user's Outlook mailbox to the given recipients, with an optional plain-text note prepended. The original message body is forwarded immediately and a copy is saved to Sent Items. Messages with attachments cannot be forwarded. Recipients are capped at 50. The forwarded message is stamped with the X-AI-Generated attribution header. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the message to forward (as returned by outlook_email_search or the read resource tool)."
    },
    "to": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "minItems": 1,
      "maxItems": 50,
      "description": "Recipient email addresses to forward the message to"
    },
    "comment": {
      "type": "string",
      "maxLength": 10000,
      "description": "Optional plain-text note prepended above the forwarded message."
    }
  },
  "required": [
    "messageId",
    "to"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_modify_labels`

Add/remove labels (Outlook categories) on a single message, and/or move it to a folder. Categories are read-modify-written so tags applied in Outlook are never clobbered. Trash-family move destinations are rejected — this tool files, it does not delete. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the message to relabel."
    },
    "addCategories": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255
      },
      "maxItems": 20,
      "description": "Category names to add (by displayName; case-insensitive, existing tags are not duplicated)."
    },
    "removeCategories": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255
      },
      "maxItems": 20,
      "description": "Category names to remove (case-insensitive; names not on the message are reported, not errors)."
    },
    "moveToFolderId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "Optionally move the message to this folder (when the 'label' is a folder). Trash-family destinations are rejected — this tool files, it does not delete."
    }
  },
  "required": [
    "messageId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_modify_thread_labels`

Add/remove labels (Outlook categories) across every message of a conversation, and/or move the whole thread to a folder. Categories are read-modify-written per message; category and move outcomes are reported per message and independently (a move can fail where the relabel succeeded). Trash-family destinations are rejected — this tool files, it does not delete. Thread members sitting anywhere under Deleted Items or Junk are NOT moved (filing must not un-delete or un-spam them) — they are counted and named in the result, and categories still apply to them. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "conversationId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The conversation id of the thread to relabel (read a message with the read resource tool — its metadata includes conversationId)."
    },
    "addCategories": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255
      },
      "maxItems": 20,
      "description": "Category names to add to every message of the thread."
    },
    "removeCategories": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 255
      },
      "maxItems": 20,
      "description": "Category names to remove from every message of the thread."
    },
    "moveToFolderId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "Optionally move every message of the thread to this folder. Trash-family destinations are rejected — this tool files, it does not delete."
    }
  },
  "required": [
    "conversationId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_respond_to_event`

Respond to a meeting invitation as the signed-in user: accept, decline, or tentatively accept. Optionally include a comment or propose a new time (decline/tentative only). By default a response email is sent to the organizer; set sendResponse to false to update the calendar silently. Declining removes the event from the calendar. Only valid on events where the user is an attendee (organizers cannot respond to their own meeting). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "eventId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the meeting invitation to respond to (as returned by outlook_calendar_search)."
    },
    "response": {
      "type": "string",
      "enum": [
        "accept",
        "decline",
        "tentative"
      ],
      "description": "The response to send. Declining removes the event from the calendar."
    },
    "comment": {
      "type": "string",
      "maxLength": 1024,
      "description": "Optional plain-text note included in the response email to the organizer. Requires sendResponse to be true."
    },
    "sendResponse": {
      "type": "boolean",
      "default": true,
      "description": "Whether to send a response email to the organizer. If false, the calendar is updated silently."
    },
    "proposedNewTime": {
      "type": "object",
      "properties": {
        "start": {
          "type": "object",
          "properties": {
            "dateTime": {
              "type": "string",
              "pattern": '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d{1,7})?)?$'
            },
            "timeZone": {
              "type": "string",
              "minLength": 1,
              "description": "Time zone name. Accepts Windows time-zone names (e.g. 'Pacific Standard Time') or common IANA names (e.g. 'America/Los_Angeles'); IANA names are mapped to Windows names before sending."
            }
          },
          "required": [
            "dateTime",
            "timeZone"
          ],
          "additionalProperties": false
        },
        "end": {
          "type": "object",
          "properties": {
            "dateTime": {
              "type": "string",
              "pattern": '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d{1,7})?)?$'
            },
            "timeZone": {
              "type": "string",
              "minLength": 1,
              "description": "Time zone name. Accepts Windows time-zone names (e.g. 'Pacific Standard Time') or common IANA names (e.g. 'America/Los_Angeles'); IANA names are mapped to Windows names before sending."
            }
          },
          "required": [
            "dateTime",
            "timeZone"
          ],
          "additionalProperties": false
        }
      },
      "required": [
        "start",
        "end"
      ],
      "additionalProperties": false,
      "description": "Propose a new time (only valid with response 'decline' or 'tentative' and when sendResponse is true)."
    }
  },
  "required": [
    "eventId",
    "response"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_send_draft`

Send an existing draft from the signed-in user's Outlook mailbox by the message id returned from outlook_create_draft. Before sending, the draft is re-validated against outlook_send_mail's limits (at least one recipient across To/Cc/Bcc; total recipients ≤ 50; subject ≤ 255 chars; body within a coarse size bound of 2500000 chars; no attachments; From/Sender/Reply-To not set to a different identity than the signed-in user; no content Exchange's SafeHTML filter removes). The draft is never modified. The sent message is saved to Sent Items. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the draft message to send, as returned by outlook_create_draft."
    }
  },
  "required": [
    "messageId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_send_mail`

Send an email from the signed-in user's Outlook mailbox. The message is saved to Sent Items. HTML bodies are sanitized before sending. Total recipients across to/cc/bcc is capped at 50. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "to": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "minItems": 1,
      "maxItems": 50,
      "description": "Recipient email addresses"
    },
    "cc": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "CC recipient email addresses"
    },
    "bcc": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "BCC recipient email addresses"
    },
    "subject": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Email subject line"
    },
    "body": {
      "type": "string",
      "minLength": 1,
      "maxLength": 500000,
      "description": "Email body. For any message with paragraphs, lists, or links, pass HTML (each paragraph in <p>...</p>, line breaks as <br>) and set bodyType to 'html' so the formatting is preserved in Outlook. Max 500,000 characters."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "default": "text",
      "description": "Body content type. Use 'html' for any message that has paragraphs, lists, links, or emphasis. 'html' is sanitized against a narrow allowlist (headings, paragraphs, links, lists, basic formatting, tables, pre) before sending; tags outside the allowlist, including <img>, <style>, <span>, and all scripts/iframes/event handlers, are stripped."
    }
  },
  "required": [
    "to",
    "subject",
    "body"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_set_vacation`

Turn the signed-in user's Outlook automatic replies (out-of-office / vacation responder) on or off. Messages are plain text. By default auto-replies go only to senders inside the organization (externalAudience: none); widening to contacts or everyone outside the organization is an explicit choice. Scheduled mode turns replies on between start and end times (UTC). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "status": {
      "type": "string",
      "enum": [
        "disabled",
        "alwaysEnabled",
        "scheduled"
      ],
      "description": "disabled turns auto-replies off; alwaysEnabled turns them on until disabled; scheduled turns them on between start and end."
    },
    "internalReplyMessage": {
      "type": "string",
      "minLength": 1,
      "maxLength": 10000,
      "description": "Plain-text auto-reply sent to senders inside the organization. Required when enabling; must be OMITTED when status is disabled (a reply message on a disable call is rejected)."
    },
    "externalReplyMessage": {
      "type": "string",
      "minLength": 1,
      "maxLength": 10000,
      "description": "Plain-text auto-reply sent to senders outside the organization. Supply only when externalAudience is contactsOnly or all (with externalAudience none it is rejected, not ignored); must be OMITTED when status is disabled."
    },
    "externalAudience": {
      "type": "string",
      "enum": [
        "none",
        "contactsOnly",
        "all"
      ],
      "description": "Who outside the organization receives auto-replies. Defaults to none (no external auto-replies) — external replies disclose absence information, so widen deliberately. Must be OMITTED when status is disabled (any explicit value on a disable call is rejected)."
    },
    "startDateTime": {
      "type": "string",
      "format": "date-time",
      "description": "When scheduled auto-replies begin (ISO 8601 UTC). Required when status is scheduled; must be OMITTED otherwise (a date on a non-scheduled call is rejected)."
    },
    "endDateTime": {
      "type": "string",
      "format": "date-time",
      "description": "When scheduled auto-replies end (ISO 8601 UTC). Required when status is scheduled; must be OMITTED otherwise (a date on a non-scheduled call is rejected)."
    }
  },
  "required": [
    "status"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_trash_thread`

Move every message of a conversation (email thread) to Deleted Items. This is a recoverable soft delete — messages stay in Deleted Items until retention empties it, and the result records each message's previous folder so the thread can be restored. Refuses threads larger than 100 messages. Messages already directly in Deleted Items are left untouched. Acts on the signed-in user's own mailbox (/me) ONLY: a conversationId read from a shared or delegated mailbox (a resource URI with an ?owner= suffix) will NOT trash the shared mailbox's thread — it may instead move the user's own copies of that thread. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "conversationId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The conversation id of the thread to move to Deleted Items (read a message with the read resource tool — its metadata includes conversationId; outlook_email_search results do not). Must come from the signed-in user's OWN mailbox: an id read from a shared or delegated mailbox (an ?owner= resource URI) will not trash the shared mailbox's thread — it may instead move the user's own copies of it."
    }
  },
  "required": [
    "conversationId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_untrash_thread`

Restore a previously trashed conversation (email thread) from Deleted Items. With the restoreMap from the outlook_trash_thread result, each message goes back to its original folder; without it, everything goes to Inbox (Outlook does not record a message's pre-deletion folder). Messages of the thread not currently in Deleted Items are skipped. Refuses oversized work loudly: more than 100 in-trash members without a restoreMap, or a conversation with more than 1000 total mailbox messages, is rejected before anything moves. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "conversationId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The conversation id of the thread to restore from Deleted Items (from the outlook_trash_thread result, or read a message with the read resource tool)."
    },
    "restoreMap": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "messageId": {
            "type": "string",
            "minLength": 1,
            "maxLength": 512,
            "pattern": "^[A-Za-z0-9+/=_-]+$",
            "description": "The message's CURRENT id in Deleted Items — the `newId` from the outlook_trash_thread result."
          },
          "destinationFolderId": {
            "type": "string",
            "minLength": 1,
            "maxLength": 512,
            "pattern": "^[A-Za-z0-9+/=_-]+$",
            "description": "The folder to restore this message to — the `previousParentFolderId` from the outlook_trash_thread result."
          }
        },
        "required": [
          "messageId",
          "destinationFolderId"
        ],
        "additionalProperties": false
      },
      "minItems": 1,
      "maxItems": 100,
      "description": "Per-message restore destinations, as recorded by outlook_trash_thread (moved[]: newId → messageId, previousParentFolderId → destinationFolderId). When a map is supplied, ONLY mapped messages are restored — in-trash messages without an entry are left there (either not moved by the trash call — already in Deleted Items — or deliberately not mapped for this restore). Omit the map entirely to restore every in-trash conversation message to Inbox (Outlook does not record a message's pre-deletion folder, so original-folder restore only works with this mapping)."
    }
  },
  "required": [
    "conversationId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_update_draft`

Update an existing draft in the signed-in user's Outlook mailbox by its message id. Only the supplied fields are changed; omitted fields are left as-is. Refuses to modify a message that is not a draft. HTML bodies containing anything outside the outbound allowlist are rejected (not silently rewritten). Total recipients across supplied to/cc/bcc is capped at 50. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the draft message to update (as returned by outlook_create_draft)."
    },
    "to": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "Replace the To recipients. Omit to leave unchanged; pass an empty array to clear."
    },
    "cc": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "Replace the CC recipients. Omit to leave unchanged; pass an empty array to clear."
    },
    "bcc": {
      "type": "array",
      "items": {
        "type": "string",
        "format": "email"
      },
      "maxItems": 50,
      "description": "Replace the BCC recipients. Omit to leave unchanged; pass an empty array to clear."
    },
    "subject": {
      "type": "string",
      "maxLength": 255,
      "description": "Replace the subject. Omit to leave unchanged."
    },
    "body": {
      "type": "string",
      "maxLength": 500000,
      "description": "Replace the body content. For any message with paragraphs, lists, or links, pass HTML (each paragraph in <p>...</p>, line breaks as <br>) and set bodyType to 'html' so the formatting is preserved in Outlook. Omit to leave unchanged. On a reply or forward draft this replaces the entire body including the quoted original; to add reply content above the quote, pass body to outlook_create_reply_draft or outlook_create_reply_all_draft instead."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "description": "Body content type. Use 'html' for any message that has paragraphs, lists, links, or emphasis. Required when body is supplied; rejected when body is omitted (no default — an implicit 'text' would silently convert an HTML draft to plain text). 'html' must use only the allowlist (headings, paragraphs, links, lists, b/i/strong/em/strike, code, tables, br/hr, div, pre); bodies containing anything else — scripts, iframes, event handlers, images, span/font/blockquote, comments or other <!...>/<?...?> markup — are rejected, not stripped."
    }
  },
  "required": [
    "messageId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_update_event`

Update an existing calendar event by its id. Only the supplied fields are changed; omitted fields are left as-is. WARNING: supplying 'attendees' REPLACES the entire attendee list — attendees omitted from the new list are removed and receive a cancellation. Attendees receive update notifications automatically. HTML bodies are sanitized. Attendee count is capped at 50. If the signed-in user is not the organizer, only their own copy of the event is updated (changes may not propagate to other attendees) and a warning is included in the result. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "eventId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The id of the event to update (as returned by outlook_create_event or outlook_calendar_search). For recurring events, pass the series-master id to change the whole series, or an individual occurrence id (from /instances) to change one occurrence."
    },
    "subject": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Replace the subject. Omit to leave unchanged."
    },
    "start": {
      "type": "object",
      "properties": {
        "dateTime": {
          "type": "string",
          "pattern": '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d{1,7})?)?$'
        },
        "timeZone": {
          "type": "string",
          "minLength": 1,
          "description": "Time zone name. Accepts Windows time-zone names (e.g. 'Pacific Standard Time') or common IANA names (e.g. 'America/Los_Angeles'); IANA names are mapped to Windows names before sending."
        }
      },
      "required": [
        "dateTime",
        "timeZone"
      ],
      "additionalProperties": false,
      "description": "Replace the start. Omit to leave unchanged."
    },
    "end": {
      "type": "object",
      "properties": {
        "dateTime": {
          "type": "string",
          "pattern": '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d{1,7})?)?$'
        },
        "timeZone": {
          "type": "string",
          "minLength": 1,
          "description": "Time zone name. Accepts Windows time-zone names (e.g. 'Pacific Standard Time') or common IANA names (e.g. 'America/Los_Angeles'); IANA names are mapped to Windows names before sending."
        }
      },
      "required": [
        "dateTime",
        "timeZone"
      ],
      "additionalProperties": false,
      "description": "Replace the end. Omit to leave unchanged."
    },
    "body": {
      "type": "string",
      "maxLength": 500000,
      "description": "Replace the body content. Omit to leave unchanged."
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "description": "Body content type when body is supplied. Required whenever body is supplied so an existing HTML event is not silently downgraded to plain text. 'html' is sanitized before saving."
    },
    "attendees": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "email": {
            "type": "string",
            "format": "email"
          },
          "name": {
            "type": "string",
            "maxLength": 256
          },
          "type": {
            "type": "string",
            "enum": [
              "required",
              "optional",
              "resource"
            ],
            "default": "required",
            "description": "Attendee type; use 'resource' for rooms/equipment."
          }
        },
        "required": [
          "email"
        ],
        "additionalProperties": false
      },
      "minItems": 1,
      "maxItems": 50,
      "description": "Replace the ENTIRE attendee list. Graph's PATCH on attendees replaces the whole collection — anyone not listed here is removed and receives a cancellation. Omit to leave attendees unchanged."
    },
    "location": {
      "type": "string",
      "maxLength": 512,
      "description": "Replace the location display name. Omit to leave unchanged."
    },
    "isOnlineMeeting": {
      "type": "boolean",
      "const": true,
      "description": "Add a Teams meeting. Once added, Graph does not allow removing it, so only 'true' is accepted here."
    },
    "showAs": {
      "type": "string",
      "enum": [
        "free",
        "tentative",
        "busy",
        "oof",
        "workingElsewhere"
      ]
    },
    "sensitivity": {
      "type": "string",
      "enum": [
        "normal",
        "personal",
        "private",
        "confidential"
      ]
    },
    "importance": {
      "type": "string",
      "enum": [
        "low",
        "normal",
        "high"
      ]
    },
    "responseRequested": {
      "type": "boolean"
    }
  },
  "required": [
    "eventId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__outlook_update_label`

Modify an existing label: change a category's color, or rename a mail folder. Outlook asymmetry vs Gmail: categories CANNOT be renamed after creation (color is their only writable field); folders CAN be renamed (folder renames need the Mail.ReadWrite scope at call time). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "kind": {
      "type": "string",
      "enum": [
        "category",
        "folder"
      ],
      "description": "What the label is: an Outlook category (color change only) or a mail folder (rename only)."
    },
    "labelId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "pattern": "^[A-Za-z0-9+/=_-]+$",
      "description": "The category id (from outlook_create_label) or mail folder id."
    },
    "color": {
      "type": "string",
      "enum": [
        "red",
        "orange",
        "brown",
        "yellow",
        "green",
        "teal",
        "olive",
        "blue",
        "purple",
        "cranberry",
        "steel",
        "darkSteel",
        "gray",
        "darkGray",
        "black",
        "darkRed",
        "darkOrange",
        "darkBrown",
        "darkYellow",
        "darkGreen",
        "darkTeal",
        "darkOlive",
        "darkBlue",
        "darkPurple",
        "darkCranberry"
      ],
      "description": "New color — required when kind is category, not allowed for folders. The ONLY writable category field (Outlook cannot rename a category after creation, unlike Gmail labels). One of: red, orange, brown, yellow, green, teal, olive, blue, purple, cranberry, steel, darkSteel, gray, darkGray, black, darkRed, darkOrange, darkBrown, darkYellow, darkGreen, darkTeal, darkOlive, darkBlue, darkPurple, darkCranberry"
    },
    "newName": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "New folder display name — required when kind is folder, not allowed for categories. Rules and automation referencing the folder by name may need updating."
    }
  },
  "required": [
    "kind",
    "labelId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__read_resource`

Read full content of any Microsoft Graph resource by URI. Use this tool after search tools return URIs. Returns complete resource data including: email bodies, file contents, calendar event details, folder listings, chat messages, etc. Each resource type returns different fields based on what's available.

```yaml
{
  "type": "object",
  "properties": {
    "uri": {
      "type": "string",
      "description": "The URI of the resource to read. Supported formats:        'file:///{driveId}/{itemId}' or 'file:///{driveId}/{folder path}/{file name}' (SharePoint/OneDrive files; the path is relative to the drive root — when adapting a SharePoint web URL, omit the document-library segment such as "Shared Documents"; web URLs (https://) are NOT supported),        'site:///{siteId}/{groupId}' (SharePoint sites),        'mail:///messages/{messageId}[?owner={email}]' (Outlook emails; owner for shared/delegated mailboxes),        'mail:///folders/{folderId}' (Outlook folders),        'calendar:///events/{eventId}[?owner={email}]' (Calendar events; owner for delegated calendars),        'page:///sites/{siteId}/pages/{pageId}' (SharePoint pages),        'drive:///{entityType}/{entityId}' (OneDrive drives; entityType must be one of: users, groups, sites. Use entityType=users with entityId=me for the signed-in user's drives),        'meeting-transcript:///events/{joinUrlToken}[?start={iso}&end={iso}]' (Teams meeting transcripts — pass the meetingTranscriptUrl field from a calendar event read verbatim; the token is an opaque base64url encoding of the join URL; start/end scope a recurring series to one occurrence, omit to receive the most recent transcripts of the series (capped)),        'teams:///chats/{chatId}/messages/{messageId}' (Teams chat messages),        'teams:///teams/{teamId}/channels/{channelId}/messages/{messageId}' (Teams channel messages)"
    },
    "startPage": {
      "type": "integer",
      "minimum": 1,
      "maximum": 100000,
      "description": "For paginated file:/// (SharePoint/OneDrive) reads only: 1-based page number to start from. Applies to PDFs and Office formats that the connector reads via Graph's PDF conversion (e.g. docx, pptx), where a page is a document page; to .xlsx workbooks, where a page is a worksheet, numbered as in the list at the top of the text (hidden sheets count; if the text instead begins by saying the workbook was read through its PDF conversion, a page is a PDF page); and to plain-text files (.txt, .csv, .tsv, .json, .md, .xml, .html, .htm, .log), where a page is as many whole lines as fit in one call and each call returns one page (for .csv/.tsv a line is a record — a line break inside a double-quoted field does not end it — and the header line is repeated on every page after the first). When more remains, the text ends with a footer like '[truncated: pages 1-14 of 16 — re-call with startPage=15]', '[Sheets 3–20 were not read; call again with startPage=3 to continue from sheet 3 ("Budget").]' or '[page 1 — lines 1–590 of a 6800000-byte file — more follows; re-call with startPage=2]'; follow that hint to read later pages. A plain-text file returned with no footer is complete; otherwise its final page ends in 'last page'. Applies also to a folder listing, where a page is 200 entries and each call returns one page; a final 'Note:' line says when to re-call with the next startPage. Each call can return up to ~200k characters of text, so many pages may fill the context window quickly. Ignored for every other URI scheme and for image reads."
    },
    "endPage": {
      "type": "integer",
      "minimum": 1,
      "maximum": 100000,
      "description": "1-based last page to extract, inclusive (for .xlsx workbooks, the last worksheet). Must be >= startPage. Same applicability as startPage; plain-text reads and folder listings return one page per call, so it has no effect on them."
    }
  },
  "required": [
    "uri"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__search_people`

Search for people by name or email address. Results are drawn from and relevance-ranked by the signed-in user's own communication and collaboration history (mail, Teams, directory), so frequent contacts rank highest. Use this to resolve a name to an id or userPrincipalName before calling teams_create_chat (when that write-gated tool is available), or to find an email address before composing a message. Returns id, displayName, userPrincipalName, mail, jobTitle, relevanceScore, and personType (class/subclass, e.g. Person/OrganizationUser). Only Person/OrganizationUser entries (directory users with a non-null userPrincipalName) are valid teams_create_chat members when that tool is enabled; Person/PersonalContact entries are Outlook contacts reachable by mail instead.

```yaml
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "minLength": 1,
      "description": "Name, email address, or other identifying text to search for. Matches against names and email addresses of people relevant to the signed-in user."
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 25,
      "default": 10,
      "description": "Maximum number of results to return (default 10, max 25)."
    }
  },
  "required": [
    "query"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_copy_item`

Copy a SharePoint or OneDrive file or folder to another folder, including across drives and sites. Graph runs the copy asynchronously; this tool polls the operation for up to 45 seconds. If the copy completes in time, returns the new item's id and resource URI; if it is still running (large folders can take longer), the tool returns an isError result containing the monitor URL — the copy continues server-side, so poll the monitor URL for completion rather than retrying this call. Fails if the destination already contains an item with the target name (the source name, or newName when supplied); resolve with a different newName. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId containing the source item (from a file:/// resource URI or sharepoint_search / sharepoint_folder_search results)."
    },
    "itemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the file or folder to copy."
    },
    "destinationDriveId": {
      "anyOf": [
        {
          "type": "string",
          "minLength": 1,
          "maxLength": 512
        },
        {
          "type": "null"
        }
      ],
      "description": "The driveId of the destination drive. Omit to copy within the source drive."
    },
    "destinationParentItemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the destination folder. Use 'root' for the drive root."
    },
    "newName": {
      "type": "string",
      "minLength": 1,
      "maxLength": 400,
      "description": "Optional new name for the copy. Omit to keep the source name. The copy fails on any destination name collision (source name or newName); resolve with a different newName."
    }
  },
  "required": [
    "driveId",
    "itemId",
    "destinationParentItemId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_create_folder`

Create a new folder in a SharePoint document library or OneDrive folder. By default fails if an item with the same name already exists; pass conflictBehavior 'rename' to let Graph pick a unique name. Returns the created folder's id, webUrl, and a `file:///` resource URI readable via read_resource. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId of the SharePoint document library or OneDrive drive to create the folder in (from sharepoint_search / sharepoint_folder_search results or a file:/// resource URI)."
    },
    "parentItemId": {
      "anyOf": [
        {
          "type": "string",
          "minLength": 1,
          "maxLength": 512
        },
        {
          "type": "null"
        }
      ],
      "description": "The item id of the parent folder. Omit for the drive root, or pass a folder's item id from sharepoint_folder_search."
    },
    "name": {
      "type": "string",
      "minLength": 1,
      "maxLength": 400,
      "description": "Name for the new folder. Must not contain path separators — create nested folders with one call per level."
    },
    "conflictBehavior": {
      "type": "string",
      "enum": [
        "fail",
        "rename"
      ],
      "default": "fail",
      "description": "What to do if an item with this name already exists in the parent: 'fail' (default — return an error) or 'rename' (Graph picks a unique name)."
    }
  },
  "required": [
    "driveId",
    "name"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_delete_item`

Delete a SharePoint or OneDrive file or folder by its driveId and item id. The item moves to the drive's recycle bin and is recoverable there for up to 93 days (site-collection admins can restore beyond the first-stage bin). Deleting a folder also deletes its contents. Returns success if the item is already gone. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId containing the item (from a file:/// resource URI or sharepoint_search / sharepoint_folder_search results)."
    },
    "itemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the file or folder to delete. Deleting a folder also deletes its contents."
    }
  },
  "required": [
    "driveId",
    "itemId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_folder_search`

Search SharePoint folders by name (partial match supported). Returns folder metadata and URIs - use read_resource tool with returned URIs to list folder contents. Case-insensitive search. Returns max 50 folders per request. If the response includes a final item with `nextOffset`, there are more results — pass that value as the `offset` parameter to fetch the next page. Always start with offset: 0. When a reliable total is available, that item also includes `totalResultCount` (the number of results across all pages).

```yaml
{
  "type": "object",
  "properties": {
    "name": {
      "type": "string",
      "minLength": 1,
      "description": "Name or partial name of the folder to search for. Case-insensitive partial matching supported"
    },
    "offset": {
      "type": "number",
      "minimum": 0,
      "maximum": 1000,
      "description": "Number of results to skip for pagination. Start at 0 and pass the `nextOffset` value from the prior response to fetch the next page. Default: 0"
    },
    "limit": {
      "type": "number",
      "minimum": 1,
      "maximum": 50,
      "description": "Maximum number of folders to return. Default: 10, Max: 50"
    }
  },
  "required": [
    "name"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_move_item`

Move a SharePoint or OneDrive file or folder to a different parent folder within the same drive (optionally renaming it). The item id is preserved; its webUrl and path change. Graph does not support moving across drives with this operation — to relocate across drives or sites, use sharepoint_copy_item, verify it returned a completed (non-error) result, then sharepoint_delete_item. Fails if the destination already has an item with the same name. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId containing the item to move (from a file:/// resource URI or sharepoint_search / sharepoint_folder_search results)."
    },
    "itemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the file or folder to move."
    },
    "destinationParentItemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the destination folder within the same drive. Use 'root' for the drive root."
    },
    "newName": {
      "type": "string",
      "minLength": 1,
      "maxLength": 400,
      "description": "Optionally rename the item as part of the move. Omit to keep the current name."
    }
  },
  "required": [
    "driveId",
    "itemId",
    "destinationParentItemId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_rename_item`

Rename a SharePoint or OneDrive file or folder in place. The item id is preserved, so existing resource URIs and sharing links keep working; the webUrl changes. Fails if a sibling already uses the new name. Use sharepoint_move_item to change the parent folder. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId containing the item (from a file:/// resource URI or sharepoint_search / sharepoint_folder_search results)."
    },
    "itemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the file or folder to rename."
    },
    "newName": {
      "type": "string",
      "minLength": 1,
      "maxLength": 400,
      "description": "The new name for the item, including extension for files. Must not contain path separators — use sharepoint_move_item to change the parent folder."
    }
  },
  "required": [
    "driveId",
    "itemId",
    "newName"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_search`

Search SharePoint documents and pages by content, filename, or metadata. Returns document metadata - use read_resource tool with returned URIs for full content. Filters use AND logic (must match ALL criteria). Use sharepoint_folder_search tool to find folders. Returns max 50 documents per request. If the response includes a final item with `nextOffset`, there are more results — pass that value as the `offset` parameter to fetch the next page. Always start with offset: 0. When a reliable total is available, that item also includes `totalResultCount` (the number of results across all pages).

```yaml
{
  "type": "object",
  "properties": {
    "query": {
      "type": "string",
      "minLength": 1,
      "description": "Text to search for in document content, filename, or metadata. Required field"
    },
    "offset": {
      "type": "number",
      "minimum": 0,
      "maximum": 1000,
      "description": "Number of results to skip for pagination. Start at 0 and pass the `nextOffset` value from the prior response to fetch the next page. Default: 0"
    },
    "limit": {
      "type": "number",
      "minimum": 1,
      "maximum": 50,
      "description": "Maximum number of documents to return. Default: 10, Max: 50"
    },
    "fileType": {
      "type": "string",
      "description": "Filter by file extension (e.g., 'pdf', 'docx', 'xlsx'). Omit to search all file types"
    },
    "folderName": {
      "type": "string",
      "description": "Filter by folder name. Searches within folders matching this name (partial match supported)"
    },
    "author": {
      "type": "string",
      "description": "Filter by document author name or email (partial match supported)"
    },
    "afterDateTime": {
      "type": "string",
      "description": "Return documents modified after this date/time. Accepts natural language: 'yesterday', 'last week', 'March 15 2024', ISO dates, etc."
    },
    "beforeDateTime": {
      "type": "string",
      "description": "Return documents modified before this date/time. Accepts natural language: 'today', 'next month', ISO dates, etc."
    }
  },
  "required": [
    "query"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_update_file`

Replace the content of an existing SharePoint or OneDrive file by its driveId and item id (content up to 1048576 bytes). Refuses to act on a folder. The prior content is overwritten; libraries with versioning enabled keep the previous version in history. For text, prefer 'content'; contentBase64 must be strict unbroken base64 (no whitespace or data-URI prefix). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId containing the file (from a search result or the first path segment of a file:/// resource URI)."
    },
    "itemId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The item id of the existing file to overwrite (from a search result or the second path segment of a file:/// resource URI)."
    },
    "content": {
      "type": "string",
      "minLength": 1,
      "description": "Replacement file content (the prior content is replaced in full; Graph keeps version history where the library has versioning enabled) as UTF-8 text. Prefer this for any text payload (plain text, JSON, Markdown, source code); use contentBase64 only for binary data. Exactly one of content / contentBase64 must be supplied. Byte size must not exceed 1048576. For Office, PDF, and MP4 extensions (.docx/.xlsx/.pptx/.doc/.pdf/.mp4, ...) the bytes MUST be a complete file of that format (binary formats via contentBase64); plain text under such a name is refused."
    },
    "contentBase64": {
      "type": "string",
      "minLength": 1,
      "description": "Replacement file content (the prior content is replaced in full; Graph keeps version history where the library has versioning enabled), base64-encoded. Use this only for binary payloads; for text, pass 'content' instead. For Office, PDF, and MP4 extensions (.docx/.xlsx/.pptx/.doc/.pdf/.mp4, ...) the bytes MUST be a complete file of that format (binary formats via contentBase64); plain text under such a name is refused. Exactly one of content / contentBase64 must be supplied. Decoded size must not exceed 1048576 bytes. Must be strict standard base64: one unbroken string (A–Z a–z 0–9 + /, '=' padding only at the end), with no whitespace, line wrapping, or data-URI prefix. If it is rejected, generate the base64 again and send it unmodified; do not split a single binary file across calls — there is no chunked upload."
    },
    "expectedBytes": {
      "type": "integer",
      "exclusiveMinimum": 0,
      "description": "The exact size in bytes of the source file (decoded byte length, not the base64 character count). Supply this only when you have the byte count first-hand from where the file was produced — for example, computed in the same code-execution run that built the bytes. Omit it otherwise; a guessed or approximate value will reject a valid upload. When supplied and the received content decodes to a different length, the write is refused."
    }
  },
  "required": [
    "driveId",
    "itemId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__sharepoint_upload_file`

Create a new file in a SharePoint document library or OneDrive folder (content up to 1048576 bytes). By default fails if an item with the same name already exists; pass conflictBehavior 'replace' to overwrite (destructive) or 'rename' to let Graph pick a unique name. Returns the created item's id, webUrl, and a `file:///` resource URI readable via read_resource. For text, prefer 'content'; contentBase64 must be strict unbroken base64 (no whitespace or data-URI prefix). Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "driveId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The Graph driveId of the SharePoint document library or OneDrive drive to upload into (from sharepoint_search / sharepoint_folder_search results or a file:/// resource URI)."
    },
    "parentItemId": {
      "anyOf": [
        {
          "type": "string",
          "minLength": 1,
          "maxLength": 512
        },
        {
          "type": "null"
        }
      ],
      "description": "The item id of the folder to upload into. Omit for the drive root, or pass a folder's item id from sharepoint_folder_search."
    },
    "filename": {
      "type": "string",
      "minLength": 1,
      "maxLength": 400,
      "description": "Name for the new file, including extension. Must not contain path separators — upload into a subfolder by passing that folder's parentItemId instead."
    },
    "content": {
      "type": "string",
      "minLength": 1,
      "description": "File content as UTF-8 text. Prefer this for any text payload (plain text, JSON, Markdown, source code); use contentBase64 only for binary data. Exactly one of content / contentBase64 must be supplied. Byte size must not exceed 1048576. For Office, PDF, and MP4 extensions (.docx/.xlsx/.pptx/.doc/.pdf/.mp4, ...) the bytes MUST be a complete file of that format (binary formats via contentBase64); plain text under such a name is refused."
    },
    "contentBase64": {
      "type": "string",
      "minLength": 1,
      "description": "File content, base64-encoded. Use this only for binary payloads; for text, pass 'content' instead. For Office, PDF, and MP4 extensions (.docx/.xlsx/.pptx/.doc/.pdf/.mp4, ...) the bytes MUST be a complete file of that format (binary formats via contentBase64); plain text under such a name is refused. Exactly one of content / contentBase64 must be supplied. Decoded size must not exceed 1048576 bytes. Must be strict standard base64: one unbroken string (A–Z a–z 0–9 + /, '=' padding only at the end), with no whitespace, line wrapping, or data-URI prefix. If it is rejected, generate the base64 again and send it unmodified; do not split a single binary file across calls — there is no chunked upload."
    },
    "expectedBytes": {
      "type": "integer",
      "exclusiveMinimum": 0,
      "description": "The exact size in bytes of the source file (decoded byte length, not the base64 character count). Supply this only when you have the byte count first-hand from where the file was produced — for example, computed in the same code-execution run that built the bytes. Omit it otherwise; a guessed or approximate value will reject a valid upload. When supplied and the received content decodes to a different length, the write is refused."
    },
    "conflictBehavior": {
      "type": "string",
      "enum": [
        "fail",
        "replace",
        "rename"
      ],
      "default": "fail",
      "description": "What to do if a file with this name already exists in the parent folder: 'fail' (default — return an error), 'replace' (overwrite — destructive), or 'rename' (Graph picks a unique name like 'file 1.txt')."
    }
  },
  "required": [
    "driveId",
    "filename"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_create_chat`

Create a Teams chat (1:1 or group) with the given members as the signed-in user. The signed-in user is added as a member automatically. For chatType oneOnOne this is find-or-create: if a 1:1 chat between the two users already exists Graph returns it instead of creating a new one. For chatType group a new chat is always created (at most 50 members per call). Returns the chat id (pass to teams_send_chat_message to post) and webUrl. Creating a chat does not send a message. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "members": {
      "type": "array",
      "items": {
        "type": "string",
        "minLength": 1,
        "maxLength": 320
      },
      "minItems": 1,
      "maxItems": 50,
      "description": "AAD user object ids (GUID) or userPrincipalNames (UPN, usually email-shaped) of the chat members. The signed-in user is added automatically if not listed. For chatType oneOnOne supply exactly one other user; for group supply two or more (at most 50)."
    },
    "chatType": {
      "type": "string",
      "enum": [
        "oneOnOne",
        "group"
      ],
      "default": "oneOnOne",
      "description": "oneOnOne: a 1:1 chat with one other member (find-or-create: if a 1:1 chat between the two users already exists Graph returns it instead of creating a new one). group: a group chat with two or more other members (always creates a new chat)."
    },
    "topic": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Display name for the chat. Only valid for chatType group; omit for oneOnOne."
    }
  },
  "required": [
    "members"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_list_channel_messages`

List the messages in a Microsoft Teams channel the signed-in user is a member of: by default the channel's top-level messages (conversation roots), or, when parentMessageId is set, the replies in that conversation. Each item carries the message id, sender, timestamps, webUrl, attachments (names and links only), and a sanitized body preview of up to 1000 characters; top-level items also carry a `teams:///` uri for read_resource, which returns the full body, mentions, and reactions. Top-level messages come in Graph's order, by last activity in each conversation; use createdDateTime to order replies. System event messages (member added, channel renamed, ...) have a null from and bodyPreview and a messageType other than 'message'. Use a top-level id as the messageId for teams_reply_channel_message when that write-gated tool is available. If the response includes a final item with `nextCursor`, there are more results; pass that value as the `cursor` parameter (keeping the other parameters the same) to fetch the next page. Always start with no cursor.

```yaml
{
  "type": "object",
  "properties": {
    "teamId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id (group id GUID) of the team that owns the channel. Obtain from teams_list_teams, or from the teamId segment embedded in the channelUri on chat_message_search channel results (percent-decode it first)."
    },
    "channelId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id of the channel, typically of the form 19:asgeirtj@gmail.com2. Obtain from teams_list_channels."
    },
    "parentMessageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "Omit to list the channel's top-level messages (conversation roots). Set to a top-level message id to list the replies in that conversation instead."
    },
    "cursor": {
      "type": "string",
      "maxLength": 4096,
      "description": "Opaque pagination cursor returned in a prior response as `nextCursor`. Pass it back unchanged, with the same teamId, channelId, and parentMessageId, to fetch the next page; `limit` is ignored when `cursor` is set. Omit on the first call."
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 50,
      "description": "Maximum number of messages to return. Default: 20, max: 50."
    }
  },
  "required": [
    "teamId",
    "channelId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_list_channels`

List the channels in a team the signed-in user is a member of. Returns each channel's id, displayName, description, membershipType, and webUrl. Use the id with teams_list_channel_messages (when available) to read the channel, or with teams_send_channel_message / teams_reply_channel_message when those write-gated tools are available.

```yaml
{
  "type": "object",
  "properties": {
    "teamId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id of the team whose channels to list. Obtain from teams_list_teams, or from the teamId segment embedded in the channelUri on chat_message_search channel results (percent-decode it first)."
    }
  },
  "required": [
    "teamId"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_list_chats`

List the Microsoft Teams chats (1:1, group, and meeting chats) the signed-in user is a member of, with each chat's id, type, topic, last-updated time, member count, and member list (group and meeting chats show at most 20 members; see memberCount for the full total). Use this to discover chat ids for teams_send_chat_message when that write-gated tool is available, or for `teams:///chats/`... resource reads. Results are ordered by most recent message first; note that lastUpdatedDateTime is when the chat was renamed or its membership changed, not the last-message time. The signed-in user's own notes-to-self chat typically has the id '48:notes'; if that id is not in the list, the self-chat is the oneOnOne chat whose only member is the signed-in user (use get_me to identify them). This tool lists chats only, not Teams channels. If the response includes a final item with `nextCursor`, there are more results; pass that value as the `cursor` parameter to fetch the next page. Always start with no cursor.

```yaml
{
  "type": "object",
  "properties": {
    "cursor": {
      "type": "string",
      "description": "Opaque pagination cursor returned in a prior response as `nextCursor`. Pass it back unchanged to fetch the next page; `limit` is ignored when `cursor` is set (the cursor carries the page size). Omit on the first call."
    },
    "limit": {
      "type": "integer",
      "minimum": 1,
      "maximum": 25,
      "description": "Maximum number of chats to return. Default: 25, max: 25."
    }
  },
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_list_teams`

List the Microsoft Teams the signed-in user is a member of. Returns each team's id, displayName, and description. Use the id with teams_list_channels (when available) or the Teams channel tools.

```yaml
{
  "type": "object",
  "properties": {},
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_reply_channel_message`

Post a reply in an existing Teams channel conversation as the signed-in user. HTML bodies are sanitized before posting. Use teams_send_channel_message to start a new conversation. Returns the created reply id and a `teams:///` resource URI for the parent conversation, readable via read_resource when ChannelMessage.Read.All is granted. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "teamId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id (group id GUID) of the team that owns the channel."
    },
    "channelId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id of the channel containing the conversation, typically of the form 19:asgeirtj@gmail.com2."
    },
    "messageId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id of the channel message (conversation root) to reply to, e.g. a top-level id from teams_list_channel_messages."
    },
    "body": {
      "type": "string",
      "minLength": 1,
      "maxLength": 27000,
      "description": "Message body content (max 27000 bytes)"
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "default": "text",
      "description": "Body content type. 'html' is sanitized against a narrow allowlist (headings, paragraphs, links, lists, basic formatting, tables, pre) before posting; tags outside the allowlist, including <img>, <style>, <span>, and all scripts/iframes/event handlers, are stripped."
    },
    "mentions": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1,
            "maxLength": 320,
            "description": "AAD user object id (GUID) of the user to mention."
          },
          "displayName": {
            "type": "string",
            "minLength": 1,
            "maxLength": 256,
            "description": "Display name rendered inside the @mention."
          }
        },
        "required": [
          "id",
          "displayName"
        ],
        "additionalProperties": false
      },
      "maxItems": 50,
      "description": "Users to @mention in the message. Each mention is appended to the end of the body as an <at> tag (the body is posted as HTML when mentions are supplied)."
    }
  },
  "required": [
    "teamId",
    "channelId",
    "messageId",
    "body"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_send_channel_message`

Post a new top-level message (conversation) in a Teams channel as the signed-in user. HTML bodies are sanitized before posting. Use teams_reply_channel_message to reply in an existing conversation. Returns the created message id and a `teams:///` resource URI readable via read_resource when ChannelMessage.Read.All is granted. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "teamId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id (group id GUID) of the team that owns the channel."
    },
    "channelId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id of the channel to post in, typically of the form 19:asgeirtj@gmail.com2."
    },
    "subject": {
      "type": "string",
      "minLength": 1,
      "maxLength": 255,
      "description": "Optional subject line shown above the message body."
    },
    "body": {
      "type": "string",
      "minLength": 1,
      "maxLength": 27000,
      "description": "Message body content (max 27000 bytes)"
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "default": "text",
      "description": "Body content type. 'html' is sanitized against a narrow allowlist (headings, paragraphs, links, lists, basic formatting, tables, pre) before posting; tags outside the allowlist, including <img>, <style>, <span>, and all scripts/iframes/event handlers, are stripped."
    },
    "mentions": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1,
            "maxLength": 320,
            "description": "AAD user object id (GUID) of the user to mention."
          },
          "displayName": {
            "type": "string",
            "minLength": 1,
            "maxLength": 256,
            "description": "Display name rendered inside the @mention."
          }
        },
        "required": [
          "id",
          "displayName"
        ],
        "additionalProperties": false
      },
      "maxItems": 50,
      "description": "Users to @mention in the message. Each mention is appended to the end of the body as an <at> tag (the body is posted as HTML when mentions are supplied)."
    }
  },
  "required": [
    "teamId",
    "channelId",
    "body"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__claude_ai_Microsoft_365__teams_send_chat_message`

Post a new message in an existing Teams chat (1:1, group, or meeting chat) as the signed-in user. The chat must already exist; this tool cannot create new chats (use teams_create_chat). HTML bodies are sanitized before posting. Returns the created message id and a `teams:///` resource URI readable via read_resource when Chat.Read is granted. Subject to per-user write/send rate limits — for large batches, pace operations and expect to retry after a short delay if rate-limited.

```yaml
{
  "type": "object",
  "properties": {
    "chatId": {
      "type": "string",
      "minLength": 1,
      "maxLength": 512,
      "description": "The id of an existing Teams chat (1:1, group, or meeting chat). Group and meeting chat ids typically look like 19:...@thread.v2; 1:1 chat ids look like 19:asgeirtj@gmail.com; the signed-in user's own notes-to-self chat is typically 48:notes (if that id is absent, it is the oneOnOne chat whose only member is the signed-in user). Use teams_list_chats to discover chat ids. The chat must already exist; use teams_create_chat to create one."
    },
    "body": {
      "type": "string",
      "minLength": 1,
      "maxLength": 27000,
      "description": "Message body content (max 27000 bytes)"
    },
    "bodyType": {
      "type": "string",
      "enum": [
        "text",
        "html"
      ],
      "default": "text",
      "description": "Body content type. 'html' is sanitized against a narrow allowlist (headings, paragraphs, links, lists, basic formatting, tables, pre) before posting; tags outside the allowlist, including <img>, <style>, <span>, and all scripts/iframes/event handlers, are stripped."
    },
    "mentions": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "minLength": 1,
            "maxLength": 320,
            "description": "AAD user object id (GUID) of the user to mention."
          },
          "displayName": {
            "type": "string",
            "minLength": 1,
            "maxLength": 256,
            "description": "Display name rendered inside the @mention."
          }
        },
        "required": [
          "id",
          "displayName"
        ],
        "additionalProperties": false
      },
      "maxItems": 50,
      "description": "Users to @mention in the message. Each mention is appended to the end of the body as an <at> tag (the body is posted as HTML when mentions are supplied)."
    }
  },
  "required": [
    "chatId",
    "body"
  ],
  "additionalProperties": false,
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```
