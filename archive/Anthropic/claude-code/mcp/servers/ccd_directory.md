# MCP Server: `ccd_directory`

#### `mcp__ccd_directory__change_directory`

Move this session to a different project directory on the user's computer. Access is granted immediately; the session's working directory (for Bash, relative paths, and project settings) moves there when the current turn ends, so use absolute paths until then. `path` is required — the user sees and approves that exact folder (in bypass permissions mode it is granted without asking). Use this when the user's task is about an existing project and the session isn't in it yet; to let the user pick a folder themselves, use request_directory without a path.

```yaml
{
  "type": "object",
  "properties": {
    "path": {
      "description": "Absolute host path of the folder to move the session to (e.g. ~/code/my-project).",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_directory__request_directory`

Request access to a directory on the user's computer that is outside your current working directory. If you know the path, pass it — the user sees and approves it (in bypass permissions mode it is granted without asking). If you omit `path`, a native folder picker opens. Use this whenever the user asks you to work with files you don't currently have access to.

```yaml
{
  "type": "object",
  "properties": {
    "path": {
      "description": "Absolute host path to grant (e.g. ~/Downloads). Omit to open the native folder picker.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_directory__change_directory`

Move this session to a different project directory on the user's computer. Access is granted immediately; the session's working directory (for Bash, relative paths, and project settings) moves there when the current turn ends, so use absolute paths until then. `path` is required — the user sees and approves that exact folder (the user is not asked in bypass permissions mode, or in auto mode when the folder is inside a workspace they trust). Use this when the user's task is about an existing project and the session isn't in it yet; to let the user pick a folder themselves, use request_directory without a path.

```yaml
{
  "type": "object",
  "properties": {
    "path": {
      "description": "Absolute host path of the folder to move the session to (e.g. ~/code/my-project).",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_directory__request_directory`

Request access to a directory on the user's computer that is outside your current working directory. If you know the path, pass it — the user sees and approves it (the user is not asked in bypass permissions mode, or in auto mode when the folder is inside a workspace they trust). If you omit `path`, a native folder picker opens. Use this whenever the user asks you to work with files you don't currently have access to.

```yaml
{
  "type": "object",
  "properties": {
    "path": {
      "description": "Absolute host path to grant (e.g. ~/Downloads). Omit to open the native folder picker.",
      "type": "string"
    }
  },
  "$schema": "http://json-schema.org/draft-07/schema#"
}
```

#### `mcp__ccd_directory__request_directory`

Request access to a directory on the user's computer that is outside your current working directory. If you know the path, pass it — the user sees and approves it. If you omit `path`, a native folder picker opens. Use this whenever the user asks you to work with files you don't currently have access to.

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "properties": {
    "path": {
      "type": "string"
    }
  },
  "type": "object"
}
```
