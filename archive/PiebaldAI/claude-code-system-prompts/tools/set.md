---
tool: set
harness: claude-code-system-prompts
source_path: system-prompts/tool-parameter-set-cwd-needs-trust-directory.md
evidence_paths:
  - system-prompts/tool-parameter-set-cwd-needs-trust-directory.md
  - system-prompts/tool-parameter-set-cwd-needs-trust-trust-root.md
  - system-prompts/tool-parameter-set-cwd-rejection-reasons-unsafe-path-and-remote-origin.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `set`

## 1. Description（模型可见描述）

*(No static literal description extracted; see upstream source.)*

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

### Parameter Fragment `tool-parameter-set-cwd-needs-trust-directory`

<!--
name: "Tool Parameter: set_cwd needs_trust directory"
description: "Describes the canonical target directory returned by a set_cwd needs_trust response, which the SDK host must show in a trust dialog and echo back verbatim on accept"
ccVersion: "2.1.323"
-->
Canonical target directory. Nothing changed; show a trust dialog for exactly this string and, on accept, re-send with trust_accepted: true and trusted_directory echoing it verbatim. Safe to render verbatim in the dialog, by construction: every character is a visible, space-distinguishable glyph. Targets whose canonical path, or the canonical root of the repository they belong to, contains control (Cc), format (Cf), default-ignorable, line/paragraph-separator (Zl/Zp), non-ASCII-space Zs, braille-blank or lone-surrogate code points are rejected (reason: unsafe_path) before this arm can carry them.

### Parameter Fragment `tool-parameter-set-cwd-needs-trust-trust-root`

<!--
name: "Tool Parameter: set_cwd needs_trust trust root"
description: "Describes the set_cwd needs_trust field naming the resolved git repository root when it differs from the directory, since accepting trust grants the whole repository, and that a root with unsafe characters rejects the request"
ccVersion: "2.1.323"
-->
Present when `directory` sits inside a git repository whose canonical root differs from it (a subdirectory or a linked worktree). Accepting trust grants that whole repository — every subdirectory and linked worktree of the root — so the trust dialog should name this root alongside `directory`. Informational only: the attestation echo still pins `trusted_directory` to `directory`. Vetted by the same visible-glyph rule as `directory`: a canonical root that fails it rejects the request (reason: unsafe_path), since accepting would record trust under that root.

### Parameter Fragment `tool-parameter-set-cwd-rejection-reasons-unsafe-path-and-remote-origin`

<!--
name: "Tool Parameter: set_cwd rejection reasons unsafe_path and remote_origin"
description: "Explains two set_cwd rejection reasons: unsafe_path for a target or repository root whose path contains characters that do not render as visible glyphs, and remote_origin for a request that reached a Remote Control session from a remote client"
ccVersion: "2.1.323"
-->
unsafe_path: the target's canonical path, or the canonical root of the repository it belongs to (the key a trust grant would be written under), contains characters that do not render as visible, space-distinguishable glyphs — control (Cc), format (Cf), default-ignorable, line/paragraph-separator (Zl/Zp), non-ASCII-space Zs, braille-blank or lone-surrogate code points; rejected fail-closed before the trust round-trip, and the offending path is never echoed back. A root already trusted from a terminal session is not re-judged. remote_origin: the request reached a Remote Control session (claude remote-control) from a remote client rather than from the process that owns the CLI's stdin; such a session keeps the working directory it was started in, and nothing was resolved or recorded.
