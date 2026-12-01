<a id="top"></a>

[中文](#zh) | [English](#en)

---

<a id="zh"></a>

## 中文

### 学习路径位置

```mermaid
flowchart LR
  ai_sources["ai-sources\n知道看什么"]
  prompt_coach["prompt-coach\n会提问"]
  setup_doctor["setup-doctor\n装上工具"]
  first_build["first-build\n做出作品"]
  ai_for_my_job["ai-for-my-job\n用进工作"]:::current
  skill_maker["skill-maker\n做自己的 skill"]
  ai_sources --> prompt_coach
  prompt_coach --> setup_doctor
  setup_doctor --> first_build
  first_build --> ai_for_my_job
  ai_for_my_job --> skill_maker
  classDef current fill:#fff3bf,stroke:#b08900,stroke-width:2px
```

（高亮为当前 skill。完整说明见仓库 [`docs/learning-path.md`](../docs/learning-path.md)。）

**ai-for-my-job · 岗位场景**：当你说出自己的职业时，帮你挑出 3 个最值得先试的 AI 场景，并附上可复制提示词；它不替你直接做完具体任务。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：知道 AI 很火，但不知道自己的岗位先试什么（覆盖 10 个高频岗位）。
- **适合谁**：教师、财务 / 会计、新媒体运营、HR、行政、销售、产品经理、客服、市场 / 品牌、项目经理；或说不清岗位、但能说出每天最花时间的事的人。
- **不适合**：直接代写周报、改简历、分析某份表格、做网页（应去做具体任务，或换对应 skill）。

### 覆盖哪 10 个岗位

内容来自本 skill 的 `references/jobs.md`。挑选标准：高频、省时明显、出错风险低、结果好核对。尚未发布的办公 skill 标「规划中」。

| 岗位 | 3 个推荐场景 | 指向的 skill |
| --- | --- | --- |
| 教师 | 备课 PPT 大纲；出题与评分标准；家长通知 | PPT（规划中）· prompt-coach |
| 财务 / 会计 | 报表数据体检；差异分析说明；报销制度问答稿 | 数据分析（规划中） |
| 新媒体运营 | 封面与配图说明；选题清单；短视频口播剪辑 | 设计（规划中）· ai-video-skills（规划中） |
| HR | 岗位 JD；面试问题清单；培训课件 | prompt-coach · PPT（规划中） |
| 行政 | 通知与公告；会议纪要；活动海报 | prompt-coach · 设计（规划中） |
| 销售 | 客户跟进话术；周报；报价对比表 | prompt-coach · 数据分析（规划中） |
| 产品经理 | 需求文档初稿；竞品对比表；评审 PPT | PPT（规划中）· 数据分析（规划中） |
| 客服 | 常见问题回复库；投诉回复润色；问题分类统计 | prompt-coach · 数据分析（规划中） |
| 市场 / 品牌 | 活动方案；宣传片脚本；数据复盘 | ai-video-skills（规划中）· 数据分析（规划中） |
| 项目经理 | 周报与进度汇报；风险清单；复盘 PPT | PPT（规划中）· prompt-coach |

如果你的岗位不在上表：会先追问「每天最花时间的三件事」，再按事情归类到相近场景，而不是硬套岗位名。

### 怎么用

打开本 skill 后，可以直接这样问（示范，均来自上表岗位）：

- 「我是小学老师，AI 能帮我干啥？」
- 「新媒体运营用 AI 先从哪开始？」
- 「做市场 / 品牌的，给我 3 个 AI 场景」

### 它会怎么做

1. 收下你的职业（可选：每天最花时间的一件事）。
2. 对上 `references/jobs.md` 里 10 个岗位之一；对不上就追问每天最花时间的三件事再归类。
3. 按「高频、省时明显、出错风险低、结果好核对」挑 3 个场景；每个附提示词，并指向对应办公 skill（未上线的标「规划中」）。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

小学语文老师说备课和家长通知最耗时间。输出可能是：①备课演示文稿大纲；②出题与评分标准；③家长通知——各带一句可复制提示词，并说明为什么先推这三件。详见 `examples/teacher-fictional.md`。

### 安装（默认 Claude 桌面版）

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。

1. 下载本仓库已打好的 zip：[`../dist/ai-for-my-job.zip`](../dist/ai-for-my-job.zip)。点开链接后，再点页面右上角的**下载按钮**（GitHub 当前界面常见文案为 Download raw file；若不同，以页面实际为准）。
2. 打开 Claude 桌面版或 claude.ai，进入侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill。
3. 打开该 skill 的开关后再提问。

其他工具（Claude Code、Codex、WorkBuddy、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

#### 自己打包（可选）

若你改过源文件，可在仓库根目录自行打包（zip 顶层必须是 `ai-for-my-job/SKILL.md`）：

```bash
zip -r ai-for-my-job.zip ai-for-my-job/
```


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

### Place on the learning path

```mermaid
flowchart LR
  ai_sources["ai-sources\nwhat to read"]
  prompt_coach["prompt-coach\nask clearly"]
  setup_doctor["setup-doctor\ninstall tools"]
  first_build["first-build\nfirst build"]
  ai_for_my_job["ai-for-my-job\nuse at work"]:::current
  skill_maker["skill-maker\nmake a skill"]
  ai_sources --> prompt_coach
  prompt_coach --> setup_doctor
  setup_doctor --> first_build
  first_build --> ai_for_my_job
  ai_for_my_job --> skill_maker
  classDef current fill:#fff3bf,stroke:#b08900,stroke-width:2px
```

(Highlighted node is this skill. See [`docs/learning-path.md`](../docs/learning-path.md).)

**ai-for-my-job · job scenarios**: When you name your job, it picks three AI scenarios worth trying first, each with a copy-ready prompt. It does not perform the task for you.

### When it helps / How it helps you

- **Problem**: AI is everywhere, but it is unclear which job scenarios to try first (covers 10 high-frequency roles).
- **Who**: teacher; finance / accounting; new-media operations; HR; admin; sales; product manager; customer support; marketing / brand; project manager—or anyone who can name their most time-consuming daily tasks.
- **Not for**: writing a weekly report for you, rewriting a resume, analyzing a specific spreadsheet, or building a page.

### Which 10 roles are covered

From this skill’s `references/jobs.md`. Selection bar: frequent, time-saving, low-risk, easy to check. Office skills not shipped yet are marked “planned”.

| Role | Three scenarios | Points to |
| --- | --- | --- |
| Teacher | Lesson PPT outline; quiz + rubric; parent notice | PPT (planned) · prompt-coach |
| Finance / accounting | Report data checkup; variance write-up; reimbursement FAQ draft | Data analysis (planned) |
| New-media operations | Cover/image brief; topic list; short talking-head edit | Design (planned) · ai-video-skills (planned) |
| HR | Job JD; interview question list; training deck | prompt-coach · PPT (planned) |
| Admin | Notice/announcement; meeting notes; event poster | prompt-coach · Design (planned) |
| Sales | Follow-up scripts; weekly report; quote comparison table | prompt-coach · Data analysis (planned) |
| Product manager | Requirements draft; competitor table; review PPT | PPT (planned) · Data analysis (planned) |
| Customer support | FAQ reply bank; complaint reply polish; issue classification stats | prompt-coach · Data analysis (planned) |
| Marketing / brand | Campaign plan; promo script; data retro | ai-video-skills (planned) · Data analysis (planned) |
| Project manager | Weekly progress report; risk list; retro PPT | PPT (planned) · prompt-coach |

If your role is not in the table: the skill asks for your three most time-consuming daily tasks and maps those tasks to nearby scenarios instead of forcing a job title.

### How to use it

After you turn the skill on, try prompts like (all from the table above):

- "I am an elementary teacher. What can AI help with?"
- "I do new-media operations. Where should I start with AI?"
- "I work in marketing / brand. Give me three AI scenarios."

### What it does

1. Take your role (optional: the one task that eats the most time).
2. Match one of the ten jobs in `references/jobs.md`, or ask for your three most time-consuming tasks.
3. Pick three scenarios that are frequent, time-saving, low-risk, and easy to check; attach a prompt and point to a related office skill (or “planned”).

### What the output looks like

Fictional example only:

An elementary Chinese teacher says lesson prep and parent notices take the most time. Output may cover: (1) slide outline, (2) quiz + rubric, (3) parent notice—each with a copy-ready prompt and a short reason. See `examples/teacher-fictional.md`.

### Install (Claude Desktop by default)

Source: [Create custom skills](https://claude.com/docs/skills/how-to).

1. Download the ready-made zip: [`../dist/ai-for-my-job.zip`](../dist/ai-for-my-job.zip). After opening the link, use the **Download** button at the top right (GitHub often labels it Download raw file; if the label differs, follow the page).
2. In Claude Desktop or claude.ai, open sidebar **Plugins** (formerly Customize) → upload skill.
3. Turn the skill on, then ask.

For Claude Code, Codex, WorkBuddy, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

#### Pack it yourself (optional)

If you edited the sources, zip from the repo root so the archive top level is `ai-for-my-job/SKILL.md`:

```bash
zip -r ai-for-my-job.zip ai-for-my-job/
```


### Limits and notes

- No invented “saves X hours” metrics.
- No real personal cases; examples are fictional.
- Does not write the final work product for you.
- Trigger adaptation: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: Former AI product growth at a major tech company, now an AI founder.

[↑ Back to top](#top)
