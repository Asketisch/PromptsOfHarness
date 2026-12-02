# MCP Server: `claude_ai_Google_Drive`

#### `mcp__claude_ai_Google_Drive__search_files`

Search for Drive files using a structured query (syntax: `query_term operator values`). Only terms in this list are supported. Combine clauses with `and`, `or`, `not`, and parentheses. String values must be single-quoted; escape embedded quotes as `\'`. Do NOT include document type terms (e.g., 'presentation', 'slides', 'deck', 'document', 'doc', 'spreadsheet', 'sheet', 'pdf', 'folder') inside `title contains '...'` or `fullText contains '...'` clauses. Separate title keywords from file type terms. Instead map them to `mimeType` clauses in the query (e.g., 'slides' -> `mimeType = 'application/vnd.google-apps.presentation'`). Query terms & operators: - `title` (ops: contains, =, !=) — file title - `fullText` (ops: contains) — title or body text - `mimeType` (ops: contains, =, !=) — MIME type - `modifiedTime`, `viewedByMeTime`, `createdTime` (ops: `<=`, `<`, `=`, `!=`, `>`, `>=`). Use RFC 3339 UTC, e.g., `2012-06-04T12:00:00-08:00`. Date types not comparable. - `parentId` (ops: `=`, `!=`). Use `'root'` for the user's "My Drive". - `owner` (ops: `=`, `!=`). Use `'me'` for the requesting user. - `sharedWithMe` (ops: `=`, `!=`). Values: `true` or `false`. Other operators: `and`, `or`, `not`. Examples: - `title contains 'hello' and title contains 'goodbye'` - `modifiedTime > '2024-01-01T00:00:00Z' and (mimeType contains 'image/' or mimeType contains 'video/')` - `parentId = '1234567'` - `fullText contains 'hello'` - `owner = 'test@example.org'` - `sharedWithMe = true` - `owner = 'me'` (for files owned by the user) Use `next_page_token` to paginate. An empty response means no more results.

```json
{
  "description": "Request to search files.",
  "properties": {
    "excludeContentSnippets": {
      "description": "If true, the content snippet will be excluded from the response.",
      "type": "boolean"
    },
    "pageSize": {
      "description": "The maximum number of files to return in each page.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "query": {
      "description": "The search query.",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__list_recent_files`

Call this tool to find recent files for a user specified a sort order. Default sort order is `recency`. Supported sort orders are: - `recency`: The most recent timestamp from the file's date-time fields. - `lastModified`: The last time the file was modified by anyone. - `lastModifiedByMe`: The last time the file was modified by the user. The default page size is 10. Utilize `next_page_token` to paginate through the results.

```json
{
  "description": "Request to list files.",
  "properties": {
    "excludeContentSnippets": {
      "description": "If true, the content snippet will be excluded from the response.",
      "type": "boolean"
    },
    "orderBy": {
      "description": "The sort order for the files.",
      "type": "string"
    },
    "pageSize": {
      "description": "The maximum number of files to return.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__get_file_metadata`

Call this tool to find general metadata about a user's Drive file. If the file is not found, try using other tools like `search_files` to find the file the user is requesting.

```json
{
  "description": "Request to get the file.",
  "properties": {
    "excludeContentSnippets": {
      "description": "If true, the content snippet will be excluded from the response.",
      "type": "boolean"
    },
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__get_file_permissions`

Call this tool to list the permissions of a Drive File.

```json
{
  "description": "Request to get file permissions.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to get permissions for.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__read_file_content`

Call this tool to fetch a natural language representation of a known Drive file, and if specified, its comments. REQUIREMENTS & WORKFLOW: - `fileId` is required. You MUST pass an exact Drive file ID returned by a previous discovery tool (`search_files` or `list_recent_files`) or provided explicitly in the user prompt. - NEVER guess, invent, or hallucinate a `fileId` string from a file title or name. - If given a file title, name, or topic without an explicit `fileId`, you MUST FIRST call `search_files` to find the file and retrieve its `fileId` before invoking this tool. The file content may be incomplete for very large files. The text representation will change over time, so don't make assumptions about the particular format of the text returned by this tool. If supported and specified, comment tags will be included in the content. Supported Mime Types: - `application/vnd.google-apps.document` (supports comments) - `application/vnd.google-apps.presentation` (supports comments) - `application/vnd.google-apps.spreadsheet` (supports comments) - `application/pdf` - `application/msword` - `application/vnd.openxmlformats-officedocument.wordprocessingml.document` - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` - `application/vnd.openxmlformats-officedocument.presentationml.presentation` - `application/vnd.oasis.opendocument.spreadsheet` - `application/vnd.oasis.opendocument.presentation` - `application/x-vnd.oasis.opendocument.text` - `image/png` - `image/jpeg` - `image/jpg` If the file is not found, try using other tools like `search_files` to find the file the user is requesting using keywords.

```json
{
  "description": "Request to read file content with support for fetching comments.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "includeComments": {
      "description": "Whether to include comments in the response. Comments will be inlined in the text content of the file with a mapping to the comment threads. Note: Comments are only supported for Google Docs, Slides, and Sheets.",
      "type": "boolean"
    }
  },
  "required": [
    "fileId"
  ],
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__download_file_content`

Call this tool to download the content of a Drive file as a base64 encoded string. If the file is a Google Drive first-party mime type, the `exportMimeType` field is required and will determine the format of the downloaded file. If the file is not found, try using other tools like `search_files` to find the file the user is requesting. If the user wants a natural language representation of their Drive content, use the `read_file_content` tool (`read_file_content` should be smaller and easier to parse).

```json
{
  "description": "Defines a request to download a file's content.",
  "properties": {
    "exportMimeType": {
      "description": "Optional. For Google native files, the MIME type to export the file to, ignored otherwise. Defaults to text if not specified.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__create_file`

Call this tool to create or upload a File to Google Drive. If uploading content, prefer "text_content" for text content. For non-UTF8 contents, use the "base64_content" field and base64 encode the data to set on that field. Returns a single File object upon successful creation. The following Google first-party mime types can be created without providing content: - `application/vnd.google-apps.document` - `application/vnd.google-apps.spreadsheet` - `application/vnd.google-apps.presentation` Folders can be created by setting the mime type to `application/vnd.google-apps.folder`. When uploading content, the `content_mime_type` field is required and should match the type of the content being uploaded. By default, supported content will be converted to Google first-party mime types. To disable conversions for first-party mime types, set `disable_conversion_to_google_type` to true.

```json
{
  "description": "Request to upload a file.",
  "properties": {
    "base64Content": {
      "description": "Optional. The base64 encoded content to upload. It's an error to set this and text_content.",
      "type": "string"
    },
    "content": {
      "description": "The content of the file encoded as base64. The content field should always be base64 encoded regardless of the mime type of the file. DEPRECATED. Use base64_content or text_content instead.",
      "type": "string"
    },
    "contentMimeType": {
      "description": "The mime type of the content being uploaded. Required when any type of content is provided.",
      "type": "string"
    },
    "disableConversionToGoogleType": {
      "description": "Set to true to retain the passed in content mime type and not convert to a Google type. For example, without this a text/plain content mime type will be converted to to an application/vnd.google-apps.document. Has no effect for types that do not have a Google equivalent.",
      "type": "boolean"
    },
    "mimeType": {
      "description": "DEPRECATED. DO NOT USE!! Set content_mime_type instead.",
      "type": "string"
    },
    "parentId": {
      "description": "The parent id of the file.",
      "type": "string"
    },
    "textContent": {
      "description": "Optional. The (UTF-8) text content to upload. It's an error to set this and base64_content.",
      "type": "string"
    },
    "title": {
      "description": "The title of the file.",
      "type": "string"
    }
  },
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__copy_file`

