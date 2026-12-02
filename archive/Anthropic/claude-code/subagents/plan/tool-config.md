---
agent: plan
name: Plan
harness: claude-code
source_path: package/claude
model: inherit
read_only: true
disallowed_tools:
  - wt
  - ...VK
  - nw
  - st
  - Bt
  - si
source_module: /$bunfs/root/chunk-80fdvzwc.js
---

# `Plan` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Plan` |
| Model Routing | `inherit` |
| Read Only | `True` |
| Allowed Tools | *(inherits parent session tools)* |
| Disallowed Tools | `wt`, `...VK`, `nw`, `st`, `Bt`, `si` |
| source_module | `/$bunfs/root/chunk-80fdvzwc.js` |
