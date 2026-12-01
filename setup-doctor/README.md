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
  setup_doctor["setup-doctor\n装上工具"]:::current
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

**setup-doctor · 安装排障**：在 Mac 上安装或使用 AI 工具卡住时，先做只读自检，再按报错库用人话解释原因并给出官方修复步骤。

### 使用场景 / 对你有什么帮助

- **解决什么问题**：装不上、命令找不到、skill 不生效、API 报 400/401/403/429、上传 zip 认不出来。
- **适合谁**：在 Mac 上使用 Claude 桌面版、Claude Code、Codex、WorkBuddy、DeepSeek Harness 的人。
- **不适合**：教绕过地区或账号限制；也不直接写业务文案或做网页。

### 怎么用

打开本 skill 后，可以直接这样问（示范）：

- 「Claude Code 装不上」
- 「终端说 command not found: claude」
- 「帮我检查电脑能不能装这些工具」

### 它会怎么做

1. 收下报错文字或截图（截图识错依赖你的 AI 能读图；脚本做不到）。
2. 运行 `bash setup-doctor/scripts/doctor.sh --tool all`（只读不改）；Node 版本按工具分别判断。
3. 用关键句匹配 `errors/`；匹配不上就明说库里没有，引导提 issue，不猜。

### 输出长什么样

以说明性示例概括（虚构示例；真实报错复现本身 **待 Mac 实测**）：

自检会逐项输出通过/没通过及人话原因，例如「Node 版本过低，不满足某工具要求」。若匹配到报错库，会给出人话解释、Mac 步骤和出处链接。地区/账号限制只引官方条款。候选真实修复任务见 `examples/README.md`（目录占位亦标明虚构示例）。

### 安装（默认 Claude 桌面版）

出处：[创建自定义 skill](https://claude.com/docs/skills/how-to)。

1. 下载本仓库已打好的 zip：[`../dist/setup-doctor.zip`](../dist/setup-doctor.zip)。点开链接后，再点页面右上角的**下载按钮**（GitHub 当前界面常见文案为 Download raw file；若不同，以页面实际为准）。
2. 打开 Claude 桌面版或 claude.ai，进入侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill。
3. 打开该 skill 的开关后再提问。

其他工具（Claude Code、Codex、WorkBuddy、DeepSeek Harness）见仓库总 [`README.md` 安装章节](../README.md#zh-install)。

不需要脚本时，也可复制总仓库 `dist/single-file/` 里对应的单文件版，粘贴进任意 AI 对话（若该 skill 有单文件版）。

#### 自己打包（可选）

若你改过源文件，可在仓库根目录自行打包（zip 顶层必须是 `setup-doctor/SKILL.md`）：

```bash
zip -r setup-doctor.zip setup-doctor/
```


### 限制与注意

- **目前仅支持 Mac**；Windows 下一版。
- 报错库条目需有官方出处；未核实的不进正式库。
- 不提供任何绕过地区限制的办法。
- 各条真实复现与触发适配：**待 Mac 实测**。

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
  setup_doctor["setup-doctor\ninstall tools"]:::current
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

**setup-doctor · setup doctor**: When AI tooling fails on Mac, it runs a read-only self-check, then matches an error library for a plain-language cause and official fix steps.

### When it helps / How it helps you

- **Problem**: install failures, command not found, skills not triggering, API 400/401/403/429, zip skills not recognized.
- **Who**: Mac users of Claude Desktop, Claude Code, Codex, WorkBuddy, or DeepSeek Harness.
- **Not for**: bypassing region or account limits, or writing business copy / building pages.

### How to use it

After you turn the skill on, try prompts like:

- "Claude Code will not install"
- "Terminal says command not found: claude"
- "Check whether this Mac is ready to install these tools"

### What it does

1. Take the error text or screenshot (screenshot reading needs a vision-capable AI; the script cannot do that).
2. Run `bash setup-doctor/scripts/doctor.sh --tool all` (read-only); Node rules differ by tool.
3. Match `errors/`; if nothing matches, say so and point to an issue template—no guessing.

### What the output looks like

Fictional example (real reproductions are **To be tested on Mac**):

The self-check prints pass/fail lines with plain reasons, e.g. Node too old for a named tool. If an error-library entry matches, you get a cause, Mac steps, and a source link. Region/account limits cite official terms only.

### Install (Claude Desktop by default)

Source: [Create custom skills](https://claude.com/docs/skills/how-to).

1. Download the ready-made zip: [`../dist/setup-doctor.zip`](../dist/setup-doctor.zip). After opening the link, use the **Download** button at the top right (GitHub often labels it Download raw file; if the label differs, follow the page).
2. In Claude Desktop or claude.ai, open sidebar **Plugins** (formerly Customize) → upload skill.
3. Turn the skill on, then ask.

For Claude Code, Codex, WorkBuddy, and DeepSeek Harness, see the root [`README.md` install section](../README.md#en-install).

If this skill has a single-file edition under `dist/single-file/`, you can also paste that Markdown into any AI chat.

#### Pack it yourself (optional)

If you edited the sources, zip from the repo root so the archive top level is `setup-doctor/SKILL.md`:

```bash
zip -r setup-doctor.zip setup-doctor/
```


### Limits and notes

- **Mac only** for now; Windows later.
- Error entries need an official source; unverified items stay out of the library.
- No region-bypass advice.
- Real reproductions and trigger adaptation: **To be tested on Mac**.

### Author

**华夏路菜菜子 (huaxialucaicaizi)**: Former AI product growth at a major tech company, now an AI founder.

[↑ Back to top](#top)
