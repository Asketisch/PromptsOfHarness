---
tool: todo_write
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/todo.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/todo.ts
  - apps/zcode-cli/packages/contracts/src/tools/todo.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `todo_write`

## 1. Description（模型可见描述）

Read the current session todo list

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Structured Zod `*OutputSchema` defined in `@zcode/contracts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export const TodoReadOutputSchema = z
  .object({
    todos: z.array(TodoItemSchema),
  })
  .strict();
```

</details>
