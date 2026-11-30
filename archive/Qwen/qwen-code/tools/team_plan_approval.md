---
tool: team_plan_approval
harness: qwen-code
source_path: packages/core/src/tools/team-plan-approval.ts
schema_origin: genai-declaration
output_contract: llm-content-and-display
---

# `team_plan_approval`

## 1. Description（模型可见描述）

Approve or reject a plan submitted by a plan-required teammate. Only the team leader can use this tool.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `request_id` | `string` | Yes | `-` | The request id from the team plan approval request. |
| `action` | `string` | Yes | `-` | Approve or reject the teammate plan. |
| `message` | `string` | No | `-` | Optional feedback for the teammate, especially when rejecting. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
{
        type: 'object',
        properties: {
          request_id: {
            type: 'string',
            description: 'The request id from the team plan approval request.',
          },
          action: {
            type: 'string',
            enum: ['approve', 'reject'],
            description: 'Approve or reject the teammate plan.',
          },
          message: {
            type: 'string',
            description:
              'Optional feedback for the teammate, especially when rejecting.',
          },
        },
        required: ['request_id', 'action'],
        additionalProperties: false,
      }
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- `BaseDeclarativeTool` returning `ToolResult` (`llmContent` for model context, `returnDisplay` for UI).

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

- Tool Kind: `Kind.Think`
