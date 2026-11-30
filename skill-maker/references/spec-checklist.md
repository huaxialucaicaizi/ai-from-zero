# Agent Skills 规范要点（摘要）

以官方规范为准：[Agent Skills specification](https://agentskills.io/specification)

- `name`：小写 + 连字符，并与文件夹同名
- `description`：写清何时用；建议简洁。**上限分开**：**Claude 桌面版 / claude.ai 上传 ≤ 200 字符**（[how-to](https://claude.com/docs/skills/how-to)）；其他工具按 Agent Skills 规范 **≤ 1024 字符**（[specification](https://agentskills.io/specification)）。默认按 200 写。自测前先数字符。
- 需要时提供 `agents/openai.yaml`（Codex 展示：display_name、short_description、default_prompt）

本仓库 CI 会检查上述字段。
