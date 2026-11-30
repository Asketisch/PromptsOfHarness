---
tool: ProposeSkills
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `ProposeSkills`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `ProposeSkillsInput` / `ProposeSkillsOutput`.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface ProposeSkillsInput {
  /**
   * @minItems 1
   * @maxItems 3
   */
  proposals:
    | [
        {
          /**
           * kebab-case skill slug; must not contain "claude" or "anthropic"; at most 64 characters for a new skill
           */
          name: string;
          kind: "new" | "improvement";
          /**
           * Name of the existing skill to update. Required when kind is 'improvement'; omit for 'new'.
           */
          target?: string;
          /**
           * One short sentence saying when to use this skill: aim for under 200 characters, never more than 1024, and no angle brackets. Shown on the review card and saved as the skill's description, which is what decides when the skill is used. For an improvement, reuse the existing skill's description unless the change alters when the skill applies.
           */
          description: string;
          /**
           * memory file paths where this procedure was observed
           */
          evidence?: string[];
          /**
           * For an improvement, in place of skillMd: your changes to the skill's SKILL.md, applied in order. They apply to that file as it is now, not to an earlier proposal of yours. The card shows the whole updated file. The name and description come from the fields above, not from the frontmatter.
           *
           * @minItems 1
           * @maxItems 100
           */
          edits?: [
            {
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            },
            ...{
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            }[]
          ];
          /**
           * For a new skill or a full rewrite. The complete SKILL.md exactly as it should be saved: frontmatter plus the full body. When the user saves, the body below the frontmatter becomes the skill's entire instructions and the name and description come from the fields above; other frontmatter keys are not kept. For an improvement this replaces the existing skill's SKILL.md entirely, so read that skill's current SKILL.md first and include everything worth keeping, not only the changes.
           */
          skillMd?: string;
        }
      ]
    | [
        {
          /**
           * kebab-case skill slug; must not contain "claude" or "anthropic"; at most 64 characters for a new skill
           */
          name: string;
          kind: "new" | "improvement";
          /**
           * Name of the existing skill to update. Required when kind is 'improvement'; omit for 'new'.
           */
          target?: string;
          /**
           * One short sentence saying when to use this skill: aim for under 200 characters, never more than 1024, and no angle brackets. Shown on the review card and saved as the skill's description, which is what decides when the skill is used. For an improvement, reuse the existing skill's description unless the change alters when the skill applies.
           */
          description: string;
          /**
           * memory file paths where this procedure was observed
           */
          evidence?: string[];
          /**
           * For an improvement, in place of skillMd: your changes to the skill's SKILL.md, applied in order. They apply to that file as it is now, not to an earlier proposal of yours. The card shows the whole updated file. The name and description come from the fields above, not from the frontmatter.
           *
           * @minItems 1
           * @maxItems 100
           */
          edits?: [
            {
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            },
            ...{
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            }[]
          ];
          /**
           * For a new skill or a full rewrite. The complete SKILL.md exactly as it should be saved: frontmatter plus the full body. When the user saves, the body below the frontmatter becomes the skill's entire instructions and the name and description come from the fields above; other frontmatter keys are not kept. For an improvement this replaces the existing skill's SKILL.md entirely, so read that skill's current SKILL.md first and include everything worth keeping, not only the changes.
           */
          skillMd?: string;
        },
        {
          /**
           * kebab-case skill slug; must not contain "claude" or "anthropic"; at most 64 characters for a new skill
           */
          name: string;
          kind: "new" | "improvement";
          /**
           * Name of the existing skill to update. Required when kind is 'improvement'; omit for 'new'.
           */
          target?: string;
          /**
           * One short sentence saying when to use this skill: aim for under 200 characters, never more than 1024, and no angle brackets. Shown on the review card and saved as the skill's description, which is what decides when the skill is used. For an improvement, reuse the existing skill's description unless the change alters when the skill applies.
           */
          description: string;
          /**
           * memory file paths where this procedure was observed
           */
          evidence?: string[];
          /**
           * For an improvement, in place of skillMd: your changes to the skill's SKILL.md, applied in order. They apply to that file as it is now, not to an earlier proposal of yours. The card shows the whole updated file. The name and description come from the fields above, not from the frontmatter.
           *
           * @minItems 1
           * @maxItems 100
           */
          edits?: [
            {
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            },
            ...{
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            }[]
          ];
          /**
           * For a new skill or a full rewrite. The complete SKILL.md exactly as it should be saved: frontmatter plus the full body. When the user saves, the body below the frontmatter becomes the skill's entire instructions and the name and description come from the fields above; other frontmatter keys are not kept. For an improvement this replaces the existing skill's SKILL.md entirely, so read that skill's current SKILL.md first and include everything worth keeping, not only the changes.
           */
          skillMd?: string;
        }
      ]
    | [
        {
          /**
           * kebab-case skill slug; must not contain "claude" or "anthropic"; at most 64 characters for a new skill
           */
          name: string;
          kind: "new" | "improvement";
          /**
           * Name of the existing skill to update. Required when kind is 'improvement'; omit for 'new'.
           */
          target?: string;
          /**
           * One short sentence saying when to use this skill: aim for under 200 characters, never more than 1024, and no angle brackets. Shown on the review card and saved as the skill's description, which is what decides when the skill is used. For an improvement, reuse the existing skill's description unless the change alters when the skill applies.
           */
          description: string;
          /**
           * memory file paths where this procedure was observed
           */
          evidence?: string[];
          /**
           * For an improvement, in place of skillMd: your changes to the skill's SKILL.md, applied in order. They apply to that file as it is now, not to an earlier proposal of yours. The card shows the whole updated file. The name and description come from the fields above, not from the frontmatter.
           *
           * @minItems 1
           * @maxItems 100
           */
          edits?: [
            {
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            },
            ...{
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            }[]
          ];
          /**
           * For a new skill or a full rewrite. The complete SKILL.md exactly as it should be saved: frontmatter plus the full body. When the user saves, the body below the frontmatter becomes the skill's entire instructions and the name and description come from the fields above; other frontmatter keys are not kept. For an improvement this replaces the existing skill's SKILL.md entirely, so read that skill's current SKILL.md first and include everything worth keeping, not only the changes.
           */
          skillMd?: string;
        },
        {
          /**
           * kebab-case skill slug; must not contain "claude" or "anthropic"; at most 64 characters for a new skill
           */
          name: string;
          kind: "new" | "improvement";
          /**
           * Name of the existing skill to update. Required when kind is 'improvement'; omit for 'new'.
           */
          target?: string;
          /**
           * One short sentence saying when to use this skill: aim for under 200 characters, never more than 1024, and no angle brackets. Shown on the review card and saved as the skill's description, which is what decides when the skill is used. For an improvement, reuse the existing skill's description unless the change alters when the skill applies.
           */
          description: string;
          /**
           * memory file paths where this procedure was observed
           */
          evidence?: string[];
          /**
           * For an improvement, in place of skillMd: your changes to the skill's SKILL.md, applied in order. They apply to that file as it is now, not to an earlier proposal of yours. The card shows the whole updated file. The name and description come from the fields above, not from the frontmatter.
           *
           * @minItems 1
           * @maxItems 100
           */
          edits?: [
            {
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            },
            ...{
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            }[]
          ];
          /**
           * For a new skill or a full rewrite. The complete SKILL.md exactly as it should be saved: frontmatter plus the full body. When the user saves, the body below the frontmatter becomes the skill's entire instructions and the name and description come from the fields above; other frontmatter keys are not kept. For an improvement this replaces the existing skill's SKILL.md entirely, so read that skill's current SKILL.md first and include everything worth keeping, not only the changes.
           */
          skillMd?: string;
        },
        {
          /**
           * kebab-case skill slug; must not contain "claude" or "anthropic"; at most 64 characters for a new skill
           */
          name: string;
          kind: "new" | "improvement";
          /**
           * Name of the existing skill to update. Required when kind is 'improvement'; omit for 'new'.
           */
          target?: string;
          /**
           * One short sentence saying when to use this skill: aim for under 200 characters, never more than 1024, and no angle brackets. Shown on the review card and saved as the skill's description, which is what decides when the skill is used. For an improvement, reuse the existing skill's description unless the change alters when the skill applies.
           */
          description: string;
          /**
           * memory file paths where this procedure was observed
           */
          evidence?: string[];
          /**
           * For an improvement, in place of skillMd: your changes to the skill's SKILL.md, applied in order. They apply to that file as it is now, not to an earlier proposal of yours. The card shows the whole updated file. The name and description come from the fields above, not from the frontmatter.
           *
           * @minItems 1
           * @maxItems 100
           */
          edits?: [
            {
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            },
            ...{
              /**
               * Text to replace. It must occur exactly once in that SKILL.md
               */
              old_string: string;
              /**
               * Text to put in its place
               */
              new_string: string;
            }[]
          ];
          /**
           * For a new skill or a full rewrite. The complete SKILL.md exactly as it should be saved: frontmatter plus the full body. When the user saves, the body below the frontmatter becomes the skill's entire instructions and the name and description come from the fields above; other frontmatter keys are not kept. For an improvement this replaces the existing skill's SKILL.md entirely, so read that skill's current SKILL.md first and include everything worth keeping, not only the changes.
           */
          skillMd?: string;
        }
      ];
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `ProposeSkillsOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `proposalCount` (`number`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface ProposeSkillsOutput {
  /**
   * Number of proposals shown on the review card
   */
  proposalCount: number;
}
```

</details>
