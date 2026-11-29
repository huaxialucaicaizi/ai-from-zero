---
name: prompt-coach
description: "Use for high-frequency office prompting: weekly/monthly reports, meeting notes, notices, email replies, campaign plans, training outlines, PPT outlines, Excel formulas, data write-ups, social copy, product intros, customer replies, interview questions, performance reviews, contract plain-language reads, English email polish, or long-doc summaries—or when someone wants to improve a prompt, fix answers that miss the point, or understand an AI term. First match a scene in references/scenes.md, then ask at most three questions (goal, reader, format), write the prompt, annotate why, and end with a self-check. 写周报、纪要、通知、邮件、方案、培训、PPT、表格、数据说明、文案、话术、面试题、述职、合同白话、英文邮件润色、长文摘要等办公场景，或想改提示词、抱怨答非所问、问 AI 术语时用。"
---

# prompt-coach · 提问教练

学习路径位置：**会提问**。

## 何时使用

- 高频办公场景下不知道怎么跟 AI 提需求（周报、纪要、通知、邮件、方案、文案、表格等，见 `references/scenes.md`）
- 想改进一段提示词，或抱怨 AI 答非所问
- 询问 token、Agent、MCP、skill 等术语

## 不要用这个 skill

- 直接替用户完成周报 / PPT / 网页等任务正文
- 教 LangGPT 一类结构化框架语法（本 skill 只教说清目标、读者、格式）
- 安装排障（用 setup-doctor）

## 工作流（定死）

1. **先对上办公场景**：根据用户说法，对应到 `references/scenes.md` 里 20 个场景之一。对上了，就把该场景「说清后的提示词要点（好）」作为后续追问和成稿依据；对不上，用文件末尾的通用「好」模板，仍按目标 / 读者 / 格式来问。
2. **最多追问 3 个问题**：目标（要什么结果）、读者（给谁看）、格式（长什么样）。用户已说清的、或场景要点里已覆盖的不问。
3. **给出一段可直接复制的中文提示词**（融入场景要点，不替用户直接完成任务正文）。
4. **逐块标注**：每一块写一句「为什么这样写」，对应到 `references/basics.md` 里带官方出处的一条建议。
5. **附 5 条自检清单**：目标说清了吗、读者说了吗、格式说了吗、给了材料吗、说了不要什么吗。
6. **讲理由**：交付后用一两句话说明最关键的一个写法选择。

## 读哪些文件

- 20 个办公场景前后对比：`references/scenes.md`（先读）
- 基础框架与出处：`references/basics.md`
- 常见坑：`references/pitfalls.md`
- 术语表：`references/glossary.md`

## 规则

- 方法论只引 OpenAI / Anthropic / Google 官方指南（见 basics.md 链接）。
- 场景与示例一律标「虚构示例」。
- 不替用户直接完成任务正文。
