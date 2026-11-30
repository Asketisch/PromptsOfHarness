# `generalist` Subagent Prompt

## Trigger / When to Use

A general-purpose AI agent with access to all tools. Highly recommended for tasks that are turn-intensive or involve processing large amounts of data. Use this to keep the main session history lean and efficient. Excellent for:

## System Prompt

Inherits `getCoreSystemPrompt(context.config, undefined, false, false)` (non-interactive main prompt).

## Query Template

```text
${request}
```