Call this tool to copy an existing File in Google Drive. The tool allows specifying a new title and a parent folder for the copy. If the title is not specified, the copy title will be 'Copy of {original title}'If the parent folder is not specified, the copy will be created in the same folder as the original file, unless the requesting user does not have write access to that folder, in which case the copy will be created in the user's root folder.Returns the newly created File object upon successful copying.

```json
{
  "description": "Request to copy a file.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to copy.",
      "type": "string"
    },
    "parentId": {
      "description": "The parent id of the newly created file. If empty, the file will be created with the same parent as the original file.",
      "type": "string"
    },
    "title": {
      "description": "The title of the newly created file. If empty, the title will be 'Copy of [original file title]'.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "type": "object"
}
```

#### `mcp__claude_ai_Google_Drive__copy_file`

Call this tool to copy an existing File in Google Drive.  
The tool allows specifying a new title and a parent folder for the copy.  
If the title is not specified, the copy title will be 'Copy of {original title}'.  
If the parent folder is not specified, the copy will be created in the same folder as the original file, unless the requesting user does not have write access to that folder, in which case the copy will be created in the user's root folder.  
Pregenerated file IDs (`pregeneratedId`, obtained from `generate_ids`) are supported when copying non-Google Workspace files.  
Returns the newly created File object upon successful copying.


```yaml
{
  "type": "object",
  "description": "Request to copy a file.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to copy.",
      "type": "string"
    },
    "parentId": {
      "description": "The parent id of the newly created file. If empty, the file will be created with the same parent as the original file.",
      "type": "string"
    },
    "pregeneratedId": {
      "description": "Optional. The pregenerated id of the newly created file, obtained from the `generate_ids` tool. Supported for binary/blob files; not supported for native Google Workspace document types.",
      "type": "string"
    },
    "title": {
      "description": "The title of the newly created file. If empty, the title will be 'Copy of {original file title}'.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__create_file`

FILE REFERENCES: to upload a file you can read here, don't type its base64; set base64Content to a file reference, sha256:<64 lowercase hex>:`<its absolute path, with / between folders>`. The app fills in the file's content when the call runs. Call this tool to create or upload a File to Google Drive.

If uploading content, prefer `textContent` for text content. For non-UTF8 contents, use the `base64Content` field and base64 encode the data to set on that field.

Returns a single File object upon successful creation.

The following Google first-party mime types can be created without providing content:

 - `application/vnd.google-apps.document`
 - `application/vnd.google-apps.spreadsheet`
 - `application/vnd.google-apps.presentation`

Folders can be created by setting the mime type to `application/vnd.google-apps.folder`.

When uploading content, the `contentMimeType` field is required and should match the type of the content being uploaded.

By default, supported content will be converted to Google first-party mime types.

To disable conversions for first-party mime types, set `disableConversionToGoogleType` to true.

Pregenerated file IDs (`pregeneratedId`, obtained from `generate_ids`) are supported for non-Google Workspace files and folders (`application/vnd.google-apps.folder`). When uploading content with `pregeneratedId`, `disableConversionToGoogleType` must be set to true.


```yaml
{
  "type": "object",
  "description": "Request to upload a file.",
  "properties": {
    "base64Content": {
      "description": "Optional. The base64 encoded content to upload. It's an error to set this and `textContent`.",
      "type": "string"
    },
    "content": {
      "deprecated": true,
      "description": "Deprecated: Use `base64Content` or `textContent` instead. The content of the file encoded as base64. The content field should always be base64 encoded regardless of the mime type of the file.",
      "type": "string"
    },
    "contentMimeType": {
      "description": "The mime type of the content being uploaded. Required when any type of content is provided.",
      "type": "string"
    },
    "disableConversionToGoogleType": {
      "description": "Set to true to retain the passed in content mime type and not convert to a Google type. For example, without this a `text/plain` content mime type will be converted to to `application/vnd.google-apps.document`. Has no effect for types that do not have a Google equivalent.",
      "type": "boolean"
    },
    "inheritedPermissionsDisabled": {
      "description": "Set to true to disable inherited permissions on the created folder, restricting access to only users with direct permissions on the folder.",
      "type": "boolean"
    },
    "mimeType": {
      "deprecated": true,
      "description": "Deprecated: DO NOT USE!! Set `contentMimeType` instead.",
      "type": "string"
    },
    "parentId": {
      "description": "The parent id of the file.",
      "type": "string"
    },
    "pregeneratedId": {
      "description": "Optional. The pregenerated id of the file to create, obtained from the `generate_ids` tool. Supported for binary/blob files and folders (`application/vnd.google-apps.folder`); not supported for native Google Workspace document types. When uploading content with a pregenerated id, `disableConversionToGoogleType` must be set to true.",
      "type": "string"
    },
    "textContent": {
      "description": "Optional. The (UTF-8) text content to upload. It's an error to set this and `base64Content`.",
      "type": "string"
    },
    "title": {
      "description": "Required. The title of the file.",
      "type": "string"
    }
  },
  "required": [
    "title"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__download_file_content`

Call this tool to download the content of a Drive file as a base64 encoded string.

If the file is a Google Drive first-party mime type, the `exportMimeType` field specifies the desired export mime type. When the field is unset, defaults to plain text types (e.g. `text/plain`, `text/csv`).

If the file is not found, try using other tools like `search_files` to find the file the user is requesting.

If the user wants a natural language representation of their Drive content, use the `read_file_content` tool (`read_file_content` should be smaller and easier to parse).


```yaml
{
  "type": "object",
  "description": "Defines a request to download a file's content.",
  "properties": {
    "exportMimeType": {
      "description": "Optional. For Google native files, the MIME type to export the file to, ignored otherwise. Defaults to text if not specified.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "revisionId": {
      "description": "Optional. The revision id for the version of the file to download. If not specified, the latest revision will be downloaded.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__get_file_metadata`

Call this tool to find general metadata about a user's Drive file.

Context window token management can be tuned via `snippetVerbosity` (default is `SnippetVerbosity.DETAILED`) or if only metadata is needed, use `excludeContentSnippets`.

If the file is not found, try using other tools like `search_files` to find the file the user is requesting.


```yaml
{
  "type": "object",
  "description": "Request to get the file.",
  "properties": {
    "excludeContentSnippets": {
      "description": "If `true`, the content snippet will be excluded from the response. Must not be set to `true` if `snippetVerbosity` is specified.",
      "type": "boolean"
    },
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "includeExternalityState": {
      "description": "Optional. When true, also returns `externality_state`. Defaults to `false`.",
      "type": "boolean"
    },
    "includeRichMetadata": {
      "description": "Optional. When true, also returns `owner_name`, `last_modifying_user_name`, `last_modifying_user_email`, `visibility`, and `last_commented_time`. Defaults to `false`.",
      "type": "boolean"
    },
    "snippetVerbosity": {
      "description": "Optional. Set to specify how verbose the snippets should be. Defaults to `DETAILED` if not set. Must not be set if `excludeContentSnippets` is `true`.",
      "enum": [
        "UNSPECIFIED",
        "BRIEF",
        "MEDIUM",
        "DETAILED",
        "MAX_ALLOWED"
      ],
      "type": "string",
      "x-google-enum-descriptions": [
        "",
        "Limits the returned snippet to about 1000 characters.",
        "Limits the returned snippet to about 2500 characters.",
        "Limits the returned snippet to about 5000 characters.",
        "The verbosity is greatly increased, limited by the overall response size."
      ]
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__get_file_permissions`

