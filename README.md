# Agent 提示词拆分组装与规范化归档

从 10 个官方产品仓库及 2 个第三方参考仓库，按统一规范拆分抽取**系统提示词、工具契约（含入参/出参模型）、内置 Subagent（提示词与工具配置）、MCP 协议与服务端指令、内置 Skill 及其配套 Python/Shell/JS 脚本**，并在每个 Harness 根目录生成可机读的组装协议 `assembly.md` 与 CLI 组装预览器。

上游核心实现源码仅作为静态解析依据，不复制到结果目录；除 `skills/` 作用域内白名单配套脚本与资源外，其余所有目录严格限制为 `.md` 文件。`archive/INDEX.md`（`format_version: 2`）保存全部来源、提交 SHA 与文件哈希元数据，`archive/README.md` 为总索引入口。

## 使用

需要 Git 和 Python 3.12.8；无需安装 Python 第三方依赖。

### 1. 抽取与构建归档

若已将上游仓库克隆到 `tmp/` 对应目录：

```sh
python3 -m prompt_archive --sources-dir tmp --output archive
python3 -m unittest discover -s tests -v
```

从 GitHub 默认分支全新浅克隆后抽取（`extract` 子命令与默认模式等价）：

```sh
python3 -m prompt_archive extract --clone --output archive
```

每次仅从各仓库固定 `HEAD` Git tree blob 静态读取并校验 `origin`，不读取本机未提交修改，不跟随越界/循环软链接，**从不执行上游代码或迁移的脚本**。所有来源均通过必选规则与扩展名/路径安全检查后，再原子替换旧归档。

### 2. CLI 动态组装预览 (`assemble`)

根据目标 Harness 的 `assembly.md` 消息角色、缓存边界与注入顺序，从拆分后的目录按需拼接完整上下文预览：

```sh
python3 -m prompt_archive assemble \
  --archive archive \
  --harness Anthropic/claude-code \
  --model opus-5.5 \
  --tools read,write,bash \
  --subagents explore,plan \
  --skills docx,skill-creator \
  --mcp claude-in-chrome
```

支持 `--json` 输出结构化消息数组与侧通道负载（`role: developer | system`、`tools`、`subagents`、`mcp_instructions`、`skills_catalog`）。

## 统一归档目录结构

每个官方厂商与 Harness 统一按 `archive/<Vendor>/<harness>/` 组织（未开源产品中，`Anthropic/claude-code` 以官方 `@anthropic-ai/claude-code` npm 包的 `sdk-tools.d.ts` + 二进制 `.bun` 段纯 Python 静态解包为主来源（`config/sources-*.json` 中 `primary: true`），`asgeirtj` 社区快照作为补充合并，其余未开源产品由 `asgeirtj` 归并入对应官方厂商目录，不单独保留 `Cursor/`、`PiebaldAI/`、`asgeirtj/` 目录，且严格保留来源 commit/version 溯源）：

```text
archive/<Vendor>/<harness>/
├── README.md               # 来源仓库、commit SHA、许可声明、目录计数与调用链证据
├── UNCLASSIFIED.md         # 启发式待核对候选清单（如有）
├── assembly.md             # 注入顺序 Mermaid 图、机制拆解与机读 YAML/JSON 元数据
├── system-prompts/         # 纯净系统提示词（已剥离内联 Tools/MCP/Skills/Agents），按模型或产品模式分文件
│   ├── <model-or-mode>.md
│   └── layers/             # （可选）模块化层级、reminder、output-style 等碎片
├── tools/                  # 每个工具独立 Markdown（描述、Input Schema 表格+原文、Output/Return 契约、运行变体）
│   └── <tool>.md
├── subagents/              # 每个内置子代理独立目录
│   └── <agent>/
│       ├── prompt.md       # whenToUse / description 触发条件与子代理系统提示词
│       └── tool-config.md  # 工具白/黑名单、模型路由、只读/权限策略与输入输出 Schema
├── mcp/                    # MCP 发现、延迟加载（ToolSearch/mcp_invoke）协议与每 Server 指令/工具文档
│   ├── protocol.md
│   └── servers/<server>.md
└── skills/                 # 保留上游原生目录结构与配套可执行脚本（*.py/*.sh/*.js/*.cjs/*.mjs）及 references/assets
    └── <skill>/
        ├── SKILL.md
        ├── references/
        └── scripts/
```

