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
  first_build["first-build\n做出作品"]:::current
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

**first-build · 第一个作品**：用一句话做出可双击打开的单文件网页（个人页或小工具），每一步讲清在做什么，最后教你截图或分享。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：没写过代码，却想做出第一个能给别人看的小作品，建立信心。
- **适合谁**：零基础、想做个人网页或加班费粗算一类小工具的人。
- **不适合**：改公司线上生产代码；对比建站套餐；写 Word 简历。

### 怎么用

打开本 skill 后，可以直接这样问（示范）：

- 「我想做一个自己的个人网页」
- 「做一个算加班费的小网页」
- 「一句话帮我做个小工具」

### 它会怎么做

1. 问清想做什么、给谁看。
2. 选 `templates/personal-page/` 或 `templates/mini-tool/`，生成或改写单个 HTML。
3. 浏览器打开；按反馈每次只改一处并说明；最后按 `references/share.md` 截图或发布（链接流程 **待 Mac 实测**，打不开就用截图分享）。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

用户要「给朋友看的学 AI 个人页」。会基于 `templates/personal-page/index.html` 改姓名与介绍，保持单文件，浏览器可直接打开；需要链接时再按分享说明走。详见 `examples/personal-page-fictional.md`。

### 安装（默认 Claude 桌面版）

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。

1. 下载本仓库已打好的 zip：[`../dist/first-build.zip`](../dist/first-build.zip)。点开链接后，再点页面右上角的**下载按钮**（GitHub 当前界面常见文案为 Download raw file；若不同，以页面实际为准）。
2. 打开 Claude 桌面版或 claude.ai，进入侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill。
3. 打开该 skill 的开关后再提问。

其他工具（Claude Code、Codex、WorkBuddy、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

#### 自己打包（可选）

若你改过源文件，可在仓库根目录自行打包（zip 顶层必须是 `first-build/SKILL.md`）：

```bash
zip -r first-build.zip first-build/
```


### 限制与注意

- 默认产出单个 HTML，不引入复杂工程。
- 不修改公司或线上生产代码。
- 分享链接依赖 GitHub 账号与官方 Pages 流程；打不开就用截图分享。
- 触发与完整分享实测：**待 Mac 实测**。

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
  first_build["first-build\nfirst build"]:::current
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

**first-build · first build**: Build a single-file page you can open locally from one sentence (personal page or mini tool), explain each step, then share via screenshot or link.

### When it helps / How it helps you

- **Problem**: you have never coded, but want a small shareable project and some confidence.
- **Who**: beginners building a personal page or a tiny tool like an overtime estimator.
- **Not for**: changing production company code, comparing site builders, or writing a Word resume.

### How to use it

After you turn the skill on, try prompts like:

- "I want a personal web page"
- "Make a small overtime-pay estimator page"
- "Build a tiny tool from one sentence"

### What it does

1. Clarify what to build and for whom.
2. Pick `templates/personal-page/` or `templates/mini-tool/` and produce one HTML file.
3. Open in a browser; change one thing at a time with an explanation; then screenshot or publish via `references/share.md` (link flow **To be tested on Mac**; mainland access **To be verified**).

### What the output looks like

Fictional example only:

The user wants a personal page to show friends they are learning AI. The skill adapts `templates/personal-page/index.html`, keeps a single file you can open locally, then follows the share notes if a link is needed. See `examples/personal-page-fictional.md`.

### Install (Claude Desktop by default)

Source: [Create custom skills](https://claude.com/docs/skills/how-to).

1. Download the ready-made zip: [`../dist/first-build.zip`](../dist/first-build.zip). After opening the link, use the **Download** button at the top right (GitHub often labels it Download raw file; if the label differs, follow the page).
2. In Claude Desktop or claude.ai, open sidebar **Plugins** (formerly Customize) → upload skill.
3. Turn the skill on, then ask.

For Claude Code, Codex, WorkBuddy, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

#### Pack it yourself (optional)

If you edited the sources, zip from the repo root so the archive top level is `first-build/SKILL.md`:

```bash
zip -r first-build.zip first-build/
```


### Limits and notes

- Default output is one HTML file, not a complex project.
- Does not modify company or production code.
- Share links need a GitHub account and official Pages steps; mainland access is **To be verified**.
- Trigger and full share flow: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: Former AI product growth at a major tech company, now an AI founder.

[↑ Back to top](#top)
