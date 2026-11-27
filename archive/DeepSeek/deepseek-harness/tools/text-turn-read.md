Read a UTF-8 text file and return line-numbered content.

## Parameters

- `file_path` — Path to read, resolved by the filesystem backend.
- `offset` — 1-based first line to return. Defaults to 1.
- `limit` — Maximum number of lines to return. Defaults to 2000.