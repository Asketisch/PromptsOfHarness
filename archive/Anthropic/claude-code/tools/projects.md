---
tool: Projects
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `Projects`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `ProjectsInput` / `ProjectsOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `path` | `string` | No | `-` | project_read/project_write/project_delete: doc path. project_write: an existing path is replaced in place; a new bare filename (no "/") is namespaced to "claude/<name>". project_memory_read: memory file path as listed by project_memory_list. |
| `content` | `string` | No | `-` | project_write: inline doc text. Mutually exclusive with local_path. Use local_path for anything you have on disk. |
| `local_path` | `string` | No | `-` | project_write: a file inside the working directory to upload. The tool reads, encodes, and uploads directly — contents never enter your context. Mutually exclusive with content. |
| `present_to_user` | `boolean` | No | `-` | project_write: true marks this doc as the file the user needs to see — the deliverable they asked for or must act on. Defaults to false; leave it unset for routine saves, notes, and bulk writes. |
| `query` | `string` | No | `-` | project_search: knowledge-base query |
| `n` | `number` | No | `-` | project_search: number of hits (default 5) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface ProjectsInput {
  method:
    | "project_info"
    | "project_read"
    | "project_search"
    | "project_write"
    | "project_delete"
    | "project_memory_list"
    | "project_memory_read";
  /**
   * project_read/project_write/project_delete: doc path. project_write: an existing path is replaced in place; a new bare filename (no "/") is namespaced to "claude/<name>". project_memory_read: memory file path as listed by project_memory_list.
   */
  path?: string;
  /**
   * project_write: inline doc text. Mutually exclusive with local_path. Use local_path for anything you have on disk.
   */
  content?: string;
  /**
   * project_write: a file inside the working directory to upload. The tool reads, encodes, and uploads directly — contents never enter your context. Mutually exclusive with content.
   */
  local_path?: string;
  /**
   * project_write: true marks this doc as the file the user needs to see — the deliverable they asked for or must act on. Defaults to false; leave it unset for routine saves, notes, and bulk writes.
   */
  present_to_user?: boolean;
  /**
   * project_search: knowledge-base query
   */
  query?: string;
  /**
   * project_search: number of hits (default 5)
   */
  n?: number;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `ProjectsOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export type ProjectsOutput =
  | {
      method: "project_info";
      notice?: string;
      dates_notice?: string;
      name: string;
      description: string;
      instructions: string;
      docs: {
        path: string;
        created_at: string | null;
        updated_at?: string;
      }[];
      files?: {
        path: string;
        file_kind: string;
        created_at: string | null;
      }[];
      sync_sources?: {
        type: string | null;
        config: {
          [k: string]: unknown;
        };
      }[];
      knowledge: {
        knowledge_size: number;
        max_knowledge_size: number;
      };
    }
  | {
      method: "project_read";
      notice?: string;
      path: string;
      file_kind?: string;
      content?: string;
      local_file?: string;
      created_at: string | null;
      updated_at?: string;
      dates_notice?: string;
    }
  | {
      method: "project_search";
      notice?: string;
      rag: boolean;
      hits?: {
        name?: string;
        doc_uuid?: string;
        text?: string;
        updated_at?: string;
        image_attached?: boolean;
        page?: number;
      }[];
      docs?: string[];
    }
  | {
      method: "project_write";
      notice?: string;
      path: string;
      doc_uuid: string;
      replaced: boolean;
      present_to_user?: boolean;
      local_path?: string;
    }
  | {
      method: "project_delete";
      notice?: string;
      path: string;
      deleted: boolean;
    }
  | {
      method: "project_memory_list";
      notice?: string;
      files: {
        path: string;
        size_bytes: number;
        updated_at: string | null;
        truncated: boolean;
      }[];
      truncated: boolean;
    }
  | {
      method: "project_memory_read";
      notice?: string;
      path: string;
      content?: string;
      local_file?: string;
      size_bytes: number;
      updated_at: string | null;
      truncated: boolean;
    };
```

</details>
