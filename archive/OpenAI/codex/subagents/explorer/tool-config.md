---
agent: explorer
name: explorer
harness: codex
source_path: codex-rs/core/src/agent/role.rs
evidence_paths:
  - codex-rs/core/src/agent/role.rs
  - codex-rs/core/assets/agent/builtins/explorer.toml
empty_builtin_toml: true
config_file: explorer.toml
---

# `explorer` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `explorer` |
| Model Routing | `inherit / runtime default` |
| Read Only | `unspecified` |
| Allowed Tools | *(inherits parent session tools)* |
| empty_builtin_toml | `True` |
| config_file | `explorer.toml` |
