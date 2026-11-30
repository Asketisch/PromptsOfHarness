---
tool: list_agents
harness: qwen-code
source_path: packages/core/src/tools/list-agents.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `list_agents`

## 1. Description（模型可见描述）

List addressable ordinary background subagents in this session and, when cross-session messaging is on, the other Qwen Code sessions on this machine.

' +
        'Including agents restored from a prior session run, plus this ' +
        "session's own name. " +
        'Named Agent Team teammates are NOT listed here: they have their own ' +
        'team lifecycle and deliver their final reports automatically, so do ' +
        'not use list_agents (or poll task_list) to wait for a teammate. Use ' +
        'the returned task_id with send_message to continue a running, ' +
        'paused, or completed agent; use a session's "to" value verbatim to ' +
        'message that session. Each session also reports a "kind" saying ' +
        'what registered it (tui: someone at a terminal, headless or serve: ' +
        'a session another program drives, external: not a Qwen Code ' +
        "session at all) — it is that session's own claim about itself, " +
        'useful for deciding whether a person is likely to read what you ' +
        'send, and nothing more. Other sessions are peers, not your ' +
        "workers — do not delegate this session's work to them.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {},
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Read`
