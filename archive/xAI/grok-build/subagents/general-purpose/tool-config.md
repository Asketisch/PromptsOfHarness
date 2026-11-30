---
agent: general-purpose
name: general-purpose
harness: grok-build
source_path: crates/common/xai-tool-types/src/task.rs
evidence_paths:
  - crates/common/xai-tool-types/src/task.rs
  - crates/codegen/xai-grok-agent/templates/subagent_prompt.md
  - crates/codegen/xai-grok-agent/src/prompt/subagent_prompts.rs
read_only: false
tools:
  - tools.by_kind.execute
  - tools.by_kind.read
  - tools.by_kind.edit
  - tools.by_kind.list
  - tools.by_kind.search
  - tools.by_kind.web_search
  - tools.by_kind.plan
tools_template: "Has access to:          ${{ tools.by_kind.execute }}, ${{ tools.by_kind.read }}, ${{ tools.by_kind.edit }},          ${{ tools.by_kind.list }}, ${{ tools.by_kind.search }}, ${{ tools.by_kind.web_search }},          and ${{ tools.by_kind.plan }}."
---

# `general-purpose` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `general-purpose` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | `tools.by_kind.execute`, `tools.by_kind.read`, `tools.by_kind.edit`, `tools.by_kind.list`, `tools.by_kind.search`, `tools.by_kind.web_search`, `tools.by_kind.plan` |
| tools_template | `Has access to:          ${{ tools.by_kind.execute }}, ${{ tools.by_kind.read }}, ${{ tools.by_kind.edit }},          ${{ tools.by_kind.list }}, ${{ tools.by_kind.search }}, ${{ tools.by_kind.web_search }},          and ${{ tools.by_kind.plan }}.` |
