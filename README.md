# Agent 提示词抽取

从 10 个官方产品仓库及两个第三方参考仓库，抽取系统提示词、模型相关变体、工具与参数说明、内置 skill 文本。**抽取结果是 Markdown 文本**：上游源码仅作为解析依据，不复制到结果目录。结果目录只包含 `.md` 文件；`archive/INDEX.md` 保存来源和条件等机器可读元数据，`archive/README.md` 是浏览入口。

## 使用

需要 Git 和 Python 3.12.8；无需安装 Python 第三方依赖。若已将上游仓库克隆到 `tmp/` 对应目录：

```sh
python3 -m prompt_archive --sources-dir tmp --output archive
python3 -m unittest discover -s tests -v
```

从 GitHub 默认分支全新浅克隆后抽取：

```sh
python3 -m prompt_archive --clone --output archive
```

每次从各仓库的固定 HEAD Git 对象读取，校验 origin 并记录完整 commit；不会读取本机未提交的修改，也不会执行上游代码。所有来源抽取和校验成功后才替换旧归档；失败时旧归档不变。输出目录必须不存在或已有合法归档，且不能与上游目录重叠。

## 阅读结果

- 优先查看 `archive/<厂商>/<来源>/system-prompts/`：每个已确认的模型或共享提示词对应一个 Markdown 文件，按调用链顺序合并已确认的片段。互斥的产品模式或消息投影集中在同一文件的不同场景中；角色、系统消息边界、条件分支与变量均予以保留。
- `tools/` 按可确认的工具归档工具描述和参数说明；同一工具的条件模板单独标识，不能盲目视为同时启用。`skills/` 保存技能正文及 Markdown 指引；第三方资料按 agent、reminder 和参数等细分。
- 每个来源的 `README.md` 提供文件、适用条件及固定提交的源码与调用链链接；`INDEX.md` 在 Markdown 注释中保存机器可读的完整索引，`UNCLASSIFIED.md` 列出待核对候选。原文中的模板变量会保留，不会捏造运行时值。
- Codex 的模型文件是内置目录中的 developer 基础指令，假定显式启用 `tools.update_plan`；Gemini 是上游模拟环境中的系统指令快照；Qwen 是上游测试的核心基础提示词；DeepSeek 是上游 headless 测试中的初始系统消息。它们不包含独立的工具声明及所有运行时追加消息。
- `other-prompts/other-independent-system-prompts.md` 集中保存不同角色、独立任务或尚不能证明属于同一次请求的片段；这不是按运行顺序拼接的系统提示词。第三方 Claude Code 组件同样无法证明完整的运行顺序，会集中标注为未组装；参考库中的完整模型快照仍按模型分别保存。
- 部分内容依赖变量、外部上下文和插件。无法静态还原时，只保留经源码确认的模板或条件，**不声称其为完整实发请求**。工具参数仅输出可可靠提取的说明；Grok 当前没有随仓库跟踪的内置技能。
- 可执行的 skill 配套脚本、二进制资源及源码不会复制；Markdown 中原本属于提示词的代码示例则按原文保留。完整 skill 执行包请查阅对应上游仓库。
- `PiebaldAI` 和 `asgeirtj` 的资料为第三方整理，不等同于官方源码或完整会话。参考仓库自身的许可声明不证明第三方原文的再分发授权；提交或发布归档前请评估具体文本的权利范围。

## 上游变化和 CI

`config/sources-*.json` 定义来源、必需入口和候选目录。每个必需匹配模式都要找到上游文件；已明确验证的模型场景、工具和系统提示词抽取不成功也会报错。静态工具只解析可确认的字面说明，不执行源码或外部变量。`INDEX.md` 中的候选项 列出待检查的候选源文件；它是启发式清单，会有误报，也无法发现所有动态注入。上游结构变化时，按报错和来源核对并更新相应的 Markdown 适配器与测试。

`.github/workflows/archive.yml` 在每天北京时间 08:00 和手动触发时全量浅克隆；所有来源及测试均通过后才创建或更新 `automation/prompt-archive` PR，无变化不会创建空 PR。PR 汇总上游提交；推送与 PR 运行离线测试。GitHub 仓库需要允许 Actions 创建 pull request 并授予工作流中声明的权限。默认 `GITHUB_TOKEN` 创建的 PR 可能不触发其他工作流，如需联动必需检查，应按 GitHub 的令牌策略配置凭据。
