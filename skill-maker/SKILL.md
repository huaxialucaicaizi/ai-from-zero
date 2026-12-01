---
name: skill-maker
description: "Use when turning a reused prompt into an installable skill: guide name/description, write SKILL.md, install (Claude Desktop zip or other agents), and test triggers. 把常用提示词做成可安装 skill 时用。"
---

# skill-maker · 做自己的 skill

学习路径位置：**做自己的 skill**。

## 何时使用

- 把常用提示词 / 工作流变成可安装 skill
- 问 SKILL.md、description 怎么写才会被触发

## 不要用这个 skill

- 代写周报正文、排障「skill 不生效」（后者用 setup-doctor）
- 上架到某商店的运营流程

## 工作流

1. 问清什么时候该触发。
2. 起 `name`（小写加连字符）→ 写 `description`（触发场景写清）。**长度上限分开写**：上传 Claude 桌面版 / claude.ai 时 **不超过 200 字符**（[官方 how-to](https://claude.com/docs/skills/how-to)）；其他工具按 [Agent Skills 规范](https://agentskills.io/specification) **不超过 1024 字符**。默认按 200 写，才能走桌面版上传。
3. 整理成 `SKILL.md` 正文。
4. **默认安装（Claude 桌面版）**：把文件夹打成 zip（顶层是 `<name>/SKILL.md`），在侧边栏 Plugins（旧版叫 Customize）→ 上传 skill，并打开开关。详见 `references/install-table.md` 与 [官方 how-to](https://claude.com/docs/skills/how-to)。
5. 可选：Claude Code / Codex / WorkBuddy / DeepSeek Harness 的目录或上传方式见同表。
6. **自测前先做长度检查**：数一下 `description` 字符数；若要上传 Claude 桌面版 / claude.ai，必须 ≤ 200，否则先缩短再测。然后让用户写 5 句该触发、5 句不该触发。
7. 讲理由：为什么 description 要比正文更「会触发」。

规范要点见 `references/spec-checklist.md`。示例：`examples/weekly-report-skill/SKILL.example.md`（虚构示例；故意不用 `SKILL.md` 文件名，避免 zip 里出现两个）。
