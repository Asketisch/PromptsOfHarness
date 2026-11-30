---
tool: skill
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/skill.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/skill.ts
  - apps/zcode-cli/packages/contracts/src/tools/skill.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `skill`

## 1. Description（模型可见描述）

Invoke a skill.

A skill is a packaged set of instructions the user or project has set up for a particular kind of task (deploy steps, a review checklist, a repo-specific workflow). Available skills appear in a system-reminder listing with one-line descriptions. When the task at hand is one a listed skill covers, call this tool first — the skill's instructions load into the turn for you to follow in place of your default approach. Users may also ask for one by name (`/<name>`, or "slash command"); that's a request to invoke it.

- `skill`: exact name from the listing, no leading slash. Plugin skills use `plugin:skill`.
- `args`: optional arguments to pass through.

Only names from the listing (or that the user typed explicitly) are valid. Built-in CLI commands (`/help`, `/clear`, …) aren't skills. If a `<command-name>` block is already present this turn, the skill is loaded — follow it directly rather than calling again.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `skill` | `string` | Yes | `-` | The name of a skill from the available-skills list. Do not guess names. |
| `args` | `string` | No | `-` | Optional arguments for the skill |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  skill: z
    .string()
    .describe("The name of a skill from the available-skills list. Do not guess names."),
  args: z.string().optional().describe("Optional arguments for the skill"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const SkillStructuredOutputSchema = z
  .object({
    name: z.string(),
    content: z.string(),
    baseDirectory: z.string(),
    truncated: z.boolean(),
  })
  .strict();
```

</details>
