---
tool: skill
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-skill-proposal-rendering.md
evidence_paths:
  - system-prompts/tool-description-skill-proposal-rendering.md
  - system-prompts/tool-description-skill-scoped-git-push-refusal.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `skill`

## 1. Description（模型可见描述）

### skill-proposal-rendering

<!--
name: "Tool Description: Skill proposal rendering"
description: "Defines when and how to render complete recurring-procedure skill proposals for user review without writing files, and requires plugin or built-in skills to be proposed as separately named new skills rather than improvements"
ccVersion: "2.1.324"
-->
Surface recurring multi-step procedures from this session as skill proposals. Render-only — calling this shows a review card in the conversation; it does not write any files or create the skill. The user reviews and saves from the card. To improve a skill, send only your changes as `edits`: the card shows the whole updated SKILL.md.

Call once with all proposals (max 3). Use it when the user asks to turn a workflow or procedure into a skill, or when the same multi-step procedure has recurred and a skill would clearly save future work. Do not call it for one-off tasks, and do not re-propose skills the user has already seen.

An improvement can only update one of the user's own skills, including one of theirs that this session lists as a plugin skill because they uploaded it to claude.ai; the tool tells you when a target is not theirs. Another plugin's skill or a built-in one can't be updated from the card. To customize one of those with this tool, propose it as a new skill under a name of its own — not the original's name, even without its plugin prefix — with a description that says when to use it instead of the original: both stay listed, and the description decides which one is used.

### skill-scoped-git-push-refusal

<!--
name: "Tool Description: Skill-scoped git push refusal"
description: "Explains that an active skill rejects dangerous or bypassing git push forms, permits a plain push to the configured remote, and forbids evasion or silent substitution"
ccVersion: "2.1.319"
variables:
  - "ACTIVE_SKILL_REFUSAL_SUBJECT"
  - "EXPLICITLY_REQUESTED_REFUSED_FORM_GUIDANCE"
-->
${ACTIVE_SKILL_REFUSAL_SUBJECT} refuses `git push` forms that force, delete, mirror or prune refs, set push options, skip the pre-push hook or name a receive-pack (tokens starting `--force`, ` -f`, ` +`, `--de`, ` -d`, ` :`, `--m`, `--pru`, `--pu`, ` -o`, `--no-veri`, `--rece`, `--e`). A plain push of the branch to the configured remote is fine. The match is on the command text, so a ref name containing one of these fragments trips it too; tell the user rather than rewriting the command to slip past. ${EXPLICITLY_REQUESTED_REFUSED_FORM_GUIDANCE}

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
