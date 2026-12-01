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
  ai_for_my_job["ai-for-my-job\n用进工作"]
  skill_maker["skill-maker\n做自己的 skill"]:::current
  ai_sources --> prompt_coach
  prompt_coach --> setup_doctor
  setup_doctor --> first_build
  first_build --> ai_for_my_job
  ai_for_my_job --> skill_maker
  classDef current fill:#fff3bf,stroke:#b08900,stroke-width:2px
```

（高亮为当前 skill。完整说明见仓库 [`docs/learning-path.md`](../docs/learning-path.md)。）

**skill-maker · 做自己的 skill**：把你反复使用的提示词打成可安装的 skill：起名、写 description、生成 SKILL.md，并说明怎么用 Claude 桌面版上传测试。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：常用提示词每次重写、容易漏约束，也不好分享给同事。
- **适合谁**：已经有一段稳定提示词、想打包复用的人。
- **不适合**：代写周报正文；排障「skill 不生效」（用 setup-doctor）；商店上架运营。

### 怎么用

打开本 skill 后，可以直接这样问（示范）：

- 「把我常用的提示词做成 skill」
- 「SKILL.md 怎么写？」
- 「帮我做一个写周报的 skill」

### 它会怎么做

1. 问清什么时候该触发。
2. 起 kebab-case 的 `name`，写清触发场景的 `description`（Claude 桌面版 / claude.ai ≤ 200 字符；其他工具按规范 ≤ 1024；默认按 200）。自测前先做长度检查。
3. 整理 SKILL.md；默认指导用 Claude 桌面版打 zip 上传；让你写 5 句该触发、5 句不该触发自测。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

用户要把「写周报」提示词打包。会得到 name 如 `weekly-report-helper`、写清触发场景的 description、示例 `examples/weekly-report-skill/SKILL.example.md`，以及 zip 上传与自测步骤。详见 `examples/weekly-report-fictional.md`。

### 安装（默认 Claude 桌面版）

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。

1. 下载本仓库已打好的 zip：[`../dist/skill-maker.zip`](../dist/skill-maker.zip)。点开链接后，再点页面右上角的**下载按钮**（GitHub 当前界面常见文案为 Download raw file；若不同，以页面实际为准）。
2. 打开 Claude 桌面版或 claude.ai，进入侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill。
3. 打开该 skill 的开关后再提问。

其他工具（Claude Code、Codex、WorkBuddy、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

#### 自己打包（可选）

若你改过源文件，可在仓库根目录自行打包（zip 顶层必须是 `skill-maker/SKILL.md`）：

```bash
zip -r skill-maker.zip skill-maker/
```


### 限制与注意

- 规范要点见 `references/spec-checklist.md` 与 [Agent Skills 规范](https://agentskills.io/specification)。
- 不做第三方商店上架流程。
- 完整桌面版实装与触发适配：**待 Mac 实测**。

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
  ai_for_my_job["ai-for-my-job\nuse at work"]
  skill_maker["skill-maker\nmake a skill"]:::current
  ai_sources --> prompt_coach
  prompt_coach --> setup_doctor
  setup_doctor --> first_build
  first_build --> ai_for_my_job
  ai_for_my_job --> skill_maker
  classDef current fill:#fff3bf,stroke:#b08900,stroke-width:2px
```

(Highlighted node is this skill. See [`docs/learning-path.md`](../docs/learning-path.md).)

**skill-maker · skill maker**: Turns a reused prompt into an installable skill: name, description, SKILL.md, then Claude Desktop zip upload and a simple trigger test.

### When it helps / How it helps you

- **Problem**: you keep rewriting the same prompt, miss constraints, and cannot share it cleanly.
- **Who**: people with a stable prompt who want a reusable installable skill.
- **Not for**: writing the weekly report body, debugging “skill not triggering” (use setup-doctor), or store listing ops.

### How to use it

After you turn the skill on, try prompts like:

- "Turn my usual prompt into a skill"
- "How do I write SKILL.md?"
- "Help me make a weekly-report skill"

### What it does

1. Clarify when it should trigger.
2. Pick a kebab-case `name` and a clear `description` (Claude Desktop / claude.ai ≤ 200 characters; other tools ≤ 1024 per the Agent Skills spec; default to 200). Check length before self-test.
3. Draft SKILL.md; default install is Claude Desktop zip upload; have you write 5 should-trigger and 5 should-not prompts.

### What the output looks like

Fictional example only:

The user packages a weekly-report prompt. You get a name like `weekly-report-helper`, a trigger-focused description, sample file `examples/weekly-report-skill/SKILL.example.md`, plus zip upload and self-test steps. See `examples/weekly-report-fictional.md`.

### Install (Claude Desktop by default)

Source: [Create custom skills](https://claude.com/docs/skills/how-to).

1. Download the ready-made zip: [`../dist/skill-maker.zip`](../dist/skill-maker.zip). After opening the link, use the **Download** button at the top right (GitHub often labels it Download raw file; if the label differs, follow the page).
2. In Claude Desktop or claude.ai, open sidebar **Plugins** (formerly Customize) → upload skill.
3. Turn the skill on, then ask.

For Claude Code, Codex, WorkBuddy, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

#### Pack it yourself (optional)

If you edited the sources, zip from the repo root so the archive top level is `skill-maker/SKILL.md`:

```bash
zip -r skill-maker.zip skill-maker/
```


### Limits and notes

- Spec notes: `references/spec-checklist.md` and the [Agent Skills specification](https://agentskills.io/specification).
- No third-party store listing workflow.
- Full Desktop install and trigger adaptation: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: Former AI product growth at a major tech company, now an AI founder.

[↑ Back to top](#top)
