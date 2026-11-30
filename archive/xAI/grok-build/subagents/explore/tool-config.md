---
agent: explore
name: explore
harness: grok-build
source_path: crates/common/xai-tool-types/src/task.rs
evidence_paths:
  - crates/common/xai-tool-types/src/task.rs
  - crates/codegen/xai-grok-agent/templates/subagent_prompt.md
  - crates/codegen/xai-grok-agent/src/prompt/subagent_prompts.rs
read_only: true
tools:
  - tools.by_kind.read
  - tools.by_kind.list
  - tools.by_kind.search
tools_template: "Read-only — has access to:          ${{ tools.by_kind.read }}, ${{ tools.by_kind.list }},          ${{ tools.by_kind.search }}."
---

# `explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `explore` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `tools.by_kind.read`, `tools.by_kind.list`, `tools.by_kind.search` |
| tools_template | `Read-only — has access to:          ${{ tools.by_kind.read }}, ${{ tools.by_kind.list }},          ${{ tools.by_kind.search }}.` |
