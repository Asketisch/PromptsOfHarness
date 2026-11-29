# StepFun / step-code

来源：[https://github.com/stepfun-ai/Step-Code](https://github.com/stepfun-ai/Step-Code)，提交：`b8afa0ab674d12fc669e752d83c38824289ea3e3`。

类型：official；许可声明：MIT. Preserve the Mario Zechner and Step Code notices where applicable.

[待核对的候选来源（55）](UNCLASSIFIED.md)

## system-prompts

- [stepcode-cli-default.md](system-prompts/stepcode-cli-default.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/system-prompt.ts) · StepCode CLI default branch without a user-supplied custom prompt. Product introduction, optional project context and skills, Step appendix and cwd are in call order. Curly-brace conditions and environment placeholders describe runtime branches.
  - [调用链证据：apps/cli/src/main.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/apps/cli/src/main.ts)
  - [调用链证据：packages/coding-agent/src/step/system-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts)
  - [调用链证据：packages/coding-agent/src/core/system-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/system-prompt.ts)

## tools

- [bash.md](tools/bash.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/bash.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [edit.md](tools/edit.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/edit.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [find.md](tools/find.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/find.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [grep.md](tools/grep.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/grep.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [ls.md](tools/ls.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/ls.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [read.md](tools/read.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/read.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [write.md](tools/write.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/tools/write.ts) · 上游同一工具文件中的工具描述及字段说明；各片段保留原文，组合不表示运行时顺序。
- [plan-mode-tools-1-1afe7ec4414d.md](tools/plan-mode-tools-1-1afe7ec4414d.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/plan-mode-tools.ts) · Literal tool or parameter description. Template expressions depend on runtime values. 同文件中可静态提取的字段说明附于后；动态参数未展开。
- [tool-description-subagent-fa5fb33b39a7.md](tools/tool-description-subagent-fa5fb33b39a7.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/subagent/tool-description.ts) · Subagent tool description lines. The dynamic agent catalog is omitted.
- [search-web-tool-263692abc29c.md](tools/search-web-tool-263692abc29c.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/search-web-tool.ts) · 静态提取的工具或参数描述字符串；动态表达式未执行，条目不保证覆盖所有参数。

## skills

- [skill-ab69bea79b65.md](skills/skill-ab69bea79b65.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/examples/extensions/dynamic-resources/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-bbf4687b1e25.md](skills/skill-bbf4687b1e25.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills-collision/first/calendar/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-b9047f050cec.md](skills/skill-b9047f050cec.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills-collision/second/calendar/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-70f3d2205529.md](skills/skill-70f3d2205529.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/consecutive-hyphens/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-ef1a15dc7a28.md](skills/skill-ef1a15dc7a28.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/disable-model-invocation/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-d93bf207c1af.md](skills/skill-d93bf207c1af.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/invalid-name-chars/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-bf50b994f66b.md](skills/skill-bf50b994f66b.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/invalid-yaml/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-01087fd8d562.md](skills/skill-01087fd8d562.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/long-name/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-d29d42238e49.md](skills/skill-d29d42238e49.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/missing-description/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-d7785749b51e.md](skills/skill-d7785749b51e.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/multiline-description/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-846552a99266.md](skills/skill-846552a99266.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/name-mismatch/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-dcdca990c458.md](skills/skill-dcdca990c458.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/nested/child-skill/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-b3ea5660eb80.md](skills/skill-b3ea5660eb80.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/no-frontmatter/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-eb42a774107b.md](skills/skill-eb42a774107b.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/quoted-colon/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-254306596001.md](skills/skill-254306596001.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/root-skill-preferred/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-74551c86bb8e.md](skills/skill-74551c86bb8e.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/root-skill-preferred/nested-child/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-897747552f21.md](skills/skill-897747552f21.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/unknown-field/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-a53604474049.md](skills/skill-a53604474049.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/unquoted-colon/SKILL.md) · Usage instructions for an example skill shipped with Step Code.
- [skill-29ed2ba4347b.md](skills/skill-29ed2ba4347b.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/test/fixtures/skills/valid-skill/SKILL.md) · Usage instructions for an example skill shipped with Step Code.

## other-prompts

- [other-independent-system-prompts.md](other-prompts/other-independent-system-prompts.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/agent-core/src/harness/compaction/branch-summarization.ts) · 这些是其他角色、模式、独立任务或动态片段，未证实属于同一次模型请求。标题顺序仅供查找，不代表运行时顺序。
  - [调用链证据：packages/agent-core/src/harness/compaction/branch-summarization.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/agent-core/src/harness/compaction/branch-summarization.ts)
  - [调用链证据：packages/agent-core/src/harness/compaction/compaction.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/agent-core/src/harness/compaction/compaction.ts)
  - [调用链证据：packages/coding-agent/src/core/compaction/branch-summarization.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/compaction/branch-summarization.ts)
  - [调用链证据：packages/coding-agent/src/core/compaction/compaction.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/compaction/compaction.ts)
  - [调用链证据：packages/coding-agent/src/core/system-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/core/system-prompt.ts)
  - [调用链证据：packages/coding-agent/src/features/plan-mode-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/plan-mode-prompt.ts)
  - [调用链证据：packages/coding-agent/src/step/system-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts)

## agent-prompts

- [implement-and-review-ab43bbdb587c.md](agent-prompts/implement-and-review-ab43bbdb587c.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/examples/extensions/subagent/prompts/implement-and-review.md) · Subagent example prompt shipped with Step Code.
- [implement-5ad884431917.md](agent-prompts/implement-5ad884431917.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/examples/extensions/subagent/prompts/implement.md) · Subagent example prompt shipped with Step Code.
- [scout-and-plan-3362370d8df1.md](agent-prompts/scout-and-plan-3362370d8df1.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/examples/extensions/subagent/prompts/scout-and-plan.md) · Subagent example prompt shipped with Step Code.
- [step-subagent-agents-1-e8d2e422e7d5.md](agent-prompts/step-subagent-agents-1-e8d2e422e7d5.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/step-subagent-agents.ts) · Literal tool or parameter description. Template expressions depend on runtime values.
- [step-subagent-agents-2-08c16e14bdef.md](agent-prompts/step-subagent-agents-2-08c16e14bdef.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/step-subagent-agents.ts) · Literal tool or parameter description. Template expressions depend on runtime values.
- [step-subagent-agents-3-4b92c6205740.md](agent-prompts/step-subagent-agents-3-4b92c6205740.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/step-subagent-agents.ts) · Literal tool or parameter description. Template expressions depend on runtime values.
- [step-subagent-agents-4-390c0ef16789.md](agent-prompts/step-subagent-agents-4-390c0ef16789.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/features/step-subagent-agents.ts) · Literal tool or parameter description. Template expressions depend on runtime values.

## tool-fragments

- [tool-profile-7bf479d92428.md](tool-fragments/tool-profile-7bf479d92428.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/tool-profile.ts) · 静态提取的工具或参数描述字符串；动态表达式未执行，条目不保证覆盖所有参数。

## tool-guidance

- [system-prompt-list-directory-94a34a942a4a.md](tool-guidance/system-prompt-list-directory-94a34a942a4a.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-find-files-5789410d8da4.md](tool-guidance/system-prompt-find-files-5789410d8da4.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-search-files-d8349eb186e0.md](tool-guidance/system-prompt-search-files-d8349eb186e0.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-search-web-d9701e376b12.md](tool-guidance/system-prompt-search-web-d9701e376b12.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-read-file-95ec2081a9e1.md](tool-guidance/system-prompt-read-file-95ec2081a9e1.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-edit-file-4e305f4bab0e.md](tool-guidance/system-prompt-edit-file-4e305f4bab0e.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-write-file-1010aa3e542b.md](tool-guidance/system-prompt-write-file-1010aa3e542b.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-run-command-13e2f6d8857a.md](tool-guidance/system-prompt-run-command-13e2f6d8857a.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-find-tools-564ba6874e78.md](tool-guidance/system-prompt-find-tools-564ba6874e78.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-task-create-06670078ecb2.md](tool-guidance/system-prompt-task-create-06670078ecb2.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-task-update-35e3477d1551.md](tool-guidance/system-prompt-task-update-35e3477d1551.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-task-get-9a3717aa1268.md](tool-guidance/system-prompt-task-get-9a3717aa1268.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-task-list-e8df919546ec.md](tool-guidance/system-prompt-task-list-e8df919546ec.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.
- [system-prompt-workflow-1275b414a59b.md](tool-guidance/system-prompt-workflow-1275b414a59b.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/b8afa0ab674d12fc669e752d83c38824289ea3e3/packages/coding-agent/src/step/system-prompt.ts) · Step system appendix rule included when this tool is active.

