---
tool: Read
harness: claude-code
source_path: Anthropic/claude-code/claude-code-cloud-fable-5.2.md
evidence_paths:
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.md
  - Anthropic/claude-code/claude-code-fable-5.1.md
  - Anthropic/claude-code/claude-code-fable-5.2.md
  - Anthropic/claude-code/claude-code-fable-5.md
  - Anthropic/claude-code/claude-code-haiku-4.5.md
  - Anthropic/claude-code/claude-code-haiku-5.5.md
  - Anthropic/claude-code/claude-code-headless-fable-5.2.md
  - Anthropic/claude-code/claude-code-opus-4.6.md
  - Anthropic/claude-code/claude-code-opus-4.7.md
  - Anthropic/claude-code/claude-code-opus-4.8.md
  - Anthropic/claude-code/claude-code-opus-5.5.md
  - Anthropic/claude-code/claude-code-opus-5.md
  - Anthropic/claude-code/claude-code-sonnet-4.6.md
  - Anthropic/claude-code/claude-code-sonnet-5.5.md
  - Anthropic/claude-code/claude-code-sonnet-5.md
  - package/sdk-tools.d.ts
schema_origin: json-schema-snapshot
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
  - desktop-fable-5.2
  - desktop-fable-5
  - fable-5.1
  - fable-5.2
  - fable-5
  - haiku-4.5
  - haiku-5.5
  - headless-fable-5.2
  - opus-4.6
  - opus-4.7
  - opus-4.8
  - opus-5.5
  - opus-5
  - sonnet-4.6
  - sonnet-5.5
  - sonnet-5
---

# `Read`

## 1. Description（模型可见描述）

### cloud-fable-5.2

Reads a file from the local filesystem.

- `file_path` must be an absolute path.
- Reads up to 2000 lines by default.
- When you already know which part of the file you need, only read that part. This can be important for larger files.
- Results are returned using cat -n format, with line numbers starting at 1
- Reads images (PNG, JPG, …) and presents them visually. Reads PDFs via the `pages` parameter (e.g. "1-5", max 20 pages/request; required for PDFs over 10 pages). Reads Jupyter notebooks (.ipynb) as cells with outputs.
- Reading a directory, a missing file, or an empty file returns an error or system reminder rather than content.
- Do NOT re-read a file you just edited to verify — Edit/Write would have errored if the change failed, and the harness tracks file state for you.

### haiku-4.5

Reads a file from the local filesystem. You can access any file directly by using this tool.  
Assume this tool is able to read all files on the machine. If the User provides a path to a file assume that path is valid. It is okay to read a file that does not exist; an error will be returned.

