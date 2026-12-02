# StepFun / step-code

来源：[https://github.com/stepfun-ai/Step-Code](https://github.com/stepfun-ai/Step-Code)，提交：`e40270cb4f937f70740334b6c5be1b67c7057862`。

类型：official；许可声明：MIT. Preserve the Mario Zechner and Step Code notices where applicable.

- [组装顺序与加载协议（assembly.md）](assembly.md)

[待核对的候选来源（557）](UNCLASSIFIED.md)

## system-prompts

- [cli-default.md](system-prompts/cli-default.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/system-prompt.ts) · StepCode CLI default branch without a user-supplied custom prompt. Product introduction, optional project context and skills, Step appendix and cwd are in call order. Curly-brace conditions and environment placeholders describe runtime branches.
  - [调用链证据：apps/cli/src/main.ts](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/apps/cli/src/main.ts)
  - [调用链证据：packages/coding-agent/src/step/system-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/step/system-prompt.ts)
- [layers/system-prompt-base-b34ee0f71b6c.md](system-prompts/layers/system-prompt-base-b34ee0f71b6c.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/system-prompt.ts) · Common prompt template preceding optional runtime documentation and context.
- [layers/plan-mode-prompt-collaboration-1-b7392dba5f89.md](system-prompts/layers/plan-mode-prompt-collaboration-1-b7392dba5f89.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/plan-mode-prompt.ts) · Literal plan-mode runtime message with its runtime expressions.
- [layers/plan-mode-prompt-collaboration-2-117b0ba32212.md](system-prompts/layers/plan-mode-prompt-collaboration-2-117b0ba32212.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/plan-mode-prompt.ts) · Literal plan-mode runtime message with its runtime expressions.
- [layers/system-prompt-appendix-fixed-29c34aef4e68.md](system-prompts/layers/system-prompt-appendix-fixed-29c34aef4e68.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/step/system-prompt.ts) · Static entries of the Step appendix. Conditional sections and environment text are assembled separately.

## tools

- [bash.md](tools/bash.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/bash.ts) · Shell command to execute
- [custom.md](tools/custom.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/grep.ts) · Search file contents for a pattern. Returns matching lines with file paths and line numbers. Respects .gitignore when ripgrep or git grep is available. Outpu...
- [edit.md](tools/edit.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/edit.ts) · Edit a single file using exact text replacement. Every edits[].oldText must match a unique, non-overlapping region of the original file. If two changes affec...
- [exit_plan_mode.md](tools/exit_plan_mode.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/plan-mode-tools.ts) · Submit the written proposal for review. Requires a readable, nonempty regular plan file. The user decides; you do not. In a host that can show the proposal a...
- [fd.md](tools/fd.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/find.ts) · Search for files by glob pattern. Returns matching file paths relative to the search directory. Respects .gitignore when fd or git ls-files is available. Out...
- [ls.md](tools/ls.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/ls.ts) · List directory contents. Returns entries sorted alphabetically, with '/' suffix for directories. Includes dotfiles. Output is truncated to ${DEFAULT_LIMIT} e...
- [read.md](tools/read.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/read.ts) · Read the contents of a file. Supports text files and images (jpg, png, gif, webp, bmp). Images are sent as attachments. For text files, output is truncated t...
- [search_web.md](tools/search_web.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/step/search-web-tool.ts) · Search query text
  - [调用链证据：packages/coding-agent/src/step/system-prompt.ts](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/step/system-prompt.ts)
- [subagent.md](tools/subagent.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/subagent/tool-description.ts) · ../step-subagent-agents.ts .stepcode Delegate tasks to specialized subagents with isolated context. Modes: single (agent + task), parallel (tasks array), cha...
- [write.md](tools/write.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/tools/write.ts) · Write content to a file. Creates the file if it doesn't exist, overwrites if it does. Automatically creates parent directories.

## subagents

- [general/prompt.md](subagents/general/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Implementation and edits; full tool access, including file writes
- [general/tool-config.md](subagents/general/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Implementation and edits; full tool access, including file writes
- [explore/prompt.md](subagents/explore/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Read-only exploration and codebase reconnaissance; cannot edit files or run commands
- [explore/tool-config.md](subagents/explore/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Read-only exploration and codebase reconnaissance; cannot edit files or run commands
- [review/prompt.md](subagents/review/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Read-only review for correctness, regressions, and missing tests; can run commands
- [review/tool-config.md](subagents/review/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Read-only review for correctness, regressions, and missing tests; can run commands
- [planner/prompt.md](subagents/planner/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Read-only analysis producing an implementation plan; can run commands
- [planner/tool-config.md](subagents/planner/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/features/step-subagent-agents.ts) · Read-only analysis producing an implementation plan; can run commands
- [example-planner/prompt.md](subagents/example-planner/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/planner.md) · Creates implementation plans from context and requirements
- [example-planner/tool-config.md](subagents/example-planner/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/planner.md) · Creates implementation plans from context and requirements
- [example-reviewer/prompt.md](subagents/example-reviewer/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/reviewer.md) · Code review specialist for quality and security analysis
- [example-reviewer/tool-config.md](subagents/example-reviewer/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/reviewer.md) · Code review specialist for quality and security analysis
- [example-scout/prompt.md](subagents/example-scout/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/scout.md) · Fast codebase recon that returns compressed context for handoff to other agents
- [example-scout/tool-config.md](subagents/example-scout/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/scout.md) · Fast codebase recon that returns compressed context for handoff to other agents
- [example-worker/prompt.md](subagents/example-worker/prompt.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/worker.md) · General-purpose subagent with full capabilities, isolated context
- [example-worker/tool-config.md](subagents/example-worker/tool-config.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/subagent/agents/worker.md) · General-purpose subagent with full capabilities, isolated context

## mcp

- [protocol.md](mcp/protocol.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/step/mcp-environment.ts) · Step Code MCP 环境变量白名单与凭据注入机制。

## skills

- [dynamic-resources/SKILL.md](skills/dynamic-resources/SKILL.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/dynamic-resources/SKILL.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。
- [dynamic-resources/dynamic.json](skills/dynamic-resources/dynamic.json) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/dynamic-resources/dynamic.json) · Skill 配套模板、配置或静态资源。
- [dynamic-resources/dynamic.md](skills/dynamic-resources/dynamic.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/examples/extensions/dynamic-resources/dynamic.md) · 内置 Skill 主入口说明书，保留原始技能目录结构。

## other-prompts

- [branch-summarization-branch-summary-prompt-83d33b964476.md](other-prompts/branch-summarization-branch-summary-prompt-83d33b964476.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/agent-core/src/harness/compaction/branch-summarization.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-summary-format-659a18a099c7.md](other-prompts/compaction-summary-format-659a18a099c7.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/agent-core/src/harness/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-summary-detail-rules-0442055ceae5.md](other-prompts/compaction-summary-detail-rules-0442055ceae5.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/agent-core/src/harness/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-summarization-prompt-2da2bc97a770.md](other-prompts/compaction-summarization-prompt-2da2bc97a770.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/agent-core/src/harness/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-update-summarization-prompt-0a6221f12811.md](other-prompts/compaction-update-summarization-prompt-0a6221f12811.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/agent-core/src/harness/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-turn-prefix-summarization-prompt-aed117b371b1.md](other-prompts/compaction-turn-prefix-summarization-prompt-aed117b371b1.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/agent-core/src/harness/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [branch-summarization-branch-summary-prompt-1b04972d5ead.md](other-prompts/branch-summarization-branch-summary-prompt-1b04972d5ead.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/compaction/branch-summarization.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-summary-format-4c4072bd0fe8.md](other-prompts/compaction-summary-format-4c4072bd0fe8.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-summary-detail-rules-895d34f204a7.md](other-prompts/compaction-summary-detail-rules-895d34f204a7.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-summarization-prompt-9723809803fc.md](other-prompts/compaction-summarization-prompt-9723809803fc.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-update-summarization-prompt-f1c87fffc5aa.md](other-prompts/compaction-update-summarization-prompt-f1c87fffc5aa.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.
- [compaction-turn-prefix-summarization-prompt-240adc39e1e8.md](other-prompts/compaction-turn-prefix-summarization-prompt-240adc39e1e8.md) · [来源](https://github.com/stepfun-ai/Step-Code/blob/e40270cb4f937f70740334b6c5be1b67c7057862/packages/coding-agent/src/core/compaction/compaction.ts) · Literal fragment of the Step session summarization prompt.

