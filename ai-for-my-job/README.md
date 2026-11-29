<a id="top"></a>

[中文](#zh) | [English](#en)

---

<a id="zh"></a>

## 中文

****ai-for-my-job · 岗位场景****：当你说出自己的职业时，帮你挑出 3 个最值得先试的 AI 场景，并附上可复制提示词；它不替你直接做完具体任务。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：知道 AI 很火，但不知道自己的岗位先试什么。
- **适合谁**：教师、财务、运营、HR、行政、销售、产品、客服、市场、项目经理等；或说不清岗位、但能说出每天最花时间的事的人。
- **不适合**：直接代写周报、改简历、分析某份表格、做网页（应去做具体任务，或换对应 skill）。

### 怎么用

打开本 skill 后，可以直接这样问（示范）：

- 「我是小学老师，AI 能帮我干啥？」
- 「做财务的怎么用 AI 提效？」
- 「我是 HR，给我 3 个 AI 用法」

### 它会怎么做

1. 收下你的职业（可选：每天最花时间的一件事）。
2. 对上 `references/jobs.md` 里 10 个岗位之一；对不上就追问每天最花时间的三件事再归类。
3. 按「高频、省时明显、出错风险低、结果好核对」挑 3 个场景；每个附提示词，并指向对应办公 skill（未上线的标「规划中」）。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

小学语文老师说备课和家长通知最耗时间。输出可能是：①备课演示文稿大纲；②出题与评分标准；③家长通知——各带一句可复制提示词，并说明为什么先推这三件。详见 `examples/teacher-fictional.md`。

### 安装（默认 Claude 桌面版）

1. 在本仓库根目录，把本文件夹打成 zip（顶层必须是 `ai-for-my-job/SKILL.md`）：

```bash
zip -r ai-for-my-job.zip ai-for-my-job/
```

2. 打开 Claude 桌面版或 claude.ai，进入 **Customize > Skills**，上传该 zip。
3. 打开该 skill 的开关后再提问。

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。其他工具（Claude Code、Codex、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

### 限制与注意

- 不编造「平均省时多少小时」之类无出处数字。
- 不写真实个人案例；示例一律虚构。
- 不替用户完成具体任务正文。
- 触发适配结果：**待 Mac 实测**。

### 作者

**华夏路菜菜子**：前大厂 AI 产品增长，现 AI 创业者。

[↑ 返回顶部](#top)

---

<a id="en"></a>

## English

****ai-for-my-job · job scenarios****: When you name your job, it picks three AI scenarios worth trying first, each with a copy-ready prompt. It does not perform the task for you.

### When it helps / How it helps you

- **Problem**: AI is everywhere, but it is unclear which job scenarios to try first.
- **Who**: teachers, finance, ops, HR, admin, sales, PMs, support, marketing, project managers; or anyone who can name their three most time-consuming tasks.
- **Not for**: writing a weekly report for you, rewriting a resume, analyzing a specific spreadsheet, or building a page.

### How to use it

After you turn the skill on, try prompts like:

- "I am an elementary teacher. What can AI help with?"
- "How can finance staff use AI first?"
- "I work in HR. Give me three AI use cases"

### What it does

1. Take your role (optional: the one task that eats the most time).
2. Match one of the ten jobs in `references/jobs.md`, or ask for your three most time-consuming tasks.
3. Pick three scenarios that are frequent, time-saving, low-risk, and easy to check; attach a prompt and point to a related office skill (or “planned”).

### What the output looks like

Fictional example only:

An elementary Chinese teacher says lesson prep and parent notices take the most time. Output may cover: (1) slide outline, (2) quiz + rubric, (3) parent notice—each with a copy-ready prompt and a short reason. See `examples/teacher-fictional.md`.

### Install (Claude Desktop by default)

1. From the repo root, zip this folder so the archive top level is `ai-for-my-job/SKILL.md`:

```bash
zip -r ai-for-my-job.zip ai-for-my-job/
```

2. In Claude Desktop or claude.ai, open **Customize > Skills** and upload the zip.
3. Turn the skill on, then ask.

Source: [Create custom skills](https://claude.com/docs/skills/how-to). For Claude Code, Codex, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

### Limits and notes

- No invented “saves X hours” metrics.
- No real personal cases; examples are fictional.
- Does not write the final work product for you.
- Trigger adaptation: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: former AI product growth lead at major Chinese tech companies, now an AI founder.

[↑ Back to top](#top)
