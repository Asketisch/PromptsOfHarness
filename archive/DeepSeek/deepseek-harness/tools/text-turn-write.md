Create or fully replace a UTF-8 text file.

## Parameters

- `file_path` — Path to write, resolved by the filesystem backend. Provide `file_path` before `content` in the arguments.
- `content` — Full UTF-8 text content to write.
- `sandbox_permissions` — The narrowest wider sandbox mode for a one-shot retry of the exact operation the sandbox just denied; the retry asks the user for approval.
- `justification` — Required with sandbox_permissions: one sentence for the user explaining why this exact file operation needs the wider access. Use the language of the user’s current request.