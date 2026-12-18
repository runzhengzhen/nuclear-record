# 当前项目的验证范围

本版以完整核真录项目组织：根目录命令行、工作手册、规范、工具、空白模板和可选 Skill 接口。真实数据和原件在仓库外。

已完成：

- 19 项 Python 行为测试：原有十项数据／图表／作业检查、一项 Word 纯文本修订恢复、五项本地工作区、交付保护和 Skill 打包，以及三项 Photoshop 补片像素／透明度／原件保护测试。当前环境有 lxml 和 Pillow，没有跳过。六表 CSV 只有 schema 表头；独立 Skill 携带同源模板、Photoshop 代码与依赖清单且拒绝覆盖已有包。Pillow 为可选功能依赖，缺失时只跳过该组三项。
- Node 检查：维护版 JSON 门槛、文档状态、画板和矢量 Logo 边界；历史布局摘录对纯移动不误报、对文字和条宽误改能报差异。没有运行 Illustrator。
- 命令行虚构流程：在仓库外新建选题、查看状态、生成 SVG 草图、生成交付哈希清单、另存接力记录；真实原件未参与。
- Shell runner 语法、源 Skill 及生成独立包的格式、项目与分发手册相对链接检查。
- 公开文件白名单及 SHA-256、保留源码哈希、Python 语法和本机路径／常见凭据模式检查；打包仅从公开清单取文件。
- 配色专项补查：22 条色卡记录逐项核对原图标注或历史源码常量，区分 RGB／CMYK、参考／指定／历史状态。色块图由公开参数重绘，未加入原参考图片、真实图表或聊天；项目与 Skill 包的色卡链接均已检查。
- 字体／水印专项：读取原字体名称表与 AI 的 PDF 兼容内容，目视检查规范、数量与比例样图的渲染预览，并回查历史原生对象审计和代码；没有新启动 Illustrator。新增可编辑文字对齐摘录使用虚构对象验证三种锚点、原文本保留及临时副本清理，不据此宣称已做应用内验收。
- 要求去向复查：回查原编辑手册表格正文，静态提取历史编码定义并核对保存的层级输出；检查三级表与 JSON 一致、六表字段无缺列、项目与 Skill 包相对链接可解析。真实编码、协作工作簿、批注稿与图表未重新生成。
- Photoshop 代码归并：9 项 Node 行为检查覆盖 MCP 发现分页、失败清理、依赖和进程超时、原生通道选择、作业路径与输出保护，以及无 JSON 的虚构 Photoshop 对象中合成／内容识别填充。修正实测发现的 Photoshop 2021 无原生 JSON 问题后，新桥的只读原生探测返回 Photoshop 22.4.2 版本信息。补片使用虚构小图核对像素、透明区和原字节。

状态和限制：

- Photoshop 实测范围：包内 `MacOSExecutor` 的只读探测成功，未在真实照片上执行新编辑，也未做新 PSD 成品的应用内验收。标准 MCP 工具枚举的依赖加载在本机没有完成，已中断测试；因此标准客户端只报告离线协议／行为测试通过，不宣称实机 stdio 服务连接成功。CLI 增加独立工作进程和父进程时限，阻塞时只结束本次 Node／stdio 服务进程组，不杀死 Photoshop，不自动重试。

- `status` 只读用户维护的状态，不自动确认阶段。接力记录不改变用户确认状态，交付哈希只证明字节对应。
- 没有重跑旧研究、全量采集或真实面板计算，没有重新渲染旧 Word、运行 Swift OCR、操作 Illustrator 或验证 MCP。
- 字体、Logo、母版和真实数据由使用者提供；SVG 生成只完成数据层草图。
- 原研究工程整套脚本含真实项目内容，留本地；仅通用函数和不含数据的 OCR 实现进入本项目。

```bash
python3 -m unittest discover -s tests -v
node tests/test_illustrator_helpers.cjs
node --test tests/test_photoshop_bridge.mjs
zsh -n toolkit/scripts/run_illustrator_jsx.sh
python3 tools/verify_public_files.py
python3 tools/check_privacy.py
python3 nr.py doctor
```

Skill 独立包由 `tools/build_skill_bundle.py --output /outside/repo/nuclear-record-workflow` 生成。包内脚本与规范来自同一份项目源；完整工作区命令仍使用项目根目录 `nr.py`。
