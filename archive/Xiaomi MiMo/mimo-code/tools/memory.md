---
tool: memory
harness: mimo-code
source_path: packages/cli/src/tool/memory.ts
evidence_paths:
  - packages/cli/src/tool/memory.ts
  - packages/cli/src/tool/memory.txt
  - packages/cli/src/tool/memory.checkpoint.txt
schema_origin: zod-contract
output_contract: tool-result-with-metadata
---

# `memory`

## 1. Description（模型可见描述）

### memory.txt

Search session/project/global memory using BM25 over markdown
bodies. Use this to recall content persisted previously: project
memory, task narratives (under sessions/<sid>/tasks/), project
notes, global preferences.

Memory layout: <data>/memory/<scope>/<scope_id>/<key>.md
Scopes: global | projects | sessions | cc (opt-in, see below)

QUERY GUIDELINES:
- Queries are OR'd and BM25-ranked: a document matches if it contains
  ANY query word, ordered by relevance (how many / how rare the matched
  words are). Low-relevance common-word-only matches are dropped by a
  score floor.
- Prefer 1–3 distinctive terms (function name, task ID, exact phrase
  from a directive, a rare word from the snippet you want). Long lists
  of generic words ("config params database connection") just add noise
  and bury the real hit — pick the rarest, most specific word.
- "T5.3 closure" works. So does "permission deadlock". Avoid padding
  with generic descriptors.
- Punctuation (`.`, `-`, `/`, `:`) is stripped during tokenization.
  Both query and indexed body see only alphanumeric runs, so `T5.3`
  matches `T5.3`, `T5_3`, or `T5 3`. A literal like `postgres://host:5433`
  is indexed as tokens `postgres`, `host`, `5433` — search one of those,
  not the full URL.

A HIT IS AUTHORITATIVE. If search returns a result, trust it — even
when a different/sibling query you ran returned nothing. Do not conclude
"I never recorded this" because one phrasing missed.

PARTIAL HIT, EXACT LITERAL NEEDED. A hit may give the gist but have
dropped the precise form of a connection string, port, token, full
command line, or path (curation paraphrases). If you need the literal
byte-for-byte and the result only approximates it, query the history
tool — search/around give summaries, then get(part_id) reads the
original text. Don't reconstruct or guess the exact value from a
paraphrase.

WHEN SEARCH RETURNS 0 (escalate, do not give up):
1. Retry with fewer / rarer terms (see guidelines above).
2. For a literal string the tokenizer splits (URL, port, path) — use the Grep tool
   on the memory dir directly; FTS can't match the punctuation form.
3. For verbatim recall a summary may have glossed over — use the
   History tool: search/around give summaries, then get(part_id)
   reads the original text.
Widen scope progressively: session → project → global → history.

Actions:
- search: OR-joined BM25 query, optional scope/scope_id/type filters

After search returns paths, use the Read tool on the most relevant ones to
load full content (snippets are truncated). Use the Glob tool on
`<data>/memory/**/*.md` to inspect the tree if you need to find files
by name pattern instead of body.

CC SCOPE:
When memory.cc_index is enabled in config, Claude Code memory at
~/.claude/projects/<slug>/memory/*.md is also indexed under
scope="cc". scope_id is the CC project slug (a path-derived identifier
like "-home-user-projects-app"). Frontmatter metadata.type
(feedback / project / reference / user) populates the type column,
so e.g. type="feedback" filters CC feedback memories. CC memory is
read-only from this tool.

Privacy note: CC's `type: user` and `type: feedback` categories may
hold personal context (the user's role, preferences, prior guidance)
that CC originally wrote for its own future sessions. With cc_index on,
they become recallable from any mimocode agent — including subagents
that may be exposed to prompt-injected content. If that's not desired,
keep cc_index disabled or filter `type` at search time to exclude
the more sensitive categories.

### memory.checkpoint.txt

Session checkpoints (`sessions/<sid>/checkpoint.md`) written by the
checkpoint-writer subagent are also indexed.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `operation` | `enum (search)` | No | `"search"` | Memory operation to perform |
| `query` | `string` | Yes | `-` | Search query (BM25 over markdown bodies) |
| `scope` | `enum (global, projects, sessions, cc)` | No | `-` | Filter by memory scope |
| `scope_id` | `string` | No | `-` | Filter by scope id (e.g., session id, task id, project id hash) |
| `type` | `string` | No | `-` | Filter by memory type (pinned, snapshot, learning, progress, free, ...) |
| `limit` | `number` | No | `-` | Max results (default 10) |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
  operation: z.enum(["search"]).default("search").describe("Memory operation to perform"),
  query: z.string().describe("Search query (BM25 over markdown bodies)"),
  scope: z.enum(["global", "projects", "sessions", "cc"]).optional().describe("Filter by memory scope"),
  scope_id: z.string().optional().describe("Filter by scope id (e.g., session id, task id, project id hash)"),
  type: z.string().optional().describe("Filter by memory type (pinned, snapshot, learning, progress, free, ...)"),
  limit: z.number().optional().describe("Max results (default 10)"),
})
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Returns MiMo `Tool.Result` `{ title, metadata, output }` where `output` goes to the model and `metadata` to session/UI state.
