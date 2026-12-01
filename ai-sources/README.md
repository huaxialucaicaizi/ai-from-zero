<a id="top"></a>

[中文](#zh) | [English](#en)

---

<a id="zh"></a>

## 中文

### 学习路径位置

```mermaid
flowchart LR
  ai_sources["ai-sources\n知道看什么"]:::current
  prompt_coach["prompt-coach\n会提问"]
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

**ai-sources · 信息源导航**：帮零基础的人找到靠谱的一手 AI 信息源，并按清单评估付费课或博主页面，避免被营销话术带着走。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：信息太多、不知道信谁；想买课又怕踩坑。
- **适合谁**：刚开始学 AI、想要官方免费课或入学清单的人；贴来课程/博主页面想做避坑评估的人。
- **不适合**：直接代写文案、安装排障、按岗位给场景（请用其他 skill）。

### 怎么用

打开本 skill 后，可以直接这样问（示范）：

- 「我想学 AI，应该先看哪些官方一手信息源？」
- 「有没有靠谱的 AI 入门课推荐？」
- 「帮我看看这个训练营页面有没有坑（粘贴页面文字）」

### 它会怎么做

1. 判断你是要「推荐信息源」还是「评估贴来的页面」。
2. 推荐时：问一句学习阶段，从 `sources.md` 按阶段给出官方一手源。
3. 评估时：按 `references/criteria.md` 逐条标「符合 / 不符合 / 未知」，并摘页面原文作证据；最后给「值得 / 谨慎 / 不建议」和一句理由。

### 输出长什么样

以虚构示例说明（全部为虚构示例）：

用户贴了一门「999 元 AI 躺赢训练营」页面，文案含「不学就被淘汰」「月入过万」，未见退款与讲师作品。评估会标出恐吓话术、收入承诺等「不符合」，交付规则缺失处标「未知」，结论倾向「不建议」，并指向 `sources.md` 里的官方免费课。详见 `examples/course-review-fictional.md`。

### 安装（默认 Claude 桌面版）

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。

1. 下载本仓库已打好的 zip：[`../dist/ai-sources.zip`](../dist/ai-sources.zip)。点开链接后，再点页面右上角的**下载按钮**（GitHub 当前界面常见文案为 Download raw file；若不同，以页面实际为准）。
2. 打开 Claude 桌面版或 claude.ai，进入侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill。
3. 打开该 skill 的开关后再提问。

其他工具（Claude Code、Codex、WorkBuddy、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

#### 自己打包（可选）

若你改过源文件，可在仓库根目录自行打包（zip 顶层必须是 `ai-sources/SKILL.md`）：

```bash
zip -r ai-sources.zip ai-sources/
```


### 限制与注意

- 第一版名单只含官方一手源；博主名单未收录。
- 页面没写的信息一律写「未知」，不替页面补全。
- 不编粉丝数、评价或收入承诺。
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
  ai_sources["ai-sources\nwhat to read"]:::current
  prompt_coach["prompt-coach\nask clearly"]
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

**ai-sources · source guide**: Helps beginners find trustworthy first-party AI sources and evaluate paid courses or creator pages against a checklist.

### When it helps / How it helps you

- **Problem**: too much noise; hard to know whom to trust; paid courses that may overpromise.
- **Who**: beginners who want official free courses or a starter list; people pasting a course or creator page for a red-flag review.
- **Not for**: writing copy, install troubleshooting, or job-scenario advice (use the other skills).

### How to use it

After you turn the skill on, try prompts like:

- "Where should a beginner look for official first-party AI sources?"
- "Any trustworthy free intro courses?"
- "Please review this course page for red flags (paste the page text)"

### What it does

1. Decide whether you need source recommendations or a page review.
2. For recommendations: ask your learning stage, then pull first-party sources from `sources.md`.
3. For reviews: score each checklist item as match / mismatch / unknown with quoted evidence, then conclude worth it / caution / not recommended.

### What the output looks like

Fictional example only:

A pasted “¥999 AI get-rich camp” page with fear marketing and income promises, but no refund rules or instructor portfolio. The skill marks those as mismatches, labels missing facts as unknown, leans to “not recommended”, and points to official free courses in `sources.md`. See `examples/course-review-fictional.md`.

### Install (Claude Desktop by default)

Source: [Create custom skills](https://claude.com/docs/skills/how-to).

1. Download the ready-made zip: [`../dist/ai-sources.zip`](../dist/ai-sources.zip). After opening the link, use the **Download** button at the top right (GitHub often labels it Download raw file; if the label differs, follow the page).
2. In Claude Desktop or claude.ai, open sidebar **Plugins** (formerly Customize) → upload skill.
3. Turn the skill on, then ask.

For Claude Code, Codex, WorkBuddy, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

#### Pack it yourself (optional)

If you edited the sources, zip from the repo root so the archive top level is `ai-sources/SKILL.md`:

```bash
zip -r ai-sources.zip ai-sources/
```


### Limits and notes

- v1 source list is official first-party only; creator lists are not included yet.
- Anything missing on the page is “unknown”; the skill does not invent facts.
- No fabricated follower counts, reviews, or income claims.
- Trigger adaptation: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: Former AI product growth at a major tech company, now an AI founder.

[↑ Back to top](#top)
