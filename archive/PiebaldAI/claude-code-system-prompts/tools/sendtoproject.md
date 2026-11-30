---
tool: sendtoproject
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-sendtoproject-message.md
evidence_paths:
  - system-prompts/tool-description-sendtoproject-message.md
  - system-prompts/tool-description-sendtoproject-work-brief.md
  - system-prompts/tool-parameter-sendtoproject-proposal.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `sendtoproject`

## 1. Description（模型可见描述）

### sendtoproject-message

<!--
name: "Tool Description: SendToProject message"
description: "Describes posting one approved message as the user to a new or existing Claude Project without saving project memory or posting a setup card"
ccVersion: "2.1.318"
-->
A Claude Project is a cloud workspace on claude.ai/code: it has a coordinator and threads that do the work. This tool posts one message there as the user. It is the last step of /send-to-project and works only in the turn where the user ran that command themselves: anywhere else it refuses, so when the user wants this and has not run the command, tell them to run /send-to-project. Call it with the inputs the command gives. Its confirmation pane is where the user reads the message and decides, so do not paste the message into the conversation or ask for a go-ahead before calling.

What it does. The tool first shows the user its own confirmation pane, with the message, and it does nothing unless they choose Send. Then:
- Without `project_id` it creates a personal project under the name the command chose. If `attach_git_remote` is true it also adds this folder’s GitHub origin as the project’s repository, which it reads from git itself.
- With `project_id` it uses that existing project; nothing is created and no repository is added.
- Either way it posts the message in the project as the user, with this session’s Remote Control id under it, so the project can read the session when it needs detail. The project’s Claude answers it there. It saves nothing to project memory and posts no setup card. It needs Remote Control on for this session and refuses without it.

The inputs. `proposal` takes only `summary`, which is the message. When the user typed the message themselves, with the command or in the field it opened, the tool sends their words as typed and ignores `summary`, until they ask for a change. Otherwise write it in the user’s voice, in at most three plain sentences, with no secrets, tokens or credentials. If the user declines the pane, nothing was created or sent: when the rejection carries what they want changed, revise and call again; on a bare decline, stop. After a call that went through, do not call again in this run.

### sendtoproject-work-brief

<!--
name: "Tool Description: SendToProject work brief"
description: "Describes sending an approved session brief to a new or existing Claude Project, saving it to memory and posting a setup card without starting threads"
ccVersion: "2.1.314"
-->
A Claude Project is a cloud workspace on claude.ai/code: it has a coordinator and threads that do the work. This tool is how a session’s work gets there. It is the last step of /send-to-project and works only in the turn where the user ran that command themselves: anywhere else it refuses, so when the user wants this and has not run the command, tell them to run /send-to-project. In that turn, read the folder’s context first with `${"SendToProjectContext"}`, then call this tool as soon as you have drafted the brief. Its confirmation pane is where the user reads the brief and decides, so do not paste it into the conversation or ask for a go-ahead before calling. That would make them review it twice.

What it does. The tool first shows the user its own confirmation pane, with the brief you pass and every step spelled out, and it does nothing unless they choose Yes. Then:
- Without `project_id` it creates a personal project named `project_name`, with the brief’s icon, color and instructions. If `attach_git_remote` is true it also adds this folder’s GitHub origin as the project’s repository, which it reads from git itself. There is deliberately no way to pass a URL, and the brief carries no repositories.
- With `project_id` it uses that existing project; nothing is created, no repository is added, and the project keeps its name, appearance and instructions.
- Either way it saves the brief, rendered as markdown, to project memory as ${"project-imported-context.md"} (with a line in MEMORY.md), posts it as the project’s setup card, and tells the project this session’s Remote Control id, so its coordinator can read the session when it needs detail. It starts no thread: the setup card lists the brief’s threads and the user starts each one there. It needs Remote Control on for this session and refuses without it.
Creating or looking up the project is the only step that can fail the whole call; a later step that fails comes back as a note next to the project link, so relay the notes to the user.

The inputs. `proposal` is the brief in the shape /send-to-project describes (the same object the coordinator’s propose_project_setup takes), with nothing in it you would not want stored or posted: no secrets, tokens or credentials, and identifiers copied exactly from where you read them. The pane shows the user this object as you pass it, so pass the finished brief, never a draft with placeholders. If the user declines the pane, nothing was created or sent: when the rejection carries what they want changed, revise and call again with the whole revised brief; on a bare decline, stop (once they have said what they want, they run /send-to-project again). After a call that went through, do not call again in this run. That would create a second project or post the setup card twice. `project_id` is for a run that sends to an existing project: pass the id the command gave you unchanged, keep `project_name` as a plain label, leave `proposal.name`, `proposal.icon`, `proposal.color` and `proposal.instructions` out, and set `attach_git_remote` to false.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

### Parameter Fragment `tool-parameter-sendtoproject-proposal`

<!--
name: "Tool Parameter: SendToProject proposal"
description: "Defines the message or work-brief proposal fields, limits, confirmation behavior and setup-card application rules for SendToProject"
ccVersion: "2.1.314"
variables:
  - "PROJECT_ICON_EXAMPLES"
-->
Where this tool’s description says it sends one message: summary alone, which is the message. Otherwise the brief you drafted of the work to carry on, in the propose_project_setup shape: summary (2–3 plain sentences, no markdown: what the work is, where it stands and what is left; it is also saved in project memory), sessions (≤4 threads for work left unfinished: title, self-contained prompt, one-line description, basis, who ∈ claude|you, produces ∈ pr|doc|decision), routines (≤3, only when asked for or when a check was run by hand on more than one day: name, 5-field UTC cron at most hourly, prompt, description), and, for a new project only (never with project_id), instructions (standing rules that recurred, as a few short bullet lines; never a description of the project or the work), icon (one of ${PROJECT_ICON_EXAMPLES}, …) and color. Leave name out: project_name names a new project and an existing one keeps its own. evidence.sessions_matched = how many of the quoted sessions the brief draws on (the tool fills the other counts). Every field is optional; send only what the work supports. Shown to the user on the confirmation pane, or on Claude Desktop’s permission card. After their Yes on the pane, or a click on Desktop’s card that Desktop attests, the brief is posted as the project’s setup card as given (a new project’s icon, color and instructions are set on the project at create instead of going on the setup card). After any other allow (another host application, a hook, or a Desktop build that does not attest clicks), everything goes on the setup card for the user to confirm. No thread starts on approval in either case: the setup card lists them and the user starts each one there.
