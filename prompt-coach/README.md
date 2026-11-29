<a id="top"></a>

[中文](#zh) | [English](#en)

---

<a id="zh"></a>

## 中文

****prompt-coach · 提问教练****：教你把需求说清楚：最多追问 3 个问题，写出可复制提示词，并逐块说明为什么这样写。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：AI 总答非所问；提示词太空；想搞懂常见 AI 术语。
- **适合谁**：要写周报、纪要、通知等办公提示词的人；想改进现有提示词的人。
- **不适合**：直接替你写完整周报/演示文稿/网页；也不教复杂框架语法。

### 怎么用

打开本 skill 后，可以直接这样问（示范）：

- 「帮我把这段提示词改清楚」
- 「想让 AI 写会议纪要，该怎么问？」
- 「为什么 AI 总是答非所问？」

### 它会怎么做

1. 最多追问 3 个问题：目标、读者、格式（已说清的不问）。
2. 给出一段可直接复制的中文提示词。
3. 逐块标注为什么这样写（对应 `references/basics.md` 的官方建议），并附 5 条自检清单。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

用户说「AI 写的周报太空了」。教练问清读者与篇幅后，给出含结构约束的提示词，并说明为什么要先写结论、为什么禁止编造未提供的数据。详见 `examples/weekly-report-fictional.md`。

### 安装（默认 Claude 桌面版）

1. 在本仓库根目录，把本文件夹打成 zip（顶层必须是 `prompt-coach/SKILL.md`）：

```bash
zip -r prompt-coach.zip prompt-coach/
```

2. 打开 Claude 桌面版或 claude.ai，进入 **Customize > Skills**，上传该 zip。
3. 打开该 skill 的开关后再提问。

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。其他工具（Claude Code、Codex、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

### 限制与注意

- 方法论只引 OpenAI / Anthropic / Google 官方指南（见 `references/basics.md`）。
- 场景与示例一律标虚构示例。
- 不替用户直接完成任务正文。
- 触发适配结果：**待 Mac 实测**。

### 作者

**华夏路菜菜子**：前大厂 AI 产品增长，现 AI 创业者。

[↑ 返回顶部](#top)

---

<a id="en"></a>

## English

****prompt-coach · prompt coach****: Teaches you to ask clearly: at most three follow-up questions, a copy-ready prompt, and a short note on why each part is there.

### When it helps / How it helps you

- **Problem**: answers miss the point; prompts are vague; AI jargon is confusing.
- **Who**: people writing office prompts (weekly reports, notes, notices) or improving an existing prompt.
- **Not for**: writing the full deliverable for you, or teaching heavy prompt frameworks.

### How to use it

After you turn the skill on, try prompts like:

- "Help me clarify this prompt"
- "How should I ask AI to write meeting notes?"
- "Why does AI keep missing the point?"

### What it does

1. Ask at most three questions: goal, reader, format (skip what is already clear).
2. Write one copy-ready Chinese prompt.
3. Annotate each block against `references/basics.md`, then attach a five-item self-check.

### What the output looks like

Fictional example only:

The user says weekly reports from AI feel empty. After clarifying reader and length, the coach returns a structured prompt and explains why conclusion-first and “do not invent numbers” matter. See `examples/weekly-report-fictional.md`.

### Install (Claude Desktop by default)

1. From the repo root, zip this folder so the archive top level is `prompt-coach/SKILL.md`:

```bash
zip -r prompt-coach.zip prompt-coach/
```

2. In Claude Desktop or claude.ai, open **Customize > Skills** and upload the zip.
3. Turn the skill on, then ask.

Source: [Create custom skills](https://claude.com/docs/skills/how-to). For Claude Code, Codex, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

### Limits and notes

- Method notes only cite official OpenAI / Anthropic / Google guides (`references/basics.md`).
- Scenes and samples are fictional examples.
- Does not complete the underlying task for you.
- Trigger adaptation: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: former AI product growth lead at major Chinese tech companies, now an AI founder.

[↑ Back to top](#top)
