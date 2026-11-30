---
agent: awaiter
name: awaiter
harness: codex
source_path: codex-rs/core/src/agent/role.rs
evidence_paths:
  - codex-rs/core/src/agent/role.rs
  - codex-rs/core/assets/agent/builtins/awaiter.toml
config_file: awaiter.toml
status: commented-out in role.rs; builtin TOML asset retained
model_reasoning_effort: low
background_terminal_max_timeout: 3600000
---

# `awaiter` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `awaiter` |
| Model Routing | `inherit / runtime default` |
| Read Only | `unspecified` |
| Allowed Tools | *(inherits parent session tools)* |
| config_file | `awaiter.toml` |
| status | `commented-out in role.rs; builtin TOML asset retained` |
| model_reasoning_effort | `low` |
| background_terminal_max_timeout | `3600000` |
