# 在核真录项目中工作

先读 README，再按任务读取 `handbook/` 和 `standards/`。从当前稿和明确目标开始，能代办的操作直接完成；带新用户时每次引导一步，见 `handbook/getting-started-with-ai.md`。

- 方法只维护一份，工具放在 `toolkit/scripts/`，工作区命令放在 `nuclear_record/`。Skill 通过 `tools/build_skill_bundle.py` 同源打包。
- 原始资料、图片和稿件保留，修改另存版本。真实数据、未发表稿件、私人信源与品牌母版不放进公开仓库；示例明确标注虚构。
- 做图先看视觉规范。可直接制作 SVG，不强制使用 Adobe。事实、计算、视觉检查和最终确认分别处理。
- 不自动发送邮件或消息。读取微信只用已有本地只读代码或无界面接口，不通过界面查看。
- 修改后检查相关行为、相对链接和发布清单，运行 `tools/verify_public_files.py` 与 `tools/check_privacy.py`。

公开文档只写功能、用法、必要规范与限制。不写个人操作日程、会话经过或“曾经做过什么”；同一条规则不在多处展开。
