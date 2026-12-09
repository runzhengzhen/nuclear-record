# 当前公开版本的验证范围

本版仅含工作方法、规范、通用代码和明确标记的虚构示例。不分发真实研究数据、工作簿导出、统计结果、逐项分类、来源台账、稿件或私人会话。

验证项目：

- 核心 Python 十项离线行为测试，及一项 Word 摘录的纯文本段落修订测试。
- Node Illustrator 纯辅助检查、Shell 语法与 Agent Skill 格式校验。
- 公开文件清单及 SHA-256，保留源码公开哈希、Python 语法、维护文档相对链接。
- 检查公开包不含真实项目数据目录、工作簿、数据索引、压缩历史材料或原稿。

不代表已经验证：完整历史研究、真实数据重新计算、Word 原稿渲染、Swift 在实际输入上的 OCR、Illustrator 实机或 MCP 兼容性。原工程和真实数据留在本地，不通过公开历史版本分发。

```bash
python3 -m unittest discover -s tests -v
node tests/test_illustrator_helpers.cjs
zsh -n skills/nuclear-record-workflow/scripts/run_illustrator_jsx.sh
python3 tools/verify_public_files.py
```
