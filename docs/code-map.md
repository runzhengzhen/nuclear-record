# 公开通用代码地图

仅保留无真实项目记录的核心工具、通用 OCR 和函数摘录。原研究工程里的整套代码含有项目数据、正文或逐项决定，已撤回本地；这里不再提供这些工程的全量源码或数据索引。

## 可直接配置使用的核心工具

路径位于 `skills/nuclear-record-workflow/scripts/`，Python 3.10+，仅标准库；AI 脚本另需 macOS 与指定 Illustrator、字体及自备母版。

| 工作 | 代码 | 输入 → 输出 | 关键限制 |
|---|---|---|---|
| 建项目 | [init_project.py](../skills/nuclear-record-workflow/scripts/init_project.py) | 新目录 → 项目骨架与表结构 | 已有输出拒绝覆盖 |
| 保留来源快照 | [collect_sources.py](../skills/nuclear-record-workflow/scripts/collect_sources.py) | URL 清单 JSON → 原字节快照与台账 | 联网操作；检查来源与使用范围 |
| 核验分析表 | [validate_dataset.py](../skills/nuclear-record-workflow/scripts/validate_dataset.py) | observations／sources CSV → 检查结果 | 空值非零，数值有限，来源引用可回查 |
| 数量色阶草图 | [build_chart.py](../skills/nuclear-record-workflow/scripts/build_chart.py) | chart-data CSV → SVG | 共同刻度、越域拒绝、虚构示例；不是完整品牌排版 |
| 制图作业预检 | [preflight_chart_job.py](../skills/nuclear-record-workflow/scripts/preflight_chart_job.py) | job JSON 与素材 → 预检结果 | 区分导入／导出阶段，拒绝输入输出别名和已有输出 |
| 启动 JSX | [run_illustrator_jsx.sh](../skills/nuclear-record-workflow/scripts/run_illustrator_jsx.sh) | JSX 路径与 job → AppleScript 调用 | 明确应用路径，不自选其他安装版本 |
| 组装可编辑 AI | [import_svg_to_ai.jsx](../skills/nuclear-record-workflow/scripts/import_svg_to_ai.jsx) | SVG、母版、命名 Logo 对象 → 新 AI | 只做素材拼装，仍须视觉调整；不改用户已打开输入 |
| 导出预览 | [export_ai_to_png.jsx](../skills/nuclear-record-workflow/scripts/export_ai_to_png.jsx) | AI 与 job → 新 PNG | 记录画板 pt 和像素；不覆盖 |
| 共用 Illustrator 检查 | [job_helpers.jsxinc](../skills/nuclear-record-workflow/scripts/job_helpers.jsxinc) | JSON、对象与应用状态 → 校验／辅助操作 | 受限 JSON 解析，未保存文档保护；不是 MCP 服务器 |

命令与模板见 [Skill](../skills/nuclear-record-workflow/SKILL.md)。不因需要一个工具就安装所有历史依赖。

## 历史通用实现

| 文件 | 输入 → 输出 | 环境与限制 |
|---|---|---|
| [ocr_pdf.swift](../research-code/publishing/ocr_pdf.swift) | 用户本地 source／output 任务 JSON → 每页 OCR JSON | macOS Vision／PDFKit／AppKit；只读原 PDF，结果另存；不含真实输入或识别结果 |
| [ocr_long_panel_tables.swift](../research-code/publishing/ocr_long_panel_tables.swift) | 用户本地图像任务 JSON → 带位置和置信度的 OCR JSON | macOS Vision；跳过已有输出；状态仍为未逐项人工核验 |
| [color_helpers_excerpt.py](../research-code/chart-helpers/color_helpers_excerpt.py) | HEX 颜色 → RGB、相对亮度 | 原历史纯函数摘录，无路径、记录或自动写出 |
| [revision_helpers_excerpt.py](../research-code/document-review/revision_helpers_excerpt.py) | 调用者提供的纯文本 XML 段落、新文本与修订状态 → 内存修订标记 | lxml；不含稿件、原批注或 DOCX 文件；段内链接、图片、域和已有修订需要独立适配 |

Word 摘录的调用者负责唯一 ID、时间、打包另存、批注重锚定、媒体和关系、接受／拒绝修订与渲染。详见 [写稿与审阅](../skills/nuclear-record-workflow/references/writing-and-review.md)。

静态函数索引见 [code-index.json](code-index.json)，保留源码及摘录的哈希见 [source-catalog.json](source-catalog.json)。索引只解析代码，不执行旧研究。依赖列表不是完整安装清单，搜索提示不证明没有副作用。
