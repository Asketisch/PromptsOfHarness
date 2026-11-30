${AGENT_DESCRIPTION_FIRST_LINE}

The Agent tool launches specialized agents (subprocesses) that autonomously handle complex tasks. Each agent type has specific capabilities and tools available to it.

Available agent types and the tools they have access to:

---

## 工具描述 1

Top-level regular subagents: explicit value > definition background > agents.defaultBackground (true: background, false: foreground; default: true). Set to false for foreground execution with an inline result. Set to true for an interactive fork to receive its completion notification; headless forks always run in the background. Nested agents run in the foreground unless run_in_background is explicitly true, which is rejected because they cannot receive background completion notifications. Unnamed caller-owned working_dir launches run in the foreground; explicit run_in_background: true is rejected, while a configured background default is rejected at the top level and downgraded to the foreground for nested launches because the caller owns the worktree lifecycle. A configured default comes from a subagent definition with background: true.

## 描述 2

A short (3-5 word) description of the task

## 描述 3

The task for the agent to perform

## 描述 4

ID of the todo this top-level agent execution implements. Use an ID from the current todo list when one exists.

## 描述 5

The named agent type to use, or "fork" to inherit the parent conversation context

## 描述 6

Only valid with subagent_type "fork". Omit it or use "all" to inherit the full parent conversation; use a positive integer string such as "3" to inherit the most recent three real user turns. Tool responses and pure system reminders do not count as turns.

## 描述 7

Only valid with subagent_type "fork". Exact tool names and MCP server patterns this fork may execute. Entries cannot have surrounding whitespace; wildcard entries must be "mcp__*" or a trailing MCP tool-prefix pattern such as "mcp__github__read_*". The model-visible tool declarations remain unchanged for prompt-cache sharing, while the task prompt tells the fork about the restriction. Forks can never execute ask_user_question; omit fork_tools to allow every other inherited tool, or use an empty array to reject every tool call.

## 描述 8

Only valid with subagent_type "fork". Loads a project profile from .qwen/fork-profiles/<name>.md and applies its tools and optional promptHint. Cannot be combined with fork_tools.

## 描述 9

Isolation mode. 'worktree' creates a temporary git worktree under the configured worktree.root directory (default <projectRoot>/.qwen/worktrees/agent-<7hex>) so the agent works on an isolated copy of the repo. The worktree is auto-removed if the agent makes no changes; otherwise the worktree path and branch are returned in the result.

## 描述 10

Pin a sub-agent or named teammate to an EXISTING, caller-owned git worktree of this repo (absolute path, or relative to the current directory). Unlike 'isolation', the worktree is NOT created or cleaned up by Agent. Relative file, shell, and search operations resolve inside it. This is a cwd pin, not a filesystem sandbox: explicit absolute paths can still reach outside. The path must be a registered linked worktree of this repository. If both working_dir and isolation are provided, isolation is ignored.

## 描述 11

User-defined model grade for this subagent. Custom agents with an explicit model keep their configured model. Omit it to use the agent default.
