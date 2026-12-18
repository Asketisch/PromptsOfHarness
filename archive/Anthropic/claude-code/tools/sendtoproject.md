---
tool: SendToProject
harness: claude-code
source_path: Anthropic/claude-code/claude-code-desktop-fable-5.2.md
evidence_paths:
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - desktop-fable-5.2
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `SendToProject`

## 1. Description（模型可见描述）

A Claude Project is a cloud workspace on claude.ai/code: it has a coordinator and threads that do the work. This tool posts one message there as the user. It is the last step of /send-to-project and works only in the turn where the user ran that command themselves: anywhere else it refuses, so when the user wants this and has not run the command, tell them to run /send-to-project. Call it with the inputs the command gives. Its confirmation pane is where the user reads the message and decides, so do not paste the message into the conversation or ask for a go-ahead before calling.

What it does. The tool first shows the user its own confirmation pane, with the message, and it does nothing unless they choose Send. Then:
- Without `project_id` it creates a personal project under the name the command chose. If `attach_git_remote` is true it also adds this folder's GitHub origin as the project's repository, which it reads from git itself.
- With `project_id` it uses that existing project; nothing is created and no repository is added.
- Either way it posts the message in the project as the user, with this session's Remote Control id under it, so the project can read the session when it needs detail. The project's Claude answers it there. It saves nothing to project memory and posts no setup card. It needs Remote Control on for this session and refuses without it.

