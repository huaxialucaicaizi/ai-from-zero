<a id="top"></a>

[中文](#zh) | [English](#en)

---

<a id="zh"></a>

## 中文

### 学习路径位置

```mermaid
flowchart LR
  ai_sources["ai-sources\n知道看什么"]
  prompt_coach["prompt-coach\n会提问"]:::current
  setup_doctor["setup-doctor\n装上工具"]
  first_build["first-build\n做出作品"]
  ai_for_my_job["ai-for-my-job\n用进工作"]
  skill_maker["skill-maker\n做自己的 skill"]
  ai_sources --> prompt_coach
  prompt_coach --> setup_doctor
  setup_doctor --> first_build
  first_build --> ai_for_my_job
  ai_for_my_job --> skill_maker
  classDef current fill:#fff3bf,stroke:#b08900,stroke-width:2px
```

（高亮为当前 skill。完整说明见仓库 [`docs/learning-path.md`](../docs/learning-path.md)。）

**prompt-coach · 提问教练**：面向 20 个高频办公场景——写周报、纪要、通知、邮件、方案时不知道怎么跟 AI 提需求，它先对上场景，再最多追问 3 问，写出可复制提示词并说明为什么。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：办公里跟 AI 提需求太模糊（「帮我写周报」「发个通知」），结果答非所问；也覆盖改进提示词、答非所问排查，以及常见 AI 术语。
- **适合谁**：要写周报、纪要、通知、邮件、方案、培训、文案、表格说明等办公材料的人。
- **不适合**：直接替你写完整周报/演示文稿/网页；也不教复杂框架语法。

### 覆盖哪 20 个办公场景

内容来自本 skill 的 `references/scenes.md`（全部为虚构示例，只演示「说清目标 / 读者 / 格式」的差别）。先对上场景，再用该场景「说清后」的要点写提示词。

#### 汇报总结

| 场景 | 模糊说法 → 说清后要点 |
| --- | --- |
| 周报 | 帮我写周报 → 读者=直属领导；先结论后事项；列出本周 3 件事+风险 1 条；200–300 字 |
| 月报 / 季度总结 | 写个总结 → 时间范围、关键指标只引用用户粘贴数字、结构：成果/问题/下季计划 |
| 述职报告 | 写述职 → 时间范围、先结论、成果用用户数字、反思与计划分开 |
| 长文档摘要 | 总结一下 → 目标读者、摘要长度、必须保留的章节；不确定处列出 |

#### 沟通通知

| 场景 | 模糊说法 → 说清后要点 |
| --- | --- |
| 会议纪要 | 整理一下会议 → 出席人、决议、待办（谁/截止日期）、未决议题；不补用户没说的决定 |
| 部门通知 | 发个通知 → 对象、生效时间、要做什么、联系人；语气正式；≤150 字 |
| 邮件回复 | 回这封邮件 → 粘贴来信；态度（同意/婉拒/要信息）；3 段：致谢-答复-下一步 |
| 英文邮件润色 | 润色一下 → 保留原意、正式商务、标出改动意图 |

#### 方案与培训

| 场景 | 模糊说法 → 说清后要点 |
| --- | --- |
| 活动方案 | 做个活动方案 → 目标人数未知则标待确认；含目标、流程、物料、风险；不编预算 |
| 培训大纲 | 培训怎么讲 → 受众职级、时长、每段目标；附课后自测 3 题 |
| PPT 大纲 | 做 PPT → 页数上限、每页一观点、禁止堆砌形容词 |

#### 内容文案

| 场景 | 模糊说法 → 说清后要点 |
| --- | --- |
| 公众号初稿 | 写篇文章 → 读者、标题备选 3、结构、禁止绝对化承诺 |
| 小红书文案 | 写条笔记 → 字数、钩子、正文、标签占位；不虚构体验 |
| 海报文案 | 想句广告语 → 主标题≤12 字、副文案、CTA；品牌语气由用户指定 |
| 产品介绍 | 介绍一下产品 → 受众、3 个卖点对应用户材料、不编客户名 |

#### 数据与表格

| 场景 | 模糊说法 → 说清后要点 |
| --- | --- |
| Excel 公式求助 | 公式怎么写 → 粘贴表头与样例行；说明期望结果；给出公式+一句解释 |
| 数据解读说明 | 看看这表 → 只基于粘贴数据；结论+3 条依据；质量问题单独提醒 |

#### 人事与文档

| 场景 | 模糊说法 → 说清后要点 |
| --- | --- |
| 客户回复话术 | 怎么回客户 → 场景（投诉/询价）、语气、必须包含的信息、禁止承诺 |
| 面试问题设计 | 出面试题 → 岗位、级别、考察点；每题追问方向；不涉及歧视性问题 |
| 合同条款通俗解读 | 这合同啥意思 → 声明不替代法律意见；逐条白话；风险标「需法务确认」 |

### 怎么用

打开本 skill 后，可以直接这样问（示范，均为上表办公场景）：

- 「想让 AI 写周报，该怎么问才不会太空？」
- 「部门通知怎么跟 AI 说清楚对象和生效时间？」
- 「帮我把『整理一下会议』改成能写出可用纪要的提示词」

### 它会怎么做

1. 先对应到 `references/scenes.md` 里的场景；对上就把该场景「说清后」要点当作依据。
2. 最多追问 3 个问题：目标、读者、格式（已说清或场景要点已覆盖的不问）。
3. 给出可复制中文提示词，逐块标注为什么（对应 `references/basics.md`），并附 5 条自检清单。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

用户说「AI 写的周报太空了」。教练对上「周报」场景后，按「读者=领导、先结论、3 件事+1 风险」等要点追问并成稿，说明为什么要先写结论、为什么禁止编造未提供的数据。详见 `examples/weekly-report-fictional.md`。

### 安装（默认 Claude 桌面版）

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。

1. 下载本仓库已打好的 zip：[`../dist/prompt-coach.zip`](../dist/prompt-coach.zip)。点开链接后，再点页面右上角的**下载按钮**（GitHub 当前界面常见文案为 Download raw file；若不同，以页面实际为准）。
2. 打开 Claude 桌面版或 claude.ai，进入侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill。
3. 打开该 skill 的开关后再提问。

其他工具（Claude Code、Codex、WorkBuddy、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

#### 自己打包（可选）

若你改过源文件，可在仓库根目录自行打包（zip 顶层必须是 `prompt-coach/SKILL.md`）：

```bash
zip -r prompt-coach.zip prompt-coach/
```


### 限制与注意

- 方法论只引 OpenAI / Anthropic / Google 官方指南（见 `references/basics.md`）。
- 场景与示例一律标虚构示例。
- 不替用户直接完成任务正文。
- 触发适配结果：**待 Mac 实测**。

### 术语表（附）

常见 AI 黑话见 `references/glossary.md`（token、模型、提示词、上下文窗口、幻觉、多模态、Agent、MCP、skill、API、API Key、插件 / 连接器）。需要时再打开，不是主流程。

### 作者

**华夏路菜菜子**：前大厂 AI 产品增长，现 AI 创业者。

[↑ 返回顶部](#top)

---

<a id="en"></a>

## English

### Place on the learning path

```mermaid
flowchart LR
  ai_sources["ai-sources\nwhat to read"]
  prompt_coach["prompt-coach\nask clearly"]:::current
  setup_doctor["setup-doctor\ninstall tools"]
  first_build["first-build\nfirst build"]
  ai_for_my_job["ai-for-my-job\nuse at work"]
  skill_maker["skill-maker\nmake a skill"]
  ai_sources --> prompt_coach
  prompt_coach --> setup_doctor
  setup_doctor --> first_build
  first_build --> ai_for_my_job
  ai_for_my_job --> skill_maker
  classDef current fill:#fff3bf,stroke:#b08900,stroke-width:2px
```

(Highlighted node is this skill. See [`docs/learning-path.md`](../docs/learning-path.md).)

**prompt-coach · prompt coach**: Built around 20 high-frequency office scenes—weekly reports, meeting notes, notices, email, plans—when you do not know how to ask AI. It matches a scene first, asks at most three questions, then writes a copy-ready prompt and explains why.

### When it helps / How it helps you

- **Problem**: office asks to AI are too vague (“write my weekly report”, “send a notice”), so answers miss the point; also covers prompt cleanup and common AI terms.
- **Who**: people drafting weekly reports, notes, notices, email, plans, training outlines, copy, or table explanations.
- **Not for**: writing the full deliverable for you, or teaching heavy prompt frameworks.

### Which 20 office scenes are covered

From this skill’s `references/scenes.md` (all fictional examples showing clear goal / reader / format). Match a scene first, then use that scene’s “clear” tips.

#### Reports and summaries

| Scene | Vague → clear tips |
| --- | --- |
| Weekly report | “Write my weekly report” → reader = manager; conclusion first; 3 items + 1 risk; 200–300 words |
| Monthly / quarterly summary | “Write a summary” → time range; metrics only from pasted numbers; wins / issues / next plan |
| Performance review write-up | “Write my review” → time range; conclusion first; use user numbers; separate reflection and plan |
| Long-document summary | “Summarize this” → target reader; length; must-keep sections; list uncertainties |

#### Communication and notices

| Scene | Vague → clear tips |
| --- | --- |
| Meeting notes | “Clean up the meeting” → attendees; decisions; owners/due dates; open items; no invented decisions |
| Department notice | “Send a notice” → audience; effective time; action; contact; formal tone; ≤150 Chinese characters |
| Email reply | “Reply to this email” → paste the incoming mail; stance; thanks–answer–next step |
| English email polish | “Polish this” → keep meaning; formal business tone; mark what changed and why |

#### Plans and training

| Scene | Vague → clear tips |
| --- | --- |
| Campaign plan | “Make an event plan” → mark unknown headcount as to-confirm; goals, flow, materials, risks; no invented budget |
| Training outline | “How should I teach this?” → audience level; duration; goals per section; 3 quiz items |
| PPT outline | “Make a PPT” → page cap; one point per page; no adjective stacking |

#### Content and copy

| Scene | Vague → clear tips |
| --- | --- |
| Public-account draft | “Write an article” → reader; 3 title options; structure; no absolute promises |
| Xiaohongshu note | “Write a note” → length; hook; body; tag placeholders; no invented experiences |
| Poster copy | “Need a slogan” → main title ≤12 Chinese characters; subcopy; CTA; brand tone from user |
| Product intro | “Introduce the product” → audience; 3 selling points from user materials; no invented customer names |

#### Data and tables

| Scene | Vague → clear tips |
| --- | --- |
| Excel formula help | “How do I write the formula?” → paste headers and sample rows; expected result; formula + one-line explain |
| Data interpretation | “Look at this table” → only pasted data; conclusion + 3 reasons; call out data-quality issues |

#### People ops and documents

| Scene | Vague → clear tips |
| --- | --- |
| Customer reply script | “How do I reply?” → complaint/inquiry; tone; must-include facts; forbidden promises |
| Interview questions | “Write interview questions” → role; level; what to probe; follow-ups; no discriminatory items |
| Contract plain-language read | “What does this contract mean?” → not legal advice; plain bullets; risks marked for legal review |

### How to use it

After you turn the skill on, try office-scene prompts like:

- "How should I ask AI to write a weekly report that is not empty?"
- "How do I tell AI the audience and effective date for a department notice?"
- "Turn ‘clean up the meeting’ into a prompt that can produce usable meeting notes."

### What it does

1. Match a scene in `references/scenes.md` first; use that scene’s “clear” tips as the base.
2. Ask at most three questions: goal, reader, format (skip what is already clear or covered by the scene).
3. Write one copy-ready Chinese prompt, annotate each block against `references/basics.md`, and attach a five-item self-check.

### What the output looks like

Fictional example only:

The user says weekly reports from AI feel empty. After matching the weekly-report scene, the coach follows “manager as reader, conclusion first, 3 items + 1 risk”, then explains why those constraints matter. See `examples/weekly-report-fictional.md`.

### Install (Claude Desktop by default)

Source: [Create custom skills](https://claude.com/docs/skills/how-to).

1. Download the ready-made zip: [`../dist/prompt-coach.zip`](../dist/prompt-coach.zip). After opening the link, use the **Download** button at the top right (GitHub often labels it Download raw file; if the label differs, follow the page).
2. In Claude Desktop or claude.ai, open sidebar **Plugins** (formerly Customize) → upload skill.
3. Turn the skill on, then ask.

For Claude Code, Codex, WorkBuddy, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

#### Pack it yourself (optional)

If you edited the sources, zip from the repo root so the archive top level is `prompt-coach/SKILL.md`:

```bash
zip -r prompt-coach.zip prompt-coach/
```


### Limits and notes

- Method notes only cite official OpenAI / Anthropic / Google guides (`references/basics.md`).
- Scenes and samples are fictional examples.
- Does not complete the underlying task for you.
- Trigger adaptation: **To be tested on Mac**.

### Glossary (appendix)

Common AI terms live in `references/glossary.md` (token, model, prompt, context window, hallucination, multimodal, Agent, MCP, skill, API, API Key, plugin / connector). Open it when needed; it is not the main path.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: Former AI product growth at a major tech company, now an AI founder.

[↑ Back to top](#top)
