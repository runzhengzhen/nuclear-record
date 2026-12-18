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
| AI 对象清单 | [inspect_illustrator.jsx](../toolkit/scripts/inspect_illustrator.jsx) | AI ＋新报告路径 → 本地 JSON | 混合字体逐字检查，组及祖先透明度只记属性；不自动认定品牌正确 |
| 字体映射副本 | [replace_illustrator_fonts.jsx](../toolkit/scripts/replace_illustrator_fonts.jsx) | AI ＋明确字体映射 → 新 AI | 不改原件，不合并标题／正文字体；字体和版式需复核 |
| 图集总览 | [contact_sheet.py](../toolkit/scripts/contact_sheet.py) | 明确预览、标签、字体和理由 → 总览 PNG／本地清单 | Pillow 可选依赖；保持比例、不自动挑图、不覆盖 |
| 共用 Illustrator 检查 | [job_helpers.jsxinc](../toolkit/scripts/job_helpers.jsxinc) | JSON、对象与应用状态 → 校验／辅助操作 | 受限 JSON 解析，未保存文档保护；不是 MCP 服务器 |

项目命令和模板见 [命令行](cli.md)，Skill 仅作为可选助手接口。不因需要一个工具就安装所有历史依赖。

## Photoshop MCP 与分层合成

从当天实际本机接入代码整理而来，安装及调用见 [Photoshop 手册](../handbook/photoshop-and-mcp.md)。Node.js 18+，包内原生通道需 macOS Photoshop；原应用和第三方包不随项目分发。

| 代码／资源 | 输入 → 输出 | 关键限制 |
|---|---|---|
| [photoshop_mcp.mjs](../toolkit/scripts/photoshop_mcp.mjs) | 本地配置＋命令／请求／JSX → 带实际通道的 JSON | doctor 不启动应用；MCP 先发现工具，失败关闭连接；原生执行器不冒充标准 MCP，不自动重试 |
| [photoshop_probe.jsx](../toolkit/scripts/photoshop_probe.jsx) | Photoshop 应用 → 版本与文档数 | 只读，不新建、保存或关闭文档 |
| [photoshop_compose.jsx](../toolkit/scripts/photoshop_compose.jsx) | 本地底图、叠加图层、可选裁切 → 新 PSD 与 PNG | 通过 compose 命令注入已预检作业；复制底图，不覆盖，保留用户已有文档；不自动抠图或重建姿态 |
| [photoshop_patches.py](../toolkit/scripts/photoshop_patches.py) | 自有图像、供体区域、目标区域、蒙版、镜像与羽化 → 透明 PNG 补片及预览 | Pillow 可选依赖；原件只读、不覆盖输出；真实坐标不内置 |
| [layered_artwork.py](../toolkit/scripts/layered_artwork.py) | 同尺寸 PNG／JPEG 图层、本地字体和文字参数 → PSD、SVG、PNG、缩略图与清单 | 离线 Pillow；PSD 是栅格图层，SVG 保留文字；不附字体、不内嵌 ICC；应用内验收另做 |
| [离线作业结构](../toolkit/assets/layered-artwork.example.json) | 虚构画布、层名与字体占位 → 本地作业 | 自备合法素材，文字在全部图层上方；不固化其他作品配色 |
| [配置](../toolkit/assets/photoshop-config.example.json)、[调用](../toolkit/assets/photoshop-ping.example.json)、[合成作业](../toolkit/assets/photoshop-compose.example.json) | 空泛用结构与虚构文件名 | 全部真实素材与路径在本地配置 |
| [运行依赖清单](../toolkit/assets/photoshop-runtime/package.json)、[锁文件](../toolkit/assets/photoshop-runtime/package-lock.json) | 复制到本地运行目录后 npm ci | 固定当天 photoshop-mcp 1.7.38 及依赖树；安装会联网，无捆绑 node_modules |

内容识别填充与补片示例分别见 [填充作业](../toolkit/assets/photoshop-fill.example.json)、[纹理补片作业](../toolkit/assets/photoshop-patches.example.json)；填充与叠加在独立工作副本上执行，图像含义与结果需目视核对。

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

静态函数索引见 [code-index.json](code-index.json)，公开源码及摘录的哈希见 [source-catalog.json](source-catalog.json)，私人来源指纹只在本地保存。索引只解析代码，不执行旧研究。依赖列表不是完整安装清单，搜索提示不证明没有副作用。
