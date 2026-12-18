# 参与这个项目

欢迎改进说明、模板、示例和工具，不必会写代码才可以参与。遇到问题可提交 [Issue](https://github.com/runzhengzhen/nuclear-record/issues/new/choose)，写清想完成什么、卡在哪一步。

## 提交修改

1. Fork 本仓库，在自己的副本中新建分支。
2. 围绕一个问题修改；文档检查表述与链接，工具用虚构输入运行相关测试。
3. 向本仓库 `main` 发起 PR，说明改动、检查结果和仍需讨论的地方。

你也可以让 Agent 协助，提交前自己检查结果。请遵守[行为准则](CODE_OF_CONDUCT.md)。贡献内容需有权按 [MIT 许可](LICENSE)提供；第三方素材保留其许可与署名，见 [NOTICE](NOTICE)。

## 维护约定

- 手册在 `handbook/`，规范在 `standards/`，工具在 `toolkit/scripts/` 与 `nuclear_record/`。同一条规则只在一处维护，其他页面链接过去。
- 公开说明只保留功能、用法和必要限制，不写个人日程、聊天经过或工作流水账。
- 使用虚构示例，不加入私人信源、未发表稿件、聊天、密钥和个人路径。隐私或安全问题通过[私密报告](SECURITY.md)处理。
- Skill 用 `tools/build_skill_bundle.py` 从同源手册打包，修改后检查项目与包内链接。
- 文件变化后更新 `docs/public-files.json`，运行[对应检查](docs/verification.md)。
