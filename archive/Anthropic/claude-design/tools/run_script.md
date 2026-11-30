---
tool: run_script
harness: claude-design
source_path: Anthropic/claude-design/claude-design.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - design
---

# `run_script`

## 1. Description（模型可见描述）

Execute an async JavaScript script to programmatically manipulate project files and images — batch operations that would be tedious as individual tool calls: read/concatenate/transform several files, find-and-replace across contents, draw on or compose images with Canvas, generate files from data.

Helpers available in the async context:

  ```js
  log(...args)                      Log output (visible to you in the result)
  await readFile(path)              Project file as UTF-8 string
  await readFileBinary(path)        Project file as a Blob
  await readImage(path)             HTMLImageElement (for canvas drawing)
  await saveFile(path, data)        data: string | Canvas (saved as PNG) | Blob
  await ls(path?)                   List file names in a directory
  await getCaptures(key)            Blob[] stashed by save_screenshot's in_memory_png_key
  createCanvas(width, height)       Canvas for drawing
  replaceText(text, find, replace)  Literal find-and-replace — prefer over String.replace(),
                                    which interprets $& $1 etc. and can corrupt currency strings
  ```

Example — load an image, draw text on it, save:

  ```js
  const img = await readImage('photo.png');
  const canvas = createCanvas(img.width, img.height);
  const ctx = canvas.getContext('2d');
  ctx.drawImage(img, 0, 0);
  ctx.font = '48px sans-serif';
  ctx.fillText('Hello!', 50, 100);
  await saveFile('photo-with-text.png', canvas);
  ```

Example — find-and-replace across a file:

  ```js
  let html = await readFile('deck.html');
  html = replaceText(html, 'Revenue: TBD', 'Revenue: $23.8M');
  await saveFile('deck.html', html);
  ```

For a single edit to one file prefer str_replace_edit (verifies the match is unique). Do NOT use this for bulk copy of binary files — use copy_files.

All saveFile calls are buffered and committed together after the script finishes; if it throws, nothing is written. A large file set commits in multiple requests — on a partial failure the error names what was already written so you can resume. Overwrites that would shrink a file by more than half are refused (truncation safeguard). Timeout: 30 seconds. Errors are returned so you can fix and retry.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `code` | `string` | Yes | `-` | Async JavaScript code to execute. Runs in a sandboxed iframe with an opaque origin — fetch() cannot reach our backend or read cross-origin responses. Use the provided helpers (log, readFile, readImage, saveFile, ls, createCanvas); direct network calls will not work the way you expect. |
| `purpose` | `string` | No | `-` | Shown to the user as the status label while the script runs. A short present-progressive phrase saying what the script does for them, in plain words — no jargon, under about 6 words: 'Analyzing your sales data', 'Watermarking product photos'. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```json
{
  "name": "run_script",
  "parameters": {
    "properties": {
      "code": {
        "description": "Async JavaScript code to execute. Runs in a sandboxed iframe with an opaque origin — fetch() cannot reach our backend or read cross-origin responses. Use the provided helpers (log, readFile, readImage, saveFile, ls, createCanvas); direct network calls will not work the way you expect.",
        "type": "string"
      },
      "purpose": {
        "description": "Shown to the user as the status label while the script runs. A short present-progressive phrase saying what the script does for them, in plain words — no jargon, under about 6 words: 'Analyzing your sales data', 'Watermarking product photos'.",
        "type": "string"
      }
    },
    "required": [
      "code"
    ],
    "type": "object"
  }
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
