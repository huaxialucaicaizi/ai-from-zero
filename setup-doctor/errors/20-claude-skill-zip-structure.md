# #20 Claude 桌面版：上传了 zip 但 Skills 里不出现 / 无法识别

| 字段 | 内容 |
| --- | --- |
| 报错原文 / 现象 | 上传自定义 skill 的 zip 后，在侧边栏 Plugins（旧版叫 Customize）页面里看不到，或提示结构不对 / 上传失败 |
| 平台 | Claude 桌面版 / claude.ai |
| 人话解释 | 常见两类原因：① zip 结构不对——必须是「技能文件夹/SKILL.md」，不能把 SKILL.md 直接放在压缩包根目录；② `description` **超过 200 字符**导致上传失败（Claude.ai 上限，见官方 how-to）。 |
| 出处 | https://claude.com/docs/skills/how-to |
| 实测记录 | 待 Mac 实测 |

## Mac 修复步骤

1. 确认文件夹名与 `SKILL.md` 里的 `name` 一致。
2. 用编辑器或脚本数字符：`description` 必须 **≤ 200**（中英混写按字符计）；超长先缩短再打包。
3. 在父目录打包：`zip -r <name>.zip <name>/`（压缩的是文件夹，不是里面的零散文件）；或直接用仓库 `dist/<name>.zip`。
4. 用 `unzip -l <name>.zip` 检查：每条路径应以 `<name>/` 开头，且包含 `<name>/SKILL.md`。
5. 重新在侧边栏 Plugins（旧版叫 Customize）→ 上传 skill，并打开开关。