Usage:
- The file_path parameter must be an absolute path, not a relative path
- By default, it reads up to 2000 lines starting from the beginning of the file
- When you already know which part of the file you need, only read that part. This can be important for larger files.
- Results are returned using cat -n format, with line numbers starting at 1
- This tool allows Claude Code to read images (eg PNG, JPG, etc). When reading an image file the contents are presented visually as Claude Code is a multimodal LLM.
- This tool can read PDF files (.pdf). For large PDFs (more than 10 pages), you MUST provide the pages parameter to read specific page ranges (e.g., pages: "1-5"). Reading a large PDF without the pages parameter will fail. Maximum 20 pages per request.
- This tool can read Jupyter notebooks (.ipynb files) and returns all cells with their outputs, combining code, text, and visualizations.
- This tool can only read files, not directories. To list files in a directory, use the registered shell tool.
- You will regularly be asked to read screenshots. If the user provides a path to a screenshot, ALWAYS use this tool to view the file at the path. This tool will work with all temporary file paths.
- If you read a file that exists but has empty contents you will receive a system reminder warning in place of file contents.
- Do NOT re-read a file you just edited to verify — Edit/Write would have errored if the change failed, and the harness tracks file state for you.

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `FileReadInput` / `FileReadOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to read |
| `offset` | `integer` | No | `-` | The line number to start reading from. Only provide if the file is too large to read at once |
| `limit` | `integer` | No | `-` | The number of lines to read. Only provide if the file is too large to read at once. |
| `pages` | `string` | No | `-` | Page range for PDF files (e.g., "1-5", "3", "10-20"). Only applicable to PDF files. Maximum 20 pages per request. |
| `allow_large` | `boolean` | No | `-` | Set to true to read a text file, or a line range of one, that is over the usual size limits, up to what still fits in your context. Only use this when you genuinely need all of it or the user asked for the whole file; otherwise read it in parts with offset and limit, or search it. |
| `_host` | `string` | No | `-` | Optional. Name of an attached machine to run this tool call on; omit it to run in this session's own environment (the default). Use only a name this session listed as attached; the result says where it ran. Choose per call by which machine the command or file path concerns; the attached-machines note says what lives where and which are reachable now. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "file_path": {
      "description": "The absolute path to the file to read",
      "type": "string"
    },
    "offset": {
      "description": "The line number to start reading from. Only provide if the file is too large to read at once",
      "type": "integer",
      "minimum": 0,
      "maximum": 9007199254740991
    },
    "limit": {
      "description": "The number of lines to read. Only provide if the file is too large to read at once.",
      "type": "integer",
      "exclusiveMinimum": 0,
      "maximum": 9007199254740991
    },
    "pages": {
      "description": "Page range for PDF files (e.g., "1-5", "3", "10-20"). Only applicable to PDF files. Maximum 20 pages per request.",
      "type": "string"
    },
    "allow_large": {
      "description": "Set to true to read a text file, or a line range of one, that is over the usual size limits, up to what still fits in your context. Only use this when you genuinely need all of it or the user asked for the whole file; otherwise read it in parts with offset and limit, or search it.",
      "type": "boolean"
    },
    "_host": {
      "description": "Optional. Name of an attached machine to run this tool call on; omit it to run in this session's own environment (the default). Use only a name this session listed as attached; the result says where it ran. Choose per call by which machine the command or file path concerns; the attached-machines note says what lives where and which are reachable now.",
      "type": "string"
    }
  },
  "required": [
    "file_path"
  ],
  "additionalProperties": false
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
- Typed contract `FileReadOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export type FileReadOutput =
  | {
      type: "text";
      file: {
        /**
         * The path to the file that was read
         */
        filePath: string;
        /**
         * The content of the file
         */
        content: string;
        /**
         * Number of lines in the returned content
         */
        numLines: number;
        /**
         * The starting line number
         */
        startLine: number;
        /**
         * Total number of lines in the file
         */
        totalLines: number;
        /**
         * True when a whole-file read was auto-paginated because it exceeded the token cap (the content is a partial first page). A programmatic signal for internal consumers; survives output reconstruction (unlike the render-time banner).
         */
        truncatedByTokenCap?: boolean;
      };
      /**
       * Set when this Read completed a saved Artifact source file: the Artifact and the version of it that now counts as viewed.
       */
      artifactRead?: {
        slug: string;
        ver: string;
      };
    }
  | {
      type: "image";
      file: {
        /**
         * Base64-encoded image data
         */
        base64: string;
        /**
         * The MIME type of the image
         */
        type: "image/jpeg" | "image/png" | "image/gif" | "image/webp";
        /**
         * Original file size in bytes
         */
        originalSize: number;
        /**
         * Image dimension info for coordinate mapping
         */
        dimensions?: {
          /**
           * Original image width in pixels
           */
          originalWidth?: number;
          /**
           * Original image height in pixels
           */
          originalHeight?: number;
          /**
           * Displayed image width in pixels (after resizing)
           */
          displayWidth?: number;
          /**
           * Displayed image height in pixels (after resizing)
           */
          displayHeight?: number;
        };
      };
    }
  | {
      type: "notebook";
      file: {
        /**
         * The path to the notebook file
         */
        filePath: string;
        /**
         * Array of notebook cells
         */
        cells: unknown[];
      };
    }
  | {
      type: "pdf";
      file: {
        /**
         * The path to the PDF file
         */
        filePath: string;
        /**
         * Base64-encoded PDF data
         */
        base64: string;
        /**
         * Original file size in bytes
         */
        originalSize: number;
      };
    }
  | {
      type: "parts";
      file: {
        /**
         * The path to the PDF file
         */
        filePath: string;
        /**
         * Original file size in bytes
         */
        originalSize: number;
        /**
         * Number of pages extracted
         */
        count: number;
        /**
         * Directory containing extracted page images
         */
        outputDir: string;
      };
      /**
       * Document page number of the first extracted page (1 when no range was requested); labels the page images in the model-facing tool_result
       */
      firstPage?: number;
      /**
       * Extracted page images, in page order. Present only transiently in-process: the page image bytes are delivered solely as image blocks in the model-facing tool_result content and are not retained on the tool_use_result, so this key is absent on the emitted/persisted result
       */
      pages?: {
        /**
         * Base64-encoded page image; empty when the page could not be processed
         */
        base64: string;
        /**
         * The MIME type of the image
         */
        mediaType: "image/jpeg" | "image/png" | "image/gif" | "image/webp";
        /**
         * Why the page could not be processed as an image; set only when base64 is empty
         */
        error?: string;
      }[];
    };
```

</details>
