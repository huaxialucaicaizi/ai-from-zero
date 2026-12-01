# #23 WorkBuddy：技能已安装但关闭后新任务调不到

| 字段 | 内容 |
| --- | --- |
| 报错原文 / 现象 | 技能仍在已安装列表，但关闭后新任务调不到 / 看起来像没生效 |
| 平台 | WorkBuddy |
| 人话解释 | 关闭技能后，已加载到当前会话的仍可用；**新会话**才完全按开关状态生效。新任务若在旧会话里，可能仍按旧状态走。 |
| 出处 | https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market |
| 实测记录 | 待 Mac 实测 |

## Mac 修复步骤

1. 打开 WorkBuddy 技能 / 技能市场页面，确认目标技能为「启用」。
2. **新开一个会话**再试同一句话（不要只在旧对话里重试）。
3. 若是项目级技能，确认工作区下存在 `.codebuddy/skills/<name>/SKILL.md`（见官方 Skills / 项目文档）。
4. 也可改用「上传本地技能包」方式安装后再开新会话测试。

## 备注

用户级技能的具体目录路径以官方当前文档为准；本条不写未在官方页写死的路径。
