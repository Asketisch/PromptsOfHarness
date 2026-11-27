Search file contents for a pattern. Returns matching lines with file paths and line numbers. Respects .gitignore when ripgrep or git grep is available. Output is truncated to ${DEFAULT_LIMIT} matches or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first). Long lines are truncated to ${GREP_MAX_LINE_LENGTH} chars.

---

## 描述 1

Search pattern (regex or literal string)

## 描述 2

Directory or file to search (default: current directory)

## 描述 3

Filter files by glob pattern, e.g. '*.ts' or '**/*.spec.ts'

## 描述 4

Case-insensitive search (default: false)

## 描述 5

Treat pattern as literal string instead of regex (default: false)

## 描述 6

Number of lines to show before and after each match (default: 0)

## 描述 7

Maximum number of matches to return (default: 100)
