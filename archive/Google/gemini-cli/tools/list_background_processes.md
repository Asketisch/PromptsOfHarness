---
tool: list_background_processes
harness: gemini-cli
source_path: packages/core/src/tools/shellBackgroundTools.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `list_background_processes`

## 1. Description（模型可见描述）

### list_background_processes

Lists all active and recently completed background shell processes orchestrating by the agent.

### list_background_processes

Reads the output log of a background shell process. Support reading tail snapshot.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `pid` | `integer` | Yes | `-` | The process ID (PID) of the background process to inspect. |
| `lines` | `integer` | No | `-` | Optional. Number of lines to read from the end of the log. Defaults to 100. |
| `delay_ms` | `integer` | No | `-` | Optional. Delay in milliseconds to wait before reading the output. Useful to allow the process to start and generate initial output. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {},
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Read`
