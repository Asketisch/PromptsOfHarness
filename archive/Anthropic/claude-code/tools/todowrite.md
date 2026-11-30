---
tool: TodoWrite
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `TodoWrite`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `TodoWriteInput` / `TodoWriteOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `todos` | `{ content: string; status: "pending" | "in_progress" | "completed"; activeForm: string;...` | Yes | `-` | The updated todo list |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface TodoWriteInput {
  /**
   * The updated todo list
   */
  todos: {
    content: string;
    status: "pending" | "in_progress" | "completed";
    activeForm: string;
  }[];
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `TodoWriteOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Output fields: `oldTodos` (`{ content: string; status: "pending" | "in_progress" | "completed"; activeForm: string;...`), `newTodos` (`{ content: string; status: "pending" | "in_progress" | "completed"; activeForm: string;...`)

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface TodoWriteOutput {
  /**
   * The todo list before the update
   */
  oldTodos: {
    content: string;
    status: "pending" | "in_progress" | "completed";
    activeForm: string;
  }[];
  /**
   * The todo list after the update
   */
  newTodos: {
    content: string;
    status: "pending" | "in_progress" | "completed";
    activeForm: string;
  }[];
}
```

</details>
