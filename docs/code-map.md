# 公开通用代码地图

仅保留无真实项目记录的核心工具、通用 OCR 和函数摘录。原研究工程里的整套代码含有项目数据、正文或逐项决定，已撤回本地；这里不再提供这些工程的全量源码或数据索引。

## 项目工作区与接续

`python3 nr.py` 是统一命令入口。`nuclear_record/workspace.py` 提供独立本地工作区、只读状态、另存接力记录与交付哈希清单。仅用标准库，拒绝在公开仓库内创建真实选题，拒绝覆盖已有目录和清单，交付／接力写出不得通过符号链接逃出工作区。模板位于 `templates/`，不含真实数据。

## 可直接配置使用的核心工具

路径位于 `toolkit/scripts/`，Python 3.10+，仅标准库；AI 脚本另需 macOS 与指定 Illustrator、字体及自备母版。

| 工作 | 代码 | 输入 → 输出 | 关键限制 |
|---|---|---|---|
| 建项目 | [init_project.py](../toolkit/scripts/init_project.py) | 新目录 → 项目骨架与表结构 | 已有输出拒绝覆盖 |
| 保留来源快照 | [collect_sources.py](../toolkit/scripts/collect_sources.py) | URL 清单 JSON → 原字节快照与台账 | 联网操作；检查来源与使用范围 |
| 核验分析表 | [validate_dataset.py](../toolkit/scripts/validate_dataset.py) | observations／sources CSV → 检查结果 | 空值非零，数值有限，来源引用可回查 |
| 数量色阶草图 | [build_chart.py](../toolkit/scripts/build_chart.py) | chart-data CSV → SVG | 共同刻度、越域拒绝、虚构示例；不是完整品牌排版 |
| 制图作业预检 | [preflight_chart_job.py](../toolkit/scripts/preflight_chart_job.py) | job JSON 与素材 → 预检结果 | 区分导入／导出阶段，拒绝输入输出别名和已有输出 |
| 启动 JSX | [run_illustrator_jsx.sh](../toolkit/scripts/run_illustrator_jsx.sh) | JSX 路径与 job → AppleScript 调用 | 明确应用路径，不自选其他安装版本 |
| 组装可编辑 AI | [import_svg_to_ai.jsx](../toolkit/scripts/import_svg_to_ai.jsx) | SVG、母版、命名 Logo 对象 → 新 AI | 只做素材拼装，仍须视觉调整；不改用户已打开输入 |
| 导出预览 | [export_ai_to_png.jsx](../toolkit/scripts/export_ai_to_png.jsx) | AI 与 job → 新 PNG | 记录画板 pt 和像素；不覆盖 |
| 共用 Illustrator 检查 | [job_helpers.jsxinc](../toolkit/scripts/job_helpers.jsxinc) | JSON、对象与应用状态 → 校验／辅助操作 | 受限 JSON 解析，未保存文档保护；不是 MCP 服务器 |

项目命令和模板见 [命令行](cli.md)，Skill 仅作为可选助手接口。不因需要一个工具就安装所有历史依赖。

## 历史通用实现

| 文件 | 输入 → 输出 | 环境与限制 |
|---|---|---|
| [ocr_pdf.swift](../toolkit/history/publishing/ocr_pdf.swift) | 用户本地 source／output 任务 JSON → 每页 OCR JSON | macOS Vision／PDFKit／AppKit；只读原 PDF，结果另存；不含真实输入或识别结果 |
| [ocr_long_panel_tables.swift](../toolkit/history/publishing/ocr_long_panel_tables.swift) | 用户本地图像任务 JSON → 带位置和置信度的 OCR JSON | macOS Vision；跳过已有输出；状态仍为未逐项人工核验 |
| [color_helpers_excerpt.py](../toolkit/history/chart-helpers/color_helpers_excerpt.py) | HEX 颜色 → RGB、相对亮度 | 原历史纯函数摘录，无路径、记录或自动写出 |
| [layout_helpers_excerpt.jsxinc](../toolkit/history/chart-helpers/layout_helpers_excerpt.jsxinc) | Illustrator 对象集合 → 文字／样式／条宽签名与位置辅助 | 原历史函数摘录，不打开文档或读写文件；只检查部分不变量，仍需视觉验收 |
| [branding_helpers_excerpt.jsxinc](../toolkit/history/chart-helpers/branding_helpers_excerpt.jsxinc) | 已有文本对象、目标锚点 → 原文本移动 | 从历史图表对齐实现提取；只转曲临时副本以测字形，保留原文字可编辑；须在工作副本中调用，不自动打开文档或输出 |
| [revision_helpers_excerpt.py](../toolkit/history/document-review/revision_helpers_excerpt.py) | 调用者提供的纯文本 XML 段落、新文本与修订状态 → 内存修订标记 | lxml；不含稿件、原批注或 DOCX 文件；段内链接、图片、域和已有修订需要独立适配 |

Word 摘录的调用者负责唯一 ID、时间、打包另存、批注重锚定、媒体和关系、接受／拒绝修订与渲染。详见 [写稿与审阅](../handbook/writing-and-review.md)。

静态函数索引见 [code-index.json](code-index.json)，保留源码及摘录的哈希见 [source-catalog.json](source-catalog.json)。索引只解析代码，不执行旧研究。依赖列表不是完整安装清单，搜索提示不证明没有副作用。