Call this tool to list the permissions of a Drive File.


```yaml
{
  "type": "object",
  "description": "Request to get file permissions.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to get permissions for.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__get_shared_drive_metadata`

Call this tool to find general metadata about a user's shared drive.

If the shared drive is not found, try using other tools like `list_shared_drives` to find the shared drive the user is requesting.


```yaml
{
  "type": "object",
  "description": "Request to get a shared drive.",
  "properties": {
    "sharedDriveId": {
      "description": "Required. The ID of the shared drive to get.",
      "type": "string"
    }
  },
  "required": [
    "sharedDriveId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__list_file_revisions`

Call this tool to list the revisions of a Google Drive file.

If the file is not found, try using other tools like `search_files` to find the file the user is requesting.


```yaml
{
  "type": "object",
  "description": "Request to list file revisions.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to list revisions for.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__list_recent_files`

Call this tool to find recent files for a user specified a sort order. Default sort order is `recency` if orderBy is not set or set to an unsupported value.

Context window token management can be tuned via `snippetVerbosity` (default is `SnippetVerbosity.DETAILED`) or if only metadata is needed, use `excludeContentSnippets`.

Supported sort orders are:

 - `recency`: The most recent timestamp from the file's date-time fields.
 - `lastModified`: The last time the file was modified by anyone.
 - `lastModifiedByMe`: The last time the file was modified by the user.

The default page size is 10. Utilize `nextPageToken` to paginate through the results.


```yaml
{
  "type": "object",
  "description": "Request to list files.",
  "properties": {
    "excludeContentSnippets": {
      "description": "If `true`, the content snippet will be excluded from the response. Must not be set to `true` if `snippetVerbosity` is specified.",
      "type": "boolean"
    },
    "includeExternalityState": {
      "description": "Optional. When true, also returns `externality_state` for each file. Defaults to `false`.",
      "type": "boolean"
    },
    "orderBy": {
      "description": "The sort order for the files.",
      "type": "string"
    },
    "pageSize": {
      "description": "The maximum number of files to return.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "snippetVerbosity": {
      "description": "Optional. Set to specify how verbose the snippets should be. Defaults to `DETAILED` if not set. Must not be set if `excludeContentSnippets` is `true`.",
      "enum": [
        "UNSPECIFIED",
        "BRIEF",
        "MEDIUM",
        "DETAILED",
        "MAX_ALLOWED"
      ],
      "type": "string",
      "x-google-enum-descriptions": [
        "",
        "Limits the returned snippet to about 1000 characters.",
        "Limits the returned snippet to about 2500 characters.",
        "Limits the returned snippet to about 5000 characters.",
        "The verbosity is greatly increased, limited by the overall response size."
      ]
    }
  }
}
```

#### `mcp__claude_ai_Google_Drive__list_shared_drives`

Search for shared drives using a structured query (syntax: `query_term operator values`).

Query terms & operators:

 - `name` (ops: contains, =, !=) — shared drive name

Other operators: `and`, `or`, `not`.

Combine clauses with `and`, `or`, `not`, and parentheses. String values must be single-quoted; escape embedded quotes as `\'`.

Examples:

 - `name contains 'hello' and name contains 'goodbye'`

Use `nextPageToken` to paginate. An empty response means no more results.


```yaml
{
  "type": "object",
  "description": "Request to list shared drives.",
  "properties": {
    "pageSize": {
      "description": "The maximum number of shared drives to return in each page.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "query": {
      "description": "The query to search for shared drives.",
      "type": "string"
    }
  }
}
```

#### `mcp__claude_ai_Google_Drive__read_file_content`

Call this tool to fetch a natural language representation of a known Drive file, and if specified, its comments.

REQUIREMENTS & WORKFLOW:
 - `fileId` is required. You MUST pass an exact Drive file ID returned by a previous discovery tool (`search_files` or `list_recent_files`) or provided explicitly in the user prompt.
 - If given a file title, name, or topic without an explicit `fileId`, you MUST FIRST call `search_files` to find the file and retrieve its `fileId` before invoking this tool.
 - Set `includeComments` to `true` when the user asks about comments, feedback, action items, open questions, or discussion threads on the file, or before replying to or resolving a comment.

The file content may be incomplete for very large files. The text representation will change over time, so don't make assumptions about the particular format of the text returned by this tool. If supported and specified, comment tags will be included in the content.

Supported Mime Types:

 - `application/vnd.google-apps.document` (supports comments)
 - `application/vnd.google-apps.presentation` (supports comments)
 - `application/vnd.google-apps.spreadsheet` (supports comments)
 - `application/pdf`
 - `application/msword`
 - `application/vnd.openxmlformats-officedocument.wordprocessingml.document`
 - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
 - `application/vnd.openxmlformats-officedocument.presentationml.presentation`
 - `application/vnd.oasis.opendocument.spreadsheet`
 - `application/vnd.oasis.opendocument.presentation`
 - `application/x-vnd.oasis.opendocument.text`
 - `image/png`
 - `image/jpeg`
 - `image/jpg`
 - `text/*`
 - `video/*` (when a transcript is available)

If the file is not found, try using other tools like `search_files` to find the file the user is requesting using keywords.


```yaml
{
  "type": "object",
  "description": "Request to read file content with support for fetching comments.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "includeComments": {
      "description": "Whether to include comments in the response. Set to true when the user asks about comments, feedback, action items, open questions, or discussion threads on the file, or before replying to or resolving a comment. Comments will be inlined in the text content of the file with a mapping to the comment threads. Note: Comments are only supported for Google Docs, Slides, and Sheets.",
      "type": "boolean"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__request_access`

Call this tool to request access to a Google Drive file.

```yaml
{
  "type": "object",
  "description": "Request to request access to a file.",
  "properties": {
    "emailMessage": {
      "description": "Optional. Optional message embedded in the request. This will appear in the email sent to the owner of the file.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to request access to.",
      "type": "string"
    },
    "role": {
      "description": "Required. The role to request. Supported roles (in descending order of access level): * `writer` * `commenter` * `reader`",
      "type": "string"
    }
  },
  "required": [
    "fileId",
    "role"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__search_files`

Search for Drive files using a structured query (syntax: `query_term operator values`). Only terms in this list are supported.  
Combine clauses with `and`, `or`, `not`, and parentheses. String values must be single-quoted; escape embedded quotes as `\'`.  
Context window token management can be tuned via `snippetVerbosity` (default is `SnippetVerbosity.DETAILED`) or if only metadata is needed, use `excludeContentSnippets`.  
To display a folder hierarchy, directory tree structure, or recursive directory and file counts, prefer `get_folder_tree` (when available) over emulating tree traversal with `search_files`; use `search_files` first only if you need to look up a named folder's ID.

