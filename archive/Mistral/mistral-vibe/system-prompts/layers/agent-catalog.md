子代理目录行的格式为 `- <name>: <description>`。

目录由 `catalog_prompt_section()` 渲染：最多列出 30 个代理类型，每个名称按原样列出，描述压缩为单行并在词边界截断；被省略时追加 `config_catalog_more` 提示行。