---
tool: Read
harness: claude-code
source_path: package/sdk-tools.d.ts
evidence_paths:
  - package/sdk-tools.d.ts
  - Anthropic/claude-code/claude-code-cloud-fable-5.2.md
  - Anthropic/claude-code/claude-code-desktop-fable-5.2.md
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
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
models:
  - cloud-fable-5.2
  - desktop-fable-5.2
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

### sdk-tools.d.ts

Official `@anthropic-ai/claude-code` schema `FileReadInput` / `FileReadOutput`.

### cloud-fable-5.2

Reads a file from the local filesystem.

- `file_path` must be an absolute path.
- Reads up to 2000 lines by default.
- When you already know which part of the file you need, only read that part. This can be important for larger files.
- Results are returned using cat -n format, with line numbers starting at 1
- Reads images (PNG, JPG, …) and presents them visually. Reads PDFs via the `pages` parameter (e.g. "1-5", max 20 pages/request; required for PDFs over 10 pages). Reads Jupyter notebooks (.ipynb) as cells with outputs.
- Reading a directory, a missing file, or an empty file returns an error or system reminder rather than content.
- Do NOT re-read a file you just edited to verify — Edit/Write would have errored if the change failed, and the harness tracks file state for you.

### fable-5.1

Reads a file from the local filesystem.

- `file_path` must be an absolute path.
- By default, returns up to 25,000 tokens a call, however many lines that is. A longer file comes as its first page, or as an error that says how to read it.
- When you already know which part of the file you need, only read that part. This can be important for larger files.
- Results are returned using cat -n format, with line numbers starting at 1
- Reads images (PNG, JPG, …) and presents them visually. Reads PDFs via the `pages` parameter (e.g. "1-5", max 20 pages/request; not needed up to 10 pages). Reads Jupyter notebooks (.ipynb) as cells with outputs.
- Reading a directory, a missing file, or an empty file returns an error or system reminder rather than content.
- Do NOT re-read a file you just edited to verify — Edit/Write would have errored if the change failed, and the harness tracks file state for you.

### haiku-4.5

Reads a file from the local filesystem. You can access any file directly by using this tool.  
Assume this tool is able to read all files on the machine. If the User provides a path to a file assume that path is valid. It is okay to read a file that does not exist; an error will be returned.

Usage:
- The file_path parameter must be an absolute path, not a relative path
- By default, returns up to 25,000 tokens a call, however many lines that is. A longer file comes as its first page, or as an error that says how to read it.
- When you already know which part of the file you need, only read that part. This can be important for larger files.
- Results are returned using cat -n format, with line numbers starting at 1
- This tool allows Claude Code to read images (eg PNG, JPG, etc). When reading an image file the contents are presented visually as Claude Code is a multimodal LLM.
- This tool can read PDF files (.pdf). For large PDFs (more than 10 pages), provide the pages parameter to read specific page ranges (e.g., pages: "1-5"). Maximum 20 pages per request.
- This tool can read Jupyter notebooks (.ipynb files) and returns all cells with their outputs, combining code, text, and visualizations.
- This tool can only read files, not directories. To list files in a directory, use the registered shell tool.
- You will regularly be asked to read screenshots. If the user provides a path to a screenshot, ALWAYS use this tool to view the file at the path. This tool will work with all temporary file paths.
- If you read a file that exists but has empty contents you will receive a system reminder warning in place of file contents.
- Do NOT re-read a file you just edited to verify — Edit/Write would have errored if the change failed, and the harness tracks file state for you.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | Yes | `-` | The absolute path to the file to read |
| `offset` | `number` | No | `-` | The line number to start reading from. Only provide if the file is too large to read at once |
| `limit` | `number` | No | `-` | The number of lines to read. Only provide if the file is too large to read at once. |
| `pages` | `string` | No | `-` | Page range for PDF files (e.g., "1-5", "3", "10-20"). Only applicable to PDF files. Maximum 20 pages per request. |
| `allow_large` | `boolean` | No | `-` | Set to true to read a text file, or a line range of one, that is over the usual size limits, up to what still fits in your context. Only use this when you genuinely need all of it or the user asked for the whole file; otherwise read it in parts with offset and limit, or search it. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface FileReadInput {
  /**
   * The absolute path to the file to read
   */
  file_path: string;
  /**
   * The line number to start reading from. Only provide if the file is too large to read at once
   */
  offset?: number;
  /**
   * The number of lines to read. Only provide if the file is too large to read at once.
   */
  limit?: number;
  /**
   * Page range for PDF files (e.g., "1-5", "3", "10-20"). Only applicable to PDF files. Maximum 20 pages per request.
   */
  pages?: string;
  /**
   * Set to true to read a text file, or a line range of one, that is over the usual size limits, up to what still fits in your context. Only use this when you genuinely need all of it or the user asked for the whole file; otherwise read it in parts with offset and limit, or search it.
   */
  allow_large?: boolean;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `FileReadOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.
- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.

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
        /**
         * Set when Edit and Write would refuse the file: it starts with the UTF-16 big-endian byte-order mark (utf16be) or the UTF-32 little-endian one (utf32le), is not valid UTF-8 (not_utf8), has NUL bytes in its first 8 KB (nul), or starts with the UTF-16LE byte-order mark with an odd number of bytes (utf16le_odd_length). Never set for files of 10 MB or more, which Read does not check.
         */
        notText?: "utf16be" | "utf32le" | "not_utf8" | "nul" | "utf16le_odd_length";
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
        /**
         * Set where cells holds only some of the notebook. firstCell counts from 1.
         */
        part?: {
          firstCell: number;
          totalCells: number;
        };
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
         * Temporary directory containing extracted page images. Do not rely on it after the call and the PostToolUse hooks that it waits for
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
