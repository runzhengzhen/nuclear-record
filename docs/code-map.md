# 工具与运行条件

先选当前要做的工作，再配置对应工具。除另有说明，Python 工具需要 **Python 3.10+**；输出使用新路径，原件保留。

## 核心工具

| 工作 | 入口 | 输入与输出 | 环境 |
|---|---|---|---|
| 建立选题、查看状态、交接与交付清单 | [nr.py](../nr.py) | 独立工作区、记录与哈希清单 | Python 标准库 |
| 保存来源快照 | [collect_sources.py](../toolkit/scripts/collect_sources.py) | URL 清单 → 响应原字节与台账 | Python 标准库、网络 |
| 数据检查 | [validate_dataset.py](../toolkit/scripts/validate_dataset.py) | 观察表与来源表 → 引用、缺失与数值问题 | Python 标准库 |
| 两组数量图 | [build_chart.py](../toolkit/scripts/build_chart.py) | CSV → SVG 数据层 | Python 标准库；限两组、1–5 整数 |
| 图片与文字离线合成 | [layered_artwork.py](../toolkit/scripts/layered_artwork.py) | 图片、文字与字体 → SVG、PSD、PNG、预览与清单 | Python + Pillow |
| 多图总览 | [contact_sheet.py](../toolkit/scripts/contact_sheet.py) | 指定图片、顺序和标签 → 总览与选图清单 | Python + Pillow |
| PDF／图片 OCR | [ocr_pdf.swift](../toolkit/scripts/ocr_pdf.swift) · [ocr_long_panel_tables.swift](../toolkit/scripts/ocr_long_panel_tables.swift) | 本地任务 JSON → 逐页文本、位置和置信度 | macOS Vision／PDFKit／AppKit |

[命令行用法](cli.md) · [SVG 制图](../handbook/svg-and-code-charts.md) · [检查方法](verification.md)

## 离线合成参数

复制[作业示例](../toolkit/assets/layered-artwork.example.json)，图片和字体路径相对该 JSON 解析。画布最多 1600 万像素，图片层与画布等大；缩放、定位和裁切在输入素材阶段完成。

`layers` 从下到上排列，接受单帧 PNG／JPEG。可选 `sticker` 为透明素材加描边与阴影。`texts` 在图片上方，填写文字、`x/y`、字号、字体路径、字体族与颜色；不自动换行。PNG 是合成预览；SVG 保留文字并嵌入位图；PSD 是 RGB/8 栅格图层，文字已栅格化。无内嵌字体、ICC 或自动 CMYK 转换。

输出目录必须不存在，父目录已创建。失败后检查已写文件，换新路径重试。多文件输出不保证同时完成。

图集工具使用[配置示例](../toolkit/assets/contact-sheet.example.json)，保持图片比例、不放大、不自动选图；标签放不下时停止。输出 `overview.png` 与 `selection.json`，理由只写清单。

## 可选 Adobe 接口

| 工作 | 工具 | 说明 |
|---|---|---|
| Illustrator 作业预检 | [preflight_chart_job.py](../toolkit/scripts/preflight_chart_job.py) | 检查输入、字体、品牌素材与新输出路径 |
| JSX 运行、SVG 导入与 PNG 导出 | [runner](../toolkit/scripts/run_illustrator_jsx.sh) · [导入](../toolkit/scripts/import_svg_to_ai.jsx) · [导出](../toolkit/scripts/export_ai_to_png.jsx) | macOS，显式指定 Illustrator；导入后仍需调整版式 |
| 对象和字体检查、另存字体替换版 | [检查](../toolkit/scripts/inspect_illustrator.jsx) · [字体映射](../toolkit/scripts/replace_illustrator_fonts.jsx) | 逐字符检查实际字体；不改原件 |
| Photoshop MCP／包内执行器 | [photoshop_mcp.mjs](../toolkit/scripts/photoshop_mcp.mjs) | Node.js 18+；两种通道分别诊断，原生通道需 macOS Photoshop |
| 应用内图层合成 | [photoshop_compose.jsx](../toolkit/scripts/photoshop_compose.jsx) | 复制底图，叠加图层，可选内容识别填充，另存 PSD／PNG |
| 供体纹理补片 | [photoshop_patches.py](../toolkit/scripts/photoshop_patches.py) | Pillow；裁切、镜像、蒙版和羽化，输出透明 PNG |

安装与命令见[Illustrator](../handbook/illustrator-and-mcp.md)和[Photoshop](../handbook/photoshop-and-mcp.md)。商业应用、第三方依赖、字体与品牌母版不随仓库分发。工具运行成功不代表事实或视觉检查完成。

## 可复用辅助函数

| 工具 | 用途与边界 |
|---|---|
| [颜色与亮度](../toolkit/helpers/chart-helpers/color_helpers_excerpt.py) | HEX → RGB、相对亮度；纯 Python 函数，无文件读写 |
| [布局对象检查](../toolkit/helpers/chart-helpers/layout_helpers_excerpt.jsxinc) | 比较文字、样式、条宽及辅助定位；可发现部分误改，不代替视觉检查 |
| [可编辑文字对齐](../toolkit/helpers/chart-helpers/branding_helpers_excerpt.jsxinc) | 用临时转曲副本量取边界，移动原文字，保留可编辑性 |
| [Word 修订](../toolkit/helpers/document-review/revision_helpers_excerpt.py) | 构造纯文本段落的修订标记；需要 `lxml` 与 DOCX 适配，见[限制与检查](../handbook/writing-and-review.md#用代码处理-word-修订) |

函数片段由调用者提供输入和上下文，不会自动扫描材料或改写文件。安装独立 Skill 包时，辅助代码一同保留。

完整函数清单见[代码索引](code-index.json)，公开源码指纹见[源码清单](source-catalog.json)。维护和复用方法见[源码复用说明](reuse-review.md)，公开范围见[发布边界](publication-scope.md)。
