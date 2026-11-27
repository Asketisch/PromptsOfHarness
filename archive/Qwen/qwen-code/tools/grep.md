A powerful search tool for finding patterns in files

  Usage:
  - ALWAYS use Grep for search tasks. NEVER invoke `grep` or `rg` as a Bash command. The Grep tool has been optimized for correct permissions and access.
  - Supports full regex syntax (e.g., "log.*Error", "function\s+\w+")
  - Filter files with glob parameter (e.g., "*.js", "**/*.tsx")
  - Case-insensitive by default

---

## 描述 1

The regular expression pattern to search for in file contents

## 描述 2

Glob pattern to filter files (e.g. "*.js", "*.{ts,tsx}")

## 描述 3

File or directory to search in. Defaults to current working directory.

## 描述 4

Limit output to first N matching lines. Must be a positive integer. Optional - shows all matches if not specified.
