Search file contents with a ripgrep regular expression. Returns matching lines with line numbers, grouped by file. Returns up to 250 matches; a larger result reports where the complete match list was saved.

## Parameters

- `pattern` — Regular expression to search for (ripgrep syntax).
- `path` — File or directory to search. Defaults to the session workspace; a relative path resolves against it.
- `include` — One glob filter for which files to search (e.g. "*.ts", "*.{js,jsx}"). Not a list; negation is not supported.