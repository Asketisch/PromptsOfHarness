Glob pattern to match files, e.g. '*.ts', '**/*.json', or 'src/**/*.spec.ts'

---

Search for files by glob pattern. Returns matching file paths relative to the search directory. Respects .gitignore when fd or git ls-files is available. Output is truncated to ${DEFAULT_LIMIT} results or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first).

---

## 描述 1

Glob pattern to match files, e.g. '*.ts', '**/*.json', or 'src/**/*.spec.ts'

## 描述 2

Directory to search in (default: current directory)

## 描述 3

Maximum number of results (default: 1000)
