# 检查方法与兼容范围

不同检查回答不同问题：自动测试检查程序行为，数据复核检查事实与口径，应用内预览检查实际版式，编辑审阅确认交付内容。它们不能互相替代。

## 维护者检查

在仓库根目录运行：

```bash
python3 -m unittest discover -s tests -v
node tests/test_illustrator_helpers.cjs
node --test tests/test_photoshop_bridge.mjs
zsh -n toolkit/scripts/run_illustrator_jsx.sh
python3 tools/verify_public_files.py
python3 tools/check_privacy.py
python3 nr.py doctor
```

Python 使用 3.10+。Pillow 和 lxml 用于对应图像与 Word 功能，缺少可选依赖时留意测试是否跳过。Node.js 使用 18+。`doctor` 检查环境，不自动安装依赖。

测试包括数据与来源引用、数量色阶边界、工作区及输出保护、Skill 打包、受限 Word 修订、图层与透明度，以及 Illustrator／Photoshop 接口的虚构对象行为。具体用例以 `tests/` 为准，不把测试数量写成长期兼容保证。

新增公开文件要更新 `docs/public-files.json`。检查本地链接、JSON 和示例命令；公开扫描后仍需人工阅读正文与图片。扫描只覆盖当前目录，不代表旧提交或外部副本已经处理。

## 制图路线与运行条件

| 路线 | 运行条件 | 还需检查 |
|---|---|---|
| CSV → SVG 数据层 | Python 3.10+，标准库 | 输入仅支持两类、1–5 整数；不自动带 Logo 与水印 |
| Agent 直接写 SVG | 浏览器或 SVG 编辑器 | 实际字体、图形比例、品牌素材与导出 |
| 离线 PSD／SVG 合成 | Python 与 Pillow | SVG 含位图；PSD 文字为栅格层；应用内打开与颜色管理 |
| Illustrator JSX | macOS、指定 Illustrator、合法字体及素材 | 不同安装版本须实测；对象模拟测试不代表软件兼容验收 |
| Photoshop 桥接 | Node.js 18+、配置及第三方依赖；原生执行器需 macOS Photoshop | 标准 MCP 与包内执行器分别诊断；任一通道成功不代表另一通道可用 |
| Swift OCR | macOS 的 Vision／PDFKit／AppKit | 逐页核对识别值、表头、单位与脚注 |
| Word 修订辅助函数 | Python 与 lxml、自行适配 DOCX | 限纯文本段落；媒体、链接、批注关系及整稿渲染另外检查 |

仓库不提供跨操作系统、跨应用版本的完整兼容承诺。应用超时后先检查文档与输出，防止重复执行修改。

## Skill 分发检查

```bash
python3 tools/build_skill_bundle.py --output /outside/repo/nuclear-record-workflow
```

输出必须是仓库外的新目录。检查包内手册、工具、模板和许可是否与源仓库一致，以及相对链接能否打开。完整选题工作区命令使用仓库根目录 `nr.py`。
