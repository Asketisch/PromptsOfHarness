---
tool: easel
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-easel-chart.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `easel`

## 1. Description（模型可见描述）

<!--
name: "Tool Description: Easel chart"
description: "Describes the Easel chart tool, which draws one chart from a small table or metrics result already in context, refuses ambiguous column choices instead of guessing, and has Claude relay the headline number and notes"
ccVersion: "2.1.302"
variables:
  - "CHART_TIME_FORMATS_NOTE"
-->
Draws one chart from data you already have, and answers with what was read, drawn and left out. The person sees the chart, not this answer: tell them the headline number and pass on the "note:" lines.
The data is a table under 64 KiB: JSON records, CSV, TSV, a markdown or SQL table, aligned shell output. Name x and y. You may leave them out where there is one way to read it: metric results from Prometheus, Grafana and Datadog (these may be charted unasked), one column of times beside nothing but numbers, or beside one column of names too where the times repeat, or one column of names beside one of numbers (bars). Nothing is guessed: a call that leaves a choice open is refused with the columns that were found, so call again. Rows are not counted or put in buckets of time: pass counts. ${CHART_TIME_FORMATS_NOTE}.
It reads no file, and no result that the host cut or saved to a file: query less. A file that a tool read comes with a number before each line: pass its rows as data, without the numbers.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.
