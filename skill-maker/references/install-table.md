# 安装路径摘要（与仓库 README 一致）

默认推荐：**Claude 桌面版 / claude.ai** 上传 zip。其他工具可选。

| 工具 | 怎么装 skill | 说明与出处 |
| --- | --- | --- |
| Claude 桌面版 / claude.ai（默认） | 下载仓库 `dist/<name>.zip`（或自行打包，zip 顶层必须是 `<name>/SKILL.md`），在侧边栏 **Plugins**（旧版叫 Customize）→ 上传 skill，并打开开关 | [创建自定义 skill](https://claude.com/docs/skills/how-to) · [Skills 总览](https://claude.com/docs/skills/overview) |
| Claude Code | 个人：`~/.claude/skills/<name>/SKILL.md`；项目：`.claude/skills/<name>/SKILL.md` | [Skills 文档](https://code.claude.com/docs/en/skills) |
| Codex | 用户：`$HOME/.agents/skills`；仓库：`.agents/skills` | [Build skills](https://learn.chatgpt.com/docs/build-skills) |
| WorkBuddy | 项目级：工作区 `.codebuddy/skills/<name>/`（含 `SKILL.md`）。用户级目录：**未知**（官方写「用户配置目录」，具体路径以当前文档为准）。也可上传本地技能包或从技能市场安装 | [Mac 安装](https://www.workbuddy.ai/docs/zh/workbuddy/From-Beginner-to-Expert-Guide/Installation-Mac-Guide) · [技能](https://www.workbuddy.ai/docs/zh/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills) · [技能市场 / 开关](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [IDE Skills](https://www.workbuddy.ai/docs/ide/Features/Skills) |
| DeepSeek Harness | 项目：`<git-root>/.dsh/skills/` 或 `.agents/skills/`；用户：`~/.dsh/skills/` 或 `~/.agents/skills/` | 不递归深嵌套；[skills 子系统](https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/master/docs/subsystems/skills.md) |

无脚本 skill 也可粘贴 CI 生成的 `dist/single-file/<skill>.md`。


侧边栏「Customize」改名为「Plugins」见官方帮助中心：[Manage plugins, skills, and connectors from one Plugins page](https://support.claude.com/en/articles/17740565-manage-plugins-skills-and-connectors-from-one-plugins-page)。创建/上传 zip 步骤见 [Create custom skills](https://claude.com/docs/skills/how-to)（文中仍可能写 Customize，或以 Plugins 为准）。Plugins 页上具体上传按钮文案以当前界面为准；未在官方写死的子按钮名标「未知」。
