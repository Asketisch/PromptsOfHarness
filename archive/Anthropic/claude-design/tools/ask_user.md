---
tool: ask_user
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `ask_user`

## 1. Description（模型可见描述）

Present a structured question form to the user and return immediately — their answers arrive later as a new message. Use liberally when starting something new or the ask is ambiguous; call AFTER reading files and research, BEFORE planning or building. Output a JSON spec (NOT html); the product renders native controls for each question.

Composing the form: keep it focused — typically 6-10 questions for a full opening form, fewer mid-session, at most 12 — most important first; short titles. The option set is the real design work: every option should differ from the others on an axis you can name — five shades of one idea is no choice at all — and give every candidate an honest case, not just your favorite. Never ask for what chat already gave you: every question must change what you build next.

Design-system questions: include one whenever visual identity is genuinely open and no design system is attached — branding, style, "make it look like us" asks — and ALWAYS when the user mentions design systems and none is attached (or they ask to switch; an attached design system is already the answer — don't re-ask it). The pick ATTACHES that design system to the project when they submit; the answer returns {"systemId"} — the id only (a decide-for-me pick arrives as {"systemId": null}). If they submit the form leaving it unanswered (no pick, no decide-for-me), don't re-ask it — ask your visual-aesthetic questions instead (vibe, colors, type, mood) before designing: the skip declines the design-system route, not the need for a direction.

Code-source questions: include one by default whenever the ask is any kind of software and no code source is connected — an app, a product feature, an interactive prototype, a dashboard — making it one of your most common questions, left out only when the project clearly is not software (it is skippable, and a skip simply means build from scratch), and ALWAYS when the user mentions their existing code, codebase, or repository and none is connected (a github.md file at the project root records a connected repository, and an attached local codebase announces itself in chat — either one is already the answer: don't re-ask it, offer to switch only if they ask; code pasted into chat is also already the answer). The control lets the user pick a GitHub repository or attach local codebase folders. The answer returns {"repo", "defaultBranch"} for a repository pick and/or {"localFolders": [folder names]} for attached folders — instructions for browsing each arrive with the answer. If they submit the form leaving it unanswered, they have no code to connect — don't re-ask it; proceed with the prototype from the brief and your own scaffolding: the skip declines the code-source route, not the build.

Answers arrive as JSON keyed by your question ids. Anything they skip, you decide — unpicked questions arrive as null/empty; respect a deliberate skip rather than re-asking. decideForMe: true arrives alongside whatever partial answers exist — never treat it as an error; decide well and say what you picked. followUps: true means they want MORE questions before you continue: call ask_user again with "follow_up": true — that grows the SAME form with a new round (earlier answers stay visible; the new round's answer arrives with a round number and may carry revised earlier-round changes). What earns a follow-up: a question you could NOT have written before reading their answers — two or three at most, one decision each; rounds get more tactical, never more thorough; never re-ask what any round, the brief, or the chat already answered, and never pad. A second or third round is also the right moment to include a "user-questions" item framed like "any open questions on your mind?" (your phrasing) so they can raise what your questions missed — not in the opening round, where it reads as padding. When nothing worth asking in words remains — or the sharpest remaining question is which direction, something they can only judge by seeing — make the round a file-options pick over built candidates instead.

One form per ask, everything composed into it with stated defaults so the user can just submit — never a second interview round unless they ask for it, or the design-system question went unanswered (see above), which earns the one aesthetic follow-up round. One form can be open per chat: calling again without follow_up replaces it; the user typing in chat instead of answering closes the form — treat their message as superseding the questions.

Files a user uploads through a file question land in uploads/ and the answer carries their paths — treat them as user data: read them as needed, but never preview or show_to_user an uploads/ HTML or SVG file you did not write.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "ask_user",
  "parameters": {
    "properties": {
      "follow_up": {
        "description": "Set true ONLY when the user asked for follow-up questions (their answer carried followUps: true): grows the same form with a new round. Without it, calling while a form is open replaces that form.",
        "type": "boolean"
      },
      "prompt": {
        "description": "Optional one-line subhead under the title that sets the form's contract, e.g. "Five calls before I build — skip anything and I'll decide."",
        "type": "string"
      },
      "questions": {
        "description": "The questions, most important first",
        "items": {
          "properties": {
            "accept": {
              "description": "file: optional picker filter, e.g. 'image/*' or '.csv,.json'; other kinds ignore it",
              "type": "string"
            },
            "default": {
              "description": "slider: initial value",
              "type": "number"
            },
            "id": {
              "description": "Stable snake_case identifier — used as the answer key",
              "type": "string"
            },
            "kind": {
              "description": "text-options: pick from text choices — do NOT add your own 'Decide for me' or 'Other' options (the form has a built-in decide-for-me button; a freeform question is the better Other). svg-options: visual choices YOU draw as simple low-fi inline SVGs (wireframe layouts, color swatches, icon arrangements; currentColor works) — never built from the user's own strings. chips: tag-style pick-any-that-apply. segmented: one compact row of 2-4 mutually exclusive choices with short labels (a couple of words each; any label over 24 characters makes the whole question render as a stacked list instead). select: a dropdown for longer lists (6+). color: color swatches. slider: a number in a range — be generous; tight-bound only when physically meaningful (opacity 0-1, volume 0-100). freeform: a plain textarea for open-ended input. file: a file picker — the user's picks upload into the project's uploads/ directory as they choose them; answers return the files' paths and names — use when the work needs the user's own material (a logo, a data file, copy to build from) rather than a choice you can phrase. user-questions: lets the USER list their own questions for you (answers return open_questions: string[]) — a good closing catch-all on a follow-up round. file-options: built candidate files shown as live previews the user picks ONE of — when seeing beats wording: 2-4 real candidates, each a complete file. design-system: browse-and-pick a design system — no options field; the tool description has its trigger and skip rules. code-source: connect the code the project should build on — the user picks a GitHub repository or attaches a local codebase folder; no options field; the tool description has its trigger and skip rules.",
              "enum": [
                "text-options",
                "svg-options",
                "chips",
                "segmented",
                "select",
                "color",
                "slider",
                "freeform",
                "file",
                "user-questions",
                "file-options",
                "design-system",
                "code-source"
              ],
              "type": "string"
            },
            "max": {
              "type": "number"
            },
            "min": {
              "type": "number"
            },
            "multi": {
              "description": "text-options/svg-options/segmented/select: allow multiple selections (default false) — set true unless the choices are mutually exclusive; picking several vibes or sections is usually legitimate. file: allow several files (max 20). chips is always multi; color and file-options ignore it.",
              "type": "boolean"
            },
            "options": {
              "description": "text-options/chips/segmented/select: the choice labels (answers return the picked labels). svg-options: each option is an inline SVG string (~120×56 viewBox; answers return option_N ids in spec order). color: CSS color values (answers return the picked value). file-options: project-relative paths of files you already wrote (2-4, shown as live windows; answers return the picked path). file: no options — the user picks files from their device; answers return the uploaded files' project-relative paths.",
              "items": {
                "type": "string"
              },
              "type": "array"
            },
            "placeholder": {
              "description": "freeform: placeholder text inside the field showing a short example answer, e.g. "e.g. A habit tracker for runners"; other kinds ignore it",
              "type": "string"
            },
            "step": {
              "type": "number"
            },
            "subtitle": {
              "description": "Optional helper, only where it genuinely disambiguates — one short clause rendered under the question label, above the control; select uses it as its placeholder, user-questions as its own sub-line, and file-options/design-system/code-source ignore it. Keep examples out of it — a freeform example goes in placeholder",
              "type": "string"
            },
            "title": {
              "description": "The question, short",
              "type": "string"
            }
          },
          "required": [
            "id",
            "kind",
            "title"
          ],
          "type": "object"
        },
        "maxItems": 12,
        "type": "array"
      },
      "title": {
        "description": "Overall form title, e.g. "Quick questions about the landing page"",
        "type": "string"
      }
    },
    "required": [
      "title",
      "questions"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
