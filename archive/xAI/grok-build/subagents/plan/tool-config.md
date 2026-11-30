---
agent: plan
name: plan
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
  - tools.by_kind.web_search
  - tools.by_kind.plan
tools_template: "Read-only — has access to:          ${{ tools.by_kind.read }}, ${{ tools.by_kind.list }}, ${{ tools.by_kind.search }},          ${{ tools.by_kind.web_search }}, and ${{ tools.by_kind.plan }}.          File editing and command execution are not available."
---

# `plan` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `plan` |
| Model Routing | `inherit / runtime default` |
| Read Only | `True` |
| Allowed Tools | `tools.by_kind.read`, `tools.by_kind.list`, `tools.by_kind.search`, `tools.by_kind.web_search`, `tools.by_kind.plan` |
| tools_template | `Read-only — has access to:          ${{ tools.by_kind.read }}, ${{ tools.by_kind.list }}, ${{ tools.by_kind.search }},          ${{ tools.by_kind.web_search }}, and ${{ tools.by_kind.plan }}.          File editing and command execution are not available.` |
