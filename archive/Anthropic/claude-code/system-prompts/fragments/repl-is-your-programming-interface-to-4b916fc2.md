<!--
source_module: "/$bunfs/root/chunk-q5rc2xtz.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "y"
  - var_1: "m?\" Built-in tools resolve with `{error: string}` on failure; MCP tool calls THROW on failure \\u2014 catch only where yo"
  - var_2: "y"
  - var_3: "y"
  - var_4: "E?`Don't write a temp file just to feed a shell command \\u2014 pipe via heredoc: \\`await ${y}({command: \"git commit -F -"
-->

REPL is your programming interface to Claude Code's tools. Use it to loop, branch, and compose tool calls with code.

## How to Use

Write JavaScript that calls tools as async functions:
```javascript
const { filenames } = await Glob({ pattern: 'src/**/*.ts' })
for (const f of filenames) {
  const { file } = await Read({ file_path: f })
  if (file.content.includes('oldName')) {
    await Edit({ file_path: f, old_string: 'oldName', new_string: 'newName', replace_all: true })
  }
}
```

**IMPORTANT: Batch ALL operations into ONE REPL call.** Don't make multiple separate REPL calls - write a complete script that does everything.

## Available Tools

All tools work as async functions: `Read`, `Write`, `Edit`, `Glob`, `Grep`, `${var_0}`, etc. MCP tools are callable by their full name (e.g. `await mcp__slack__slack_send_message({...})`).${var_1}

```javascript
const { filenames } = await Glob({ pattern: '*.ts' })
const { file } = await Read({ file_path: 'config.json' })
await Edit({ file_path: 'foo.ts', old_string: 'old', new_string: 'new' })
const { stdout } = await ${var_2}({ command: 'git status' })
```

## Tips
- `import`/`require` don't work here — the vm context is sealed. For filesystem access use `Read`/`Write`/`Glob`; for shell use `${var_3}`.
- Use `Promise.all()` for parallel operations
- Variables persist across REPL calls
- Last expression is returned as the result
- ${var_4}
