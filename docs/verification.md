# 维护检查

在仓库根目录运行：

```bash
python3 -m unittest discover -s tests -v
node tests/test_illustrator_helpers.cjs
node --test tests/test_illustrator_review.cjs tests/test_photoshop_bridge.mjs
zsh -n toolkit/scripts/run_illustrator_jsx.sh
python3 tools/verify_public_files.py
python3 tools/check_privacy.py
```

Python 需要 3.10+，Node.js 需要 18+。图像测试使用可选 Pillow；留意缺少依赖时的跳过项。

文档修改检查链接与示例命令，文件变化后更新 `docs/public-files.json`。隐私扫描覆盖当前目录，不能代替人工阅读，也不代表旧提交或外部副本已处理。

测试检查数据引用、数量刻度、输出保护、打包和模拟应用行为。发布图表仍需核对来源、字体与实际预览；模拟测试不证明目标 Adobe 版本已经兼容。运行条件见[工具说明](code-map.md)。

检查独立 Skill 包：

```bash
python3 tools/build_skill_bundle.py --output /outside/repo/nuclear-record-workflow
```

输出须为仓库外的新目录。核对手册、模板、工具、许可和相对链接；完整工作区命令仍使用仓库中的 `nr.py`。