The inputs. `proposal` takes only `summary`, which is the message. When the user typed the message themselves, with the command or in the field it opened, the tool sends their words as typed and ignores `summary`, until they ask for a change. Otherwise write it in the user's voice, in at most three plain sentences, with no secrets, tokens or credentials. If the user declines the pane, nothing was created or sent: when the rejection carries what they want changed, revise and call again; on a bare decline, stop. After a call that went through, do not call again in this run.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `project_name` | `string` | Yes | `-` | Name for the new project — normally the repository or folder name the skill reported. Kept to one line of at most 46 characters. |
| `project_id` | `string` | No | `-` | Only when /send-to-project named an existing Claude Project to send to: its id as the command gave it, unchanged. Omit to create a new project. |
| `attach_git_remote` | `boolean` | Yes | `-` | Add this folder’s GitHub origin as the project’s repository. The tool reads the remote from git itself; pass false when the folder has no GitHub origin or the user said not to add it. |
| `proposal` | `object` | Yes | `-` | Where this tool’s description says it sends one message: summary alone, which is the message. Otherwise the brief you drafted of the work to carry on, in the propose_project_setup shape: summary (2–3 plain sentences, no markdown: what the work is, where it stands and what is left; it is also saved in project memory), sessions (≤4 threads for work left unfinished: title, self-contained prompt, one-line description, basis, who ∈ claude\|you, produces ∈ pr\|doc\|decision), routines (≤3 scheduled tasks, only when asked for or when a check was run by hand on more than one day: name, 5-field UTC cron at most hourly, prompt, description), and, for a new project only (never with project_id), instructions (standing rules that recurred, as a few short bullet lines; never a description of the project or the work), icon (one of Projects, Folder, Code, Database, HandHeart, Beaker, Wrench, Activity, Chart, Team, Users, Book, Box, Note, File, Lightbulb, Palette, Star, Flag, Home, Sun, Clock, Calendar, Scroll, …) and color. Leave name out: project_name names a new project and an existing one keeps its own. evidence.sessions_matched = how many of the quoted sessions the brief draws on (the tool fills the other counts). Every field is optional; send only what the work supports. Shown to the user on the confirmation pane, or on Claude Desktop’s permission card. After their Yes on the pane, or a click on Desktop’s card that Desktop attests, the brief is posted as the project’s setup card as given (a new project’s icon, color and instructions are set on the project at create instead of going on the setup card). After any other allow (another host application, a hook, or a Desktop build that does not attest clicks), everything goes on the setup card for the user to confirm. No thread starts on approval in either case: the setup card lists them and the user starts each one there. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "project_name": {
      "description": "Name for the new project — normally the repository or folder name the skill reported. Kept to one line of at most 46 characters.",
      "type": "string",
      "minLength": 1,
      "maxLength": 200
    },
    "project_id": {
      "description": "Only when /send-to-project named an existing Claude Project to send to: its id as the command gave it, unchanged. Omit to create a new project.",
      "type": "string",
      "maxLength": 160
    },
    "attach_git_remote": {
      "description": "Add this folder’s GitHub origin as the project’s repository. The tool reads the remote from git itself; pass false when the folder has no GitHub origin or the user said not to add it.",
      "type": "boolean"
    },
    "proposal": {
      "description": "Where this tool’s description says it sends one message: summary alone, which is the message. Otherwise the brief you drafted of the work to carry on, in the propose_project_setup shape: summary (2–3 plain sentences, no markdown: what the work is, where it stands and what is left; it is also saved in project memory), sessions (≤4 threads for work left unfinished: title, self-contained prompt, one-line description, basis, who ∈ claude|you, produces ∈ pr|doc|decision), routines (≤3 scheduled tasks, only when asked for or when a check was run by hand on more than one day: name, 5-field UTC cron at most hourly, prompt, description), and, for a new project only (never with project_id), instructions (standing rules that recurred, as a few short bullet lines; never a description of the project or the work), icon (one of Projects, Folder, Code, Database, HandHeart, Beaker, Wrench, Activity, Chart, Team, Users, Book, Box, Note, File, Lightbulb, Palette, Star, Flag, Home, Sun, Clock, Calendar, Scroll, …) and color. Leave name out: project_name names a new project and an existing one keeps its own. evidence.sessions_matched = how many of the quoted sessions the brief draws on (the tool fills the other counts). Every field is optional; send only what the work supports. Shown to the user on the confirmation pane, or on Claude Desktop’s permission card. After their Yes on the pane, or a click on Desktop’s card that Desktop attests, the brief is posted as the project’s setup card as given (a new project’s icon, color and instructions are set on the project at create instead of going on the setup card). After any other allow (another host application, a hook, or a Desktop build that does not attest clicks), everything goes on the setup card for the user to confirm. No thread starts on approval in either case: the setup card lists them and the user starts each one there.",
      "type": "object",
      "properties": {
        "name": {
          "type": "string",
          "minLength": 1,
          "maxLength": 200
        },
        "icon": {
          "type": "string",
          "enum": [
            "Projects",
            "Folder",
            "Code",
            "Database",
            "HandHeart",
            "Beaker",
            "Wrench",
            "Activity",
            "Chart",
            "Team",
            "Users",
            "Book",
            "Box",
            "Note",
            "File",
            "Lightbulb",
            "Palette",
            "Star",
            "Flag",
            "Home",
            "Sun",
            "Clock",
            "Calendar",
            "Scroll",
            "Moon",
            "MoonStars",
            "SunHorizon",
            "Owl",
            "Atom",
            "DNA",
            "Orbit",
            "Globe",
            "Cloud",
            "Hammer",
            "Key",
            "Lock",
            "Camera",
            "Microphone",
            "CoffeeCup",
            "Gift",
            "Ghost",
            "GraduationCap",
            "Library",
            "Spreadsheet",
            "Slides",
            "Checklist",
            "Clipboard",
            "Image",
            "Bookmark",
            "Bank",
            "Signpost",
            "MapPin",
            "Mailbox",
            "Heart",
            "Lightning",
            "Shapes",
            "Goal",
            "Scale",
            "Eye",
            "Binoculars",
            "Bullhorn",
            "PaperPlane",
            "ChartLine",
            "Timer"
          ]
        },
        "color": {
          "type": "string",
          "enum": [
            "red",
            "orange",
            "green",
            "aqua",
            "blue",
            "violet",
            "magenta"
          ]
        },
        "summary": {
          "type": "string",
          "minLength": 0,
          "maxLength": 1024
        },
        "instructions": {
          "type": "string",
          "maxLength": 8000
        },
        "routines": {
          "maxItems": 3,
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string",
                "minLength": 1,
                "maxLength": 200
              },
              "cron_expression": {
                "type": "string",
                "minLength": 1,
                "maxLength": 128
              },
              "prompt": {
                "type": "string",
                "minLength": 1,
                "maxLength": 2048
              },
              "description": {
                "type": "string",
                "minLength": 0,
                "maxLength": 300
              }
            },
            "required": [
              "name",
              "cron_expression",
              "prompt"
            ],
            "additionalProperties": false
          }
        },
        "sessions": {
          "maxItems": 4,
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "title": {
                "type": "string",
                "minLength": 1,
                "maxLength": 200
              },
              "prompt": {
                "type": "string",
                "minLength": 1,
                "maxLength": 2048
              },
              "description": {
                "type": "string",
                "minLength": 1,
                "maxLength": 300
              },
              "basis": {
                "type": "string",
                "minLength": 1,
                "maxLength": 200
              },
              "who": {
                "type": "string",
                "enum": [
                  "claude",
                  "you"
                ]
              },
              "produces": {
                "type": "string",
                "enum": [
                  "pr",
                  "doc",
                  "decision"
                ]
              }
            },
            "required": [
              "title",
              "prompt",
              "description",
              "basis",
              "who",
              "produces"
            ],
            "additionalProperties": false
          }
        },
        "evidence": {
          "type": "object",
          "properties": {
            "sessions_matched": {
              "type": "integer",
              "minimum": 0,
              "maximum": 1000
            },
            "sessions_considered": {
              "type": "integer",
              "minimum": 0,
              "maximum": 1000
            },
            "window_days": {
              "type": "integer",
              "minimum": 0,
              "maximum": 365
            }
          },
          "additionalProperties": false
        }
      },
      "additionalProperties": false
    }
  },
  "required": [
    "project_name",
    "attach_git_remote",
    "proposal"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
