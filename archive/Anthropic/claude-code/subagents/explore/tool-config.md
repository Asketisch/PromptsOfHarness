---
agent: explore
name: Explore
harness: claude-code
source_path: package/claude
model: inherit
read_only: true
disallowed_tools:
  - _t
  - ...I$
  - Ck
  - nt
  - Mt
  - Xs
source_module: /$bunfs/root/chunk-e7v5b1rc.js
---

# `Explore` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `Explore` |
| Model Routing | `inherit` |
| Read Only | `True` |
| Allowed Tools | *(inherits parent session tools)* |
| Disallowed Tools | `_t`, `...I$`, `Ck`, `nt`, `Mt`, `Xs` |
| source_module | `/$bunfs/root/chunk-e7v5b1rc.js` |