Use `title contains` instead of `title =` when searching by file or folder name, unless the user explicitly asks for an exact full-title match. Do NOT include document type terms (e.g., 'presentation', 'slides', 'deck', 'document', 'doc', 'spreadsheet', 'sheet', 'pdf', 'folder', 'project') inside `title` or `fullText` clauses. Separate title keywords from file type terms and map them to `mimeType` clauses in the query.

Where a folder ID is expected (`parentId`, `ancestors`), `'root'` means the user's "My Drive".

Query terms & operators:

 - `title` (ops: contains, =, !=) — file title
 - `fullText` (ops: contains) — title or body text
 - `mimeType` (ops: contains, =, !=) — MIME type
 - `modifiedTime`, `viewedByMeTime`, `createdTime` (ops: `<=`, `<`, `=`, `!=`, `>`, `>=`). Use RFC 3339 UTC, e.g., `2012-06-04T12:00:00-08:00`. Date types not comparable.
 - `parentId` (ops: `=`, `!=`). Direct children only.
 - `ancestors` (use `'<folderId>' in ancestors`). Files anywhere under the folder, including nested subfolders. Recently moved files may take a short time to appear.
 - `owner` (ops: `=`, `!=`). Use `'me'` for the requesting user.
 - `readers`, `writers` (use `'me' in readers` or `'user@example.com' in writers`).
 - `creator` (ops: `=`, `!=`). `'me'` or an email — who created the file.
 - `sharedFrom` (ops: `=`, `!=`). An email — who shared the file with the user.
 - `sharedTo` (ops: `=`, `!=`). An email — who the user shared the file with.
 - `visibility` (ops: `=`, `!=`): `'anyoneWithLink'`, `'anyoneCanFind'`, `'anyone'`, `'domainWithLink'`, `'domainCanFind'`, `'domain'`, `'limited'` (not shared via link, domain or publicly), `'external'` (shared with people outside the user's organization).
 - `sharedWithMe`, `starred` (ops: `=`, `!=`). `true` or `false`.
 - `folderProperties` (use `'value' in folderProperties`): `'syncedComputer'` (synced computer), `'syncFolder'` (synced folder).
 - `followUp` (ops: `=`, `!=`): `'assignedcomments'` (aliases `'todos'`, `'actionitems'`), `'suggestions'`, `'any'` — files with open follow-ups for the user.
 - `trashed` (ops: `=`, `!=`). `true` or `false` (default `false`).

Other operators: `and`, `or`, `not`, `in`.

Examples:

 - `title contains 'hello' and title contains 'goodbye'`
 - `modifiedTime > '2024-01-01T00:00:00Z' and (mimeType contains 'image/' or mimeType contains 'video/')`
 - `mimeType = 'application/vnd.google-apps.project'` (for Drive projects)
 - `parentId = '1234567'` (direct children of a folder)
 - `'1234567' in ancestors and mimeType = 'application/pdf'` (PDFs anywhere under a folder)
 - `fullText contains 'hello'`
 - `owner = 'test@example.org'`
 - `sharedWithMe = true`
 - `starred = true`
 - `owner = 'me'` (for files owned by the user)
 - `'colleague@example.org' in writers and sharedFrom = 'colleague@example.org'`
 - `owner = 'me' and visibility = 'anyone'` (user's files shared publicly or by link)
 - `'syncedComputer' in folderProperties`

Use `nextPageToken` to paginate. Duplicate results can occur across page boundaries. An empty response means no more results.


```yaml
{
  "type": "object",
  "description": "Request to search files.",
  "properties": {
    "excludeContentSnippets": {
      "description": "If `true`, the content snippet will be excluded from the response. Must not be set to `true` if `snippetVerbosity` is specified.",
      "type": "boolean"
    },
    "includeExternalityState": {
      "description": "Optional. When true, also returns `externality_state` for each file. Defaults to `false`.",
      "type": "boolean"
    },
    "includeRichMetadata": {
      "description": "Optional. When true, also returns `owner_name`, `last_modifying_user_name`, `last_modifying_user_email`, `visibility`, and `last_commented_time`. Defaults to `false`.",
      "type": "boolean"
    },
    "orderBy": {
      "description": "Optional. The sort order for the search results. Specifies a single sort clause with syntax `<field> [asc|desc]`. Supported fields: - `modifiedTime` (defaults to `desc`) - `viewedByMeTime` (defaults to `desc`) Examples: `modifiedTime desc`, `viewedByMeTime`. If omitted or empty, results are ordered by relevance descending. Unsupported fields or invalid directions return an error.",
      "type": "string"
    },
    "pageSize": {
      "description": "The maximum number of files to return in each page.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "query": {
      "description": "The search query.",
      "type": "string"
    },
    "snippetVerbosity": {
      "description": "Optional. Set to specify how verbose the snippets should be. Defaults to `DETAILED` if not set. Must not be set if `excludeContentSnippets` is `true`.",
      "enum": [
        "UNSPECIFIED",
        "BRIEF",
        "MEDIUM",
        "DETAILED",
        "MAX_ALLOWED"
      ],
      "type": "string",
      "x-google-enum-descriptions": [
        "",
        "Limits the returned snippet to about 1000 characters.",
        "Limits the returned snippet to about 2500 characters.",
        "Limits the returned snippet to about 5000 characters.",
        "The verbosity is greatly increased, limited by the overall response size."
      ]
    }
  }
}
```

#### `mcp__claude_ai_Google_Drive__share_file`

Call this tool to share a Google Drive file with a user, group, Google Chat space, target audience, or anyone with the link.

Specify the recipient using `emailAddress` (for a user or group), `chatSpaceId` (for a Google Chat space), or `permissionId` (for an organizational target audience or `"anyoneWithLink"`, which can be discovered using `get_audience_recommendations`). When shared via `permissionId`, the response includes `shareableLink` to open the file.

If the recipient already has permission to the file, this tool will update their permission level to match the role in this request only if the new role is higher than their current role, or update the expiration time if `expirationTime` is provided.


```yaml
{
  "type": "object",
  "description": "Request to share a file.",
  "properties": {
    "chatSpaceId": {
      "description": "Optional. The ID of the Chat space to share with, in the format `spaces/{space}`. Exactly one of `emailAddress`, `chatSpaceId`, or `permissionId` must be provided.",
      "type": "string"
    },
    "emailAddress": {
      "description": "Optional. The email address of the user or group to share with. Exactly one of `emailAddress`, `chatSpaceId`, or `permissionId` must be provided.",
      "type": "string"
    },
    "expirationTime": {
      "description": "Optional. The time at which this permission will expire. If not set, the permission does not expire. Expiration times have the following restrictions: * They can only be set on `user` and `group` permissions (including Chat spaces). * The time must be in the future. * The time cannot be more than a year in the future. * For folders, expiration time can only be set when `role` is `reader`. * Expiration time cannot be set on Shared Drive root folders.",
      "format": "date-time",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to share.",
      "type": "string"
    },
    "permissionId": {
      "description": "Optional. The permission ID of a target audience (or `"anyoneWithLink"` for public link sharing) to share with. Exactly one of `emailAddress`, `chatSpaceId`, or `permissionId` must be provided.",
      "type": "string"
    },
    "role": {
      "description": "Required. The role to grant. Supported roles (in descending order of access level): * `writer` * `commenter` * `reader`",
      "type": "string"
    }
  },
  "required": [
    "fileId",
    "role"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__trash_file`

Moves a Google Drive file to the user's trash.  
It does not permanently delete the file.Returns an empty response upon successful completion.


```yaml
{
  "type": "object",
  "description": "Request to trash a file.",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to trash.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__update_file`

Call this tool to update the metadata of, or lock/unlock, a Google Drive file.

If the file is not found, try using other tools like `search_files` to find the file the user is attempting to update.  
For moving files, use `search_files` to identify the destination parent id.  
For folders, `folderColorRgb` changes the folder color. It must be an RGB hex string in the format `#RRGGBB` and is snapped to the nearest color in Drive's folder color palette.


```yaml
{
  "type": "object",
  "$defs": {
    "DownloadRestriction": {
      "description": "Restrictions applied to downloading, printing, and copying a file.",
      "properties": {
        "restrictedReader": {
          "description": "Optional. Whether download, print, and copy are restricted for readers (viewers) and commenters.",
          "type": "boolean"
        },
        "restrictedWriter": {
          "description": "Optional. Whether download, print, and copy are restricted for writers (editors). If true, download, print, and copy are also restricted for readers and commenters.",
          "type": "boolean"
        }
      },
      "type": "object"
    }
  },
  "description": "Request to update a file.",
  "properties": {
    "description": {
      "description": "Optional. The updated description of the file. If provided as an empty string, clears the existing description.",
      "type": "string"
    },
    "downloadRestriction": {
      "$ref": "#/$defs/DownloadRestriction",
      "description": "Optional. Restrictions applied to downloading, printing, and copying the file. Only the file's owner (or an organizer in a shared drive) can modify download restrictions. Cannot be set on folders, Google Sites, or Google Forms."
    },
    "etag": {
      "description": "Optional. Opaque version token used for optimistic concurrency control (preventing concurrent edit conflicts). If set, the update fails with FAILED_PRECONDITION if the file has been modified since the etag was returned. OMIT this field if you have not previously retrieved the file. Never fabricate or manually format an etag value. ONLY pass the exact, unaltered string previously received in `File.etag` or `Revision.file_etag` from a prior read or write operation.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to update.",
      "type": "string"
    },
    "folderColorRgb": {
      "description": "The updated color of the folder, as an RGB hex string in the format `#RRGGBB` (e.g. `#4986e7`). Only applies to folders. The color is snapped to the nearest color in Drive's folder color palette.",
      "type": "string"
    },
    "inheritedPermissionsDisabled": {
      "description": "Optional. Whether inherited permissions are disabled on the folder. Set to true to disable inherited permissions (restricting access to only users with direct permissions on the folder), or false to re-enable inherited permissions. Only supported for folders.",
      "type": "boolean"
    },
    "parentId": {
      "description": "The updated parent id of the file. If the file has an existing parent, it will be replaced, resulting in a folder move. If provided, must not be empty.",
      "type": "string"
    },
    "readOnly": {
      "description": "Optional. Whether the content of the file is read-only. Setting this to true locks the file to prevent edits, comments, suggestions, and title changes. Setting this to false unlocks a previously locked file.",
      "type": "boolean"
    },
    "readOnlyReason": {
      "description": "Optional. Optional reason for why the file was put into a read-only (locked) state. Can only be set when `readOnly` is set to true.",
      "type": "string"
    },
    "starred": {
      "description": "Updates the starred state of the file.",
      "type": "boolean"
    },
    "title": {
      "description": "The updated title of the file. If provided, must not be empty.",
      "type": "string"
    },
    "writersCanShare": {
      "description": "Optional. Whether users with only writer permission can modify the file's permissions and share the file.",
      "type": "boolean"
    }
  },
  "required": [
    "fileId"
  ]
}
```

#### `mcp__claude_ai_Google_Drive__copy_file`

Call this tool to copy an existing File in Google Drive.  
The tool allows specifying a new title and a parent folder for the copy.  
If the title is not specified, the copy title will be 'Copy of {original title}'.  
If the parent folder is not specified, the copy will be created in the same folder as the original file, unless the requesting user does not have write access to that folder, in which case the copy will be created in the user's root folder.  
Pregenerated file IDs (`pregeneratedId`, obtained from `generate_ids`) are supported when copying non-Google Workspace files.  
Returns the newly created File object upon successful copying.


```yaml
{
  "type": "object",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to copy.",
      "type": "string"
    },
    "parentId": {
      "description": "The parent id of the newly created file. If empty, the file will be created with the same parent as the original file.",
      "type": "string"
    },
    "pregeneratedId": {
      "description": "Optional. The pregenerated id of the newly created file, obtained from the `generate_ids` tool. Supported for binary/blob files; not supported for native Google Workspace document types.",
      "type": "string"
    },
    "title": {
      "description": "The title of the newly created file. If empty, the title will be 'Copy of {original file title}'.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Request to copy a file."
}
```

#### `mcp__claude_ai_Google_Drive__create_file`

FILE REFERENCES: to upload a file you can read here, don't type its base64; set base64Content to a file reference, sha256:<64 lowercase hex>:`<its absolute path, with / between folders>`. The app fills in the file's content when the call runs. Call this tool to create or upload a File to Google Drive.

If uploading content, prefer `textContent` for text content. For non-UTF8 contents, use the `base64Content` field and base64 encode the data to set on that field.

Returns a single File object upon successful creation.

The following Google first-party mime types can be created without providing content:

 - `application/vnd.google-apps.document`
 - `application/vnd.google-apps.spreadsheet`
 - `application/vnd.google-apps.presentation`

Folders can be created by setting the mime type to `application/vnd.google-apps.folder`.

When uploading content, the `contentMimeType` field is required and should match the type of the content being uploaded.

By default, supported content will be converted to Google first-party mime types.

To disable conversions for first-party mime types, set `disableConversionToGoogleType` to true.

Pregenerated file IDs (`pregeneratedId`, obtained from `generate_ids`) are supported for non-Google Workspace files and folders (`application/vnd.google-apps.folder`). When uploading content with `pregeneratedId`, `disableConversionToGoogleType` must be set to true.


```yaml
{
  "type": "object",
  "properties": {
    "base64Content": {
      "description": "Optional. The base64 encoded content to upload. It's an error to set this and `textContent`.",
      "type": "string"
    },
    "content": {
      "deprecated": true,
      "description": "Deprecated: Use `base64Content` or `textContent` instead. The content of the file encoded as base64. The content field should always be base64 encoded regardless of the mime type of the file.",
      "type": "string"
    },
    "contentMimeType": {
      "description": "The mime type of the content being uploaded. Required when any type of content is provided.",
      "type": "string"
    },
    "disableConversionToGoogleType": {
      "description": "Set to true to retain the passed in content mime type and not convert to a Google type. For example, without this a `text/plain` content mime type will be converted to to `application/vnd.google-apps.document`. Has no effect for types that do not have a Google equivalent.",
      "type": "boolean"
    },
    "inheritedPermissionsDisabled": {
      "description": "Set to true to disable inherited permissions on the created folder, restricting access to only users with direct permissions on the folder.",
      "type": "boolean"
    },
    "mimeType": {
      "deprecated": true,
      "description": "Deprecated: DO NOT USE!! Set `contentMimeType` instead.",
      "type": "string"
    },
    "parentId": {
      "description": "The parent id of the file.",
      "type": "string"
    },
    "pregeneratedId": {
      "description": "Optional. The pregenerated id of the file to create, obtained from the `generate_ids` tool. Supported for binary/blob files and folders (`application/vnd.google-apps.folder`); not supported for native Google Workspace document types. When uploading content with a pregenerated id, `disableConversionToGoogleType` must be set to true.",
      "type": "string"
    },
    "textContent": {
      "description": "Optional. The (UTF-8) text content to upload. It's an error to set this and `base64Content`.",
      "type": "string"
    },
    "title": {
      "description": "Required. The title of the file.",
      "type": "string"
    }
  },
  "required": [
    "title"
  ],
  "description": "Request to upload a file."
}
```

#### `mcp__claude_ai_Google_Drive__download_file_content`

Call this tool to download the content of a Drive file as a base64 encoded string.

If the file is a Google Drive first-party mime type, the `exportMimeType` field specifies the desired export mime type. When the field is unset, defaults to plain text types (e.g. `text/plain`, `text/csv`).

If the file is not found, try using other tools like `search_files` to find the file the user is requesting.

If the user wants a natural language representation of their Drive content, use the `read_file_content` tool (`read_file_content` should be smaller and easier to parse).


```yaml
{
  "type": "object",
  "properties": {
    "exportMimeType": {
      "description": "Optional. For Google native files, the MIME type to export the file to, ignored otherwise. Defaults to text if not specified.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "revisionId": {
      "description": "Optional. The revision id for the version of the file to download. If not specified, the latest revision will be downloaded.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Defines a request to download a file's content."
}
```

#### `mcp__claude_ai_Google_Drive__get_file_metadata`

Call this tool to find general metadata about a user's Drive file.

Context window token management can be tuned via `snippetVerbosity` (default is `SnippetVerbosity.DETAILED`) or if only metadata is needed, use `excludeContentSnippets`.

If the file is not found, try using other tools like `search_files` to find the file the user is requesting.


```yaml
{
  "type": "object",
  "properties": {
    "excludeContentSnippets": {
      "description": "If `true`, the content snippet will be excluded from the response. Must not be set to `true` if `snippetVerbosity` is specified.",
      "type": "boolean"
    },
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "includeExternalityState": {
      "description": "Optional. When true, also returns `externality_state`. Defaults to `false`.",
      "type": "boolean"
    },
    "includeRichMetadata": {
      "description": "Optional. When true, also returns `owner_name`, `last_modifying_user_name`, `last_modifying_user_email`, `visibility`, and `last_commented_time`. Defaults to `false`.",
      "type": "boolean"
    },
    "snippetVerbosity": {
      "description": "Optional. Set to specify how verbose the snippets should be. Defaults to `DETAILED` if not set. Must not be set if `excludeContentSnippets` is `true`.",
      "enum": [
        "UNSPECIFIED",
        "BRIEF",
        "MEDIUM",
        "DETAILED",
        "MAX_ALLOWED"
      ],
      "type": "string",
      "x-google-enum-descriptions": [
        "",
        "Limits the returned snippet to about 1000 characters.",
        "Limits the returned snippet to about 2500 characters.",
        "Limits the returned snippet to about 5000 characters.",
        "The verbosity is greatly increased, limited by the overall response size."
      ]
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Request to get the file."
}
```

#### `mcp__claude_ai_Google_Drive__get_file_permissions`

Call this tool to list the permissions of a Drive File.


```yaml
{
  "type": "object",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to get permissions for.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Request to get file permissions."
}
```

#### `mcp__claude_ai_Google_Drive__get_shared_drive_metadata`

Call this tool to find general metadata about a user's shared drive.

If the shared drive is not found, try using other tools like `list_shared_drives` to find the shared drive the user is requesting.


```yaml
{
  "type": "object",
  "properties": {
    "sharedDriveId": {
      "description": "Required. The ID of the shared drive to get.",
      "type": "string"
    }
  },
  "required": [
    "sharedDriveId"
  ],
  "description": "Request to get a shared drive."
}
```

#### `mcp__claude_ai_Google_Drive__list_file_revisions`

Call this tool to list the revisions of a Google Drive file.

If the file is not found, try using other tools like `search_files` to find the file the user is requesting.


```yaml
{
  "type": "object",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to list revisions for.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Request to list file revisions."
}
```

#### `mcp__claude_ai_Google_Drive__list_recent_files`

Call this tool to find recent files for a user specified a sort order. Default sort order is `recency` if orderBy is not set or set to an unsupported value.

Context window token management can be tuned via `snippetVerbosity` (default is `SnippetVerbosity.DETAILED`) or if only metadata is needed, use `excludeContentSnippets`.

Supported sort orders are:

 - `recency`: The most recent timestamp from the file's date-time fields.
 - `lastModified`: The last time the file was modified by anyone.
 - `lastModifiedByMe`: The last time the file was modified by the user.

The default page size is 10. Utilize `nextPageToken` to paginate through the results.


```yaml
{
  "type": "object",
  "properties": {
    "excludeContentSnippets": {
      "description": "If `true`, the content snippet will be excluded from the response. Must not be set to `true` if `snippetVerbosity` is specified.",
      "type": "boolean"
    },
    "includeExternalityState": {
      "description": "Optional. When true, also returns `externality_state` for each file. Defaults to `false`.",
      "type": "boolean"
    },
    "orderBy": {
      "description": "The sort order for the files.",
      "type": "string"
    },
    "pageSize": {
      "description": "The maximum number of files to return.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "snippetVerbosity": {
      "description": "Optional. Set to specify how verbose the snippets should be. Defaults to `DETAILED` if not set. Must not be set if `excludeContentSnippets` is `true`.",
      "enum": [
        "UNSPECIFIED",
        "BRIEF",
        "MEDIUM",
        "DETAILED",
        "MAX_ALLOWED"
      ],
      "type": "string",
      "x-google-enum-descriptions": [
        "",
        "Limits the returned snippet to about 1000 characters.",
        "Limits the returned snippet to about 2500 characters.",
        "Limits the returned snippet to about 5000 characters.",
        "The verbosity is greatly increased, limited by the overall response size."
      ]
    }
  },
  "description": "Request to list files."
}
```

#### `mcp__claude_ai_Google_Drive__list_shared_drives`

Search for shared drives using a structured query (syntax: `query_term operator values`).

Query terms & operators:

 - `name` (ops: contains, =, !=) — shared drive name

Other operators: `and`, `or`, `not`.

Combine clauses with `and`, `or`, `not`, and parentheses. String values must be single-quoted; escape embedded quotes as `\'`.

Examples:

 - `name contains 'hello' and name contains 'goodbye'`

Use `nextPageToken` to paginate. An empty response means no more results.


```yaml
{
  "type": "object",
  "properties": {
    "pageSize": {
      "description": "The maximum number of shared drives to return in each page.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "query": {
      "description": "The query to search for shared drives.",
      "type": "string"
    }
  },
  "description": "Request to list shared drives."
}
```

#### `mcp__claude_ai_Google_Drive__read_file_content`

Call this tool to fetch a natural language representation of a known Drive file, and if specified, its comments.

REQUIREMENTS & WORKFLOW:
 - `fileId` is required. You MUST pass an exact Drive file ID returned by a previous discovery tool (`search_files` or `list_recent_files`) or provided explicitly in the user prompt.
 - If given a file title, name, or topic without an explicit `fileId`, you MUST FIRST call `search_files` to find the file and retrieve its `fileId` before invoking this tool.
 - Set `includeComments` to `true` when the user asks about comments, feedback, action items, open questions, or discussion threads on the file, or before replying to or resolving a comment.

The file content may be incomplete for very large files. The text representation will change over time, so don't make assumptions about the particular format of the text returned by this tool. If supported and specified, comment tags will be included in the content.

Supported Mime Types:

 - `application/vnd.google-apps.document` (supports comments)
 - `application/vnd.google-apps.presentation` (supports comments)
 - `application/vnd.google-apps.spreadsheet` (supports comments)
 - `application/pdf`
 - `application/msword`
 - `application/vnd.openxmlformats-officedocument.wordprocessingml.document`
 - `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
 - `application/vnd.openxmlformats-officedocument.presentationml.presentation`
 - `application/vnd.oasis.opendocument.spreadsheet`
 - `application/vnd.oasis.opendocument.presentation`
 - `application/x-vnd.oasis.opendocument.text`
 - `image/png`
 - `image/jpeg`
 - `image/jpg`
 - `text/*`
 - `video/*` (when a transcript is available)

If the file is not found, try using other tools like `search_files` to find the file the user is requesting using keywords.


```yaml
{
  "type": "object",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to retrieve.",
      "type": "string"
    },
    "includeComments": {
      "description": "Whether to include comments in the response. Set to true when the user asks about comments, feedback, action items, open questions, or discussion threads on the file, or before replying to or resolving a comment. Comments will be inlined in the text content of the file with a mapping to the comment threads. Note: Comments are only supported for Google Docs, Slides, and Sheets.",
      "type": "boolean"
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Request to read file content with support for fetching comments."
}
```

#### `mcp__claude_ai_Google_Drive__request_access`

Call this tool to request access to a Google Drive file.

```yaml
{
  "type": "object",
  "properties": {
    "emailMessage": {
      "description": "Optional. Optional message embedded in the request. This will appear in the email sent to the owner of the file.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to request access to.",
      "type": "string"
    },
    "role": {
      "description": "Required. The role to request. Supported roles (in descending order of access level): * `writer` * `commenter` * `reader`",
      "type": "string"
    }
  },
  "required": [
    "fileId",
    "role"
  ],
  "description": "Request to request access to a file."
}
```

#### `mcp__claude_ai_Google_Drive__search_files`

Search for Drive files using a structured query (syntax: `query_term operator values`). Only terms in this list are supported.  
Combine clauses with `and`, `or`, `not`, and parentheses. String values must be single-quoted; escape embedded quotes as `\'`.  
Context window token management can be tuned via `snippetVerbosity` (default is `SnippetVerbosity.DETAILED`) or if only metadata is needed, use `excludeContentSnippets`.  
To display a folder hierarchy, directory tree structure, or recursive directory and file counts, prefer `get_folder_tree` (when available) over emulating tree traversal with `search_files`; use `search_files` first only if you need to look up a named folder's ID.

Use `title contains` instead of `title =` when searching by file or folder name, unless the user explicitly asks for an exact full-title match. Do NOT include document type terms (e.g., 'presentation', 'slides', 'deck', 'document', 'doc', 'spreadsheet', 'sheet', 'pdf', 'folder', 'project') inside `title` or `fullText` clauses. Separate title keywords from file type terms and map them to `mimeType` clauses in the query.

Where a folder ID is expected (`parentId`, `ancestors`), `'root'` means the user's "My Drive".

Query terms & operators:

 - `title` (ops: contains, =, !=) — file title
 - `fullText` (ops: contains) — title or body text
 - `mimeType` (ops: contains, =, !=) — MIME type
 - `modifiedTime`, `viewedByMeTime`, `createdTime` (ops: `<=`, `<`, `=`, `!=`, `>`, `>=`). Use RFC 3339 UTC, e.g., `2012-06-04T12:00:00-08:00`. Date types not comparable.
 - `parentId` (ops: `=`, `!=`). Direct children only.
 - `ancestors` (use `'<folderId>' in ancestors`). Files anywhere under the folder, including nested subfolders. Recently moved files may take a short time to appear.
 - `owner` (ops: `=`, `!=`). Use `'me'` for the requesting user.
 - `readers`, `writers` (use `'me' in readers` or `'user@example.com' in writers`).
 - `creator` (ops: `=`, `!=`). `'me'` or an email — who created the file.
 - `sharedFrom` (ops: `=`, `!=`). An email — who shared the file with the user.
 - `sharedTo` (ops: `=`, `!=`). An email — who the user shared the file with.
 - `visibility` (ops: `=`, `!=`): `'anyoneWithLink'`, `'anyoneCanFind'`, `'anyone'`, `'domainWithLink'`, `'domainCanFind'`, `'domain'`, `'limited'` (not shared via link, domain or publicly), `'external'` (shared with people outside the user's organization).
 - `sharedWithMe`, `starred` (ops: `=`, `!=`). `true` or `false`.
 - `folderProperties` (use `'value' in folderProperties`): `'syncedComputer'` (synced computer), `'syncFolder'` (synced folder).
 - `followUp` (ops: `=`, `!=`): `'assignedcomments'` (aliases `'todos'`, `'actionitems'`), `'suggestions'`, `'any'` — files with open follow-ups for the user.
 - `trashed` (ops: `=`, `!=`). `true` or `false` (default `false`).

Other operators: `and`, `or`, `not`, `in`.

Examples:

 - `title contains 'hello' and title contains 'goodbye'`
 - `modifiedTime > '2024-01-01T00:00:00Z' and (mimeType contains 'image/' or mimeType contains 'video/')`
 - `mimeType = 'application/vnd.google-apps.project'` (for Drive projects)
 - `parentId = '1234567'` (direct children of a folder)
 - `'1234567' in ancestors and mimeType = 'application/pdf'` (PDFs anywhere under a folder)
 - `fullText contains 'hello'`
 - `owner = 'test@example.org'`
 - `sharedWithMe = true`
 - `starred = true`
 - `owner = 'me'` (for files owned by the user)
 - `'colleague@example.org' in writers and sharedFrom = 'colleague@example.org'`
 - `owner = 'me' and visibility = 'anyone'` (user's files shared publicly or by link)
 - `'syncedComputer' in folderProperties`

Use `nextPageToken` to paginate. Duplicate results can occur across page boundaries. An empty response means no more results.


```yaml
{
  "type": "object",
  "properties": {
    "excludeContentSnippets": {
      "description": "If `true`, the content snippet will be excluded from the response. Must not be set to `true` if `snippetVerbosity` is specified.",
      "type": "boolean"
    },
    "includeExternalityState": {
      "description": "Optional. When true, also returns `externality_state` for each file. Defaults to `false`.",
      "type": "boolean"
    },
    "includeRichMetadata": {
      "description": "Optional. When true, also returns `owner_name`, `last_modifying_user_name`, `last_modifying_user_email`, `visibility`, and `last_commented_time`. Defaults to `false`.",
      "type": "boolean"
    },
    "orderBy": {
      "description": "Optional. The sort order for the search results. Specifies a single sort clause with syntax `<field> [asc|desc]`. Supported fields: - `modifiedTime` (defaults to `desc`) - `viewedByMeTime` (defaults to `desc`) Examples: `modifiedTime desc`, `viewedByMeTime`. If omitted or empty, results are ordered by relevance descending. Unsupported fields or invalid directions return an error.",
      "type": "string"
    },
    "pageSize": {
      "description": "The maximum number of files to return in each page.",
      "format": "int32",
      "type": "integer"
    },
    "pageToken": {
      "description": "The page token to use for pagination.",
      "type": "string"
    },
    "query": {
      "description": "The search query.",
      "type": "string"
    },
    "snippetVerbosity": {
      "description": "Optional. Set to specify how verbose the snippets should be. Defaults to `DETAILED` if not set. Must not be set if `excludeContentSnippets` is `true`.",
      "enum": [
        "UNSPECIFIED",
        "BRIEF",
        "MEDIUM",
        "DETAILED",
        "MAX_ALLOWED"
      ],
      "type": "string",
      "x-google-enum-descriptions": [
        "",
        "Limits the returned snippet to about 1000 characters.",
        "Limits the returned snippet to about 2500 characters.",
        "Limits the returned snippet to about 5000 characters.",
        "The verbosity is greatly increased, limited by the overall response size."
      ]
    }
  },
  "description": "Request to search files."
}
```

#### `mcp__claude_ai_Google_Drive__share_file`

Call this tool to share a Google Drive file with a user, group, Google Chat space, target audience, or anyone with the link.

Specify the recipient using `emailAddress` (for a user or group), `chatSpaceId` (for a Google Chat space), or `permissionId` (for an organizational target audience or `"anyoneWithLink"`, which can be discovered using `get_audience_recommendations`). When shared via `permissionId`, the response includes `shareableLink` to open the file.

If the recipient already has permission to the file, this tool will update their permission level to match the role in this request only if the new role is higher than their current role, or update the expiration time if `expirationTime` is provided.


```yaml
{
  "type": "object",
  "properties": {
    "chatSpaceId": {
      "description": "Optional. The ID of the Chat space to share with, in the format `spaces/{space}`. Exactly one of `emailAddress`, `chatSpaceId`, or `permissionId` must be provided.",
      "type": "string"
    },
    "emailAddress": {
      "description": "Optional. The email address of the user or group to share with. Exactly one of `emailAddress`, `chatSpaceId`, or `permissionId` must be provided.",
      "type": "string"
    },
    "expirationTime": {
      "description": "Optional. The time at which this permission will expire. If not set, the permission does not expire. Expiration times have the following restrictions: * They can only be set on `user` and `group` permissions (including Chat spaces). * The time must be in the future. * The time cannot be more than a year in the future. * For folders, expiration time can only be set when `role` is `reader`. * Expiration time cannot be set on Shared Drive root folders.",
      "format": "date-time",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to share.",
      "type": "string"
    },
    "permissionId": {
      "description": "Optional. The permission ID of a target audience (or `"anyoneWithLink"` for public link sharing) to share with. Exactly one of `emailAddress`, `chatSpaceId`, or `permissionId` must be provided.",
      "type": "string"
    },
    "role": {
      "description": "Required. The role to grant. Supported roles (in descending order of access level): * `writer` * `commenter` * `reader`",
      "type": "string"
    }
  },
  "required": [
    "fileId",
    "role"
  ],
  "description": "Request to share a file."
}
```

#### `mcp__claude_ai_Google_Drive__trash_file`

Moves a Google Drive file to the user's trash.  
It does not permanently delete the file.Returns an empty response upon successful completion.


```yaml
{
  "type": "object",
  "properties": {
    "fileId": {
      "description": "Required. The ID of the file to trash.",
      "type": "string"
    }
  },
  "required": [
    "fileId"
  ],
  "description": "Request to trash a file."
}
```

#### `mcp__claude_ai_Google_Drive__update_file`

Call this tool to update the metadata of, or lock/unlock, a Google Drive file.

If the file is not found, try using other tools like `search_files` to find the file the user is attempting to update.  
For moving files, use `search_files` to identify the destination parent id.  
For folders, `folderColorRgb` changes the folder color. It must be an RGB hex string in the format `#RRGGBB` and is snapped to the nearest color in Drive's folder color palette.


```yaml
{
  "type": "object",
  "properties": {
    "description": {
      "description": "Optional. The updated description of the file. If provided as an empty string, clears the existing description.",
      "type": "string"
    },
    "downloadRestriction": {
      "$ref": "#/$defs/DownloadRestriction",
      "description": "Optional. Restrictions applied to downloading, printing, and copying the file. Only the file's owner (or an organizer in a shared drive) can modify download restrictions. Cannot be set on folders, Google Sites, or Google Forms."
    },
    "etag": {
      "description": "Optional. Opaque version token used for optimistic concurrency control (preventing concurrent edit conflicts). If set, the update fails with FAILED_PRECONDITION if the file has been modified since the etag was returned. OMIT this field if you have not previously retrieved the file. Never fabricate or manually format an etag value. ONLY pass the exact, unaltered string previously received in `File.etag` or `Revision.file_etag` from a prior read or write operation.",
      "type": "string"
    },
    "fileId": {
      "description": "Required. The ID of the file to update.",
      "type": "string"
    },
    "folderColorRgb": {
      "description": "The updated color of the folder, as an RGB hex string in the format `#RRGGBB` (e.g. `#4986e7`). Only applies to folders. The color is snapped to the nearest color in Drive's folder color palette.",
      "type": "string"
    },
    "inheritedPermissionsDisabled": {
      "description": "Optional. Whether inherited permissions are disabled on the folder. Set to true to disable inherited permissions (restricting access to only users with direct permissions on the folder), or false to re-enable inherited permissions. Only supported for folders.",
      "type": "boolean"
    },
    "parentId": {
      "description": "The updated parent id of the file. If the file has an existing parent, it will be replaced, resulting in a folder move. If provided, must not be empty.",
      "type": "string"
    },
    "readOnly": {
      "description": "Optional. Whether the content of the file is read-only. Setting this to true locks the file to prevent edits, comments, suggestions, and title changes. Setting this to false unlocks a previously locked file.",
      "type": "boolean"
    },
    "readOnlyReason": {
      "description": "Optional. Optional reason for why the file was put into a read-only (locked) state. Can only be set when `readOnly` is set to true.",
      "type": "string"
    },
    "starred": {
      "description": "Updates the starred state of the file.",
      "type": "boolean"
    },
    "title": {
      "description": "The updated title of the file. If provided, must not be empty.",
      "type": "string"
    },
    "writersCanShare": {
      "description": "Optional. Whether users with only writer permission can modify the file's permissions and share the file.",
      "type": "boolean"
    }
  },
  "required": [
    "fileId"
  ],
  "$defs": {
    "DownloadRestriction": {
      "description": "Restrictions applied to downloading, printing, and copying a file.",
      "properties": {
        "restrictedReader": {
          "description": "Optional. Whether download, print, and copy are restricted for readers (viewers) and commenters.",
          "type": "boolean"
        },
        "restrictedWriter": {
          "description": "Optional. Whether download, print, and copy are restricted for writers (editors). If true, download, print, and copy are also restricted for readers and commenters.",
          "type": "boolean"
        }
      },
      "type": "object"
    }
  },
  "description": "Request to update a file."
}
```