## 阅读指南与安全边界

- **工具入参/出参标准化**：[tool_schema.py](prompt_archive/tool_schema.py) 将 Rust `JsonSchema`、`Zod`、`TypeBox`、`DeepSeek DSL`、`@google/genai` `FunctionDeclaration` 以及 JSONSchema 快照统一渲染为 4 节模板（`1. Description`、`2. Input Schema` 规范表 + 原始契约折叠块、`3. Output / Return Contract` 区分 `output_schema` / `llmContent` / `returnDisplay` 等语义、`4. Runtime Guidance & Variants`）。
- **互斥模式不混拼**：ZCode、Grok、MiMo、MiniMax 的互斥场景均拆分为独立文件（不再拼接为单文件）；第三方参考库中不具备权威拼接顺序的切片以组件/片段形式分别保存，完整快照（如 Claude Code、Antigravity、Grok Bot）则剥离内联工具并留下 `<!-- slot: ... -->` 插槽标记。
- **Skill 脚本迁移边界**：[skills.py](prompt_archive/skills.py) 仅在受控的内置 Skill 根目录内迁移 `.py`、`.sh`、`.ps1`、`.js`/`.cjs`/`.mjs` 等伴随脚本及 `references/`、`assets/` 资源，同时过滤 `test/fixtures/`、`*.test.*`、`*.spec.*` 及 Harness 运行时核心业务代码；非 `skills/` 目录仍强制纯 `.md` 校验。
- **直接解包与第三方许可边界**：`Anthropic/claude-code` 已移除对 `Piebald-AI/claude-code-system-prompts` 仓库的依赖，改为由 [claude_code_npm.py](prompt_archive/claude_code_npm.py) 直接静态解析 `@anthropic-ai/claude-code` 的 `sdk-tools.d.ts` 及 `linux-x64` ELF `.bun` 段内嵌 JS（仅读取字节与 SHA 校验，从不执行二进制），并以 `primary: true` 作为该 Harness README 的主来源，社区快照降级为补充来源；其余来自 `asgeirtj` 并入各官方厂商目录的文本及脚本亦保留各自来源声明与固定提交溯源，使用前请核对对应上游许可条款。

## 上游变化和 CI

- `config/sources-*.json` 定义各上游来源、必选路径规则、空文件豁免（如 Codex 故意留空的 `explorer.toml` 占位符及 MiniMax Python `__init__.py`）与候选根目录。
- `.github/workflows/archive.yml` 在每日定时及手动触发时运行离线全量 `unittest` 并执行 `python -m prompt_archive --clone --output archive`，无变动时跳过提交。
- 抽取完成后自动生成**上游变更报告**：抽取前将旧 `archive/INDEX.md` 快照为 baseline，抽取日志中的 `ERROR:` 行用于定位失败来源；报告分级为 🔴 解析失败（哈希钉值/锚点失效，附新 sha256 重钉提示）、🟡 归档缩水（文件消失、规则命中数下降、单文件字节骤降 ≥30%，捕捉静默退化）、🟢 已更新、⚪ 未变化、❓ 远端探测失败。
- 报告投递：完整报告写入 GitHub Actions Run Summary；🔴/🟡 自动开 Issue（标签 `upstream-drift`，同标题去重只追加评论），下次抽取成功后自动关闭对应 `[drift]` Issue（`[suspect]` 不自动关）；聊天/手机推送为可插拔渠道。
- 推送配置（均可在仓库 Settings 配置，未配置则跳过对应通道）：
  - `vars.DRIFT_NOTIFY_KIND`：`feishu` / `wecom` / `telegram` / `bark`；
  - `secrets.DRIFT_WEBHOOK_URL`：对应渠道的 webhook 或 Bot 地址；
  - `secrets.DRIFT_CHAT_ID`：仅 Telegram 需要；
  - `vars.DRIFT_NOTIFY_ON_SUCCESS`：设为 `false` 可关闭"成功更新"推送。
- 本地手动查询上游是否前进（只读网络探测，不抽取内容）：

```bash
python3 -m prompt_archive drift --baseline archive/INDEX.md --markdown
```

- 抽取后的离线比对（校验新归档相对 baseline 有无缺失或缩水）：

```bash
python3 -m prompt_archive drift --baseline archive/INDEX.md --current <新归档>/INDEX.md --markdown
```
