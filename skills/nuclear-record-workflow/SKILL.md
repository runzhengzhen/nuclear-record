---
name: nuclear-record-workflow
description: 核真录项目的助手接口：按当前稿与任务目标复用研究、分析写作、配色制图、批注审阅和交接方法，并调用通用工具。适用于核真录选题、图表修改、旧工程接续和可复用工作经验查询。
---

# 核真录项目 · 助手接口

本 Skill 接入完整核真录项目。项目同时有手册、规范、工具、选题模板与命令行；先辨认当前任务要完成哪一步，不自动重启历史研究。

源仓库的正文维护在根目录 handbook/、standards/，工具在 toolkit/。独立 Skill 分发包由同一份项目源生成，安装包内包含相应手册与核心工具。`nr.py` 的项目管理命令需要完整仓库。

## 按任务读取

- 首次使用、没有代码基础或希望由 Agent 带着做：[新手引导](../../handbook/getting-started-with-ai.md)。先问眼前的工作，每次只完成一步，能代办的操作在已有权限内代办，用结果帮助用户学会向 AI 提问和核对。

- 新选题、接续和范围判断：[项目生命周期](../../handbook/project-lifecycle.md)、[协作过程](../../handbook/collaboration-playbook.md)。
- 采集、核验、面板和编码：[研究方法](../../handbook/research-methods.md)、[数据与来源](../../handbook/data-and-evidence.md)；具体选题再读 [口径](../../handbook/topic-methods.md)。
- 接入旧工作簿或本地资料：[本地边界](../../handbook/research-materials.md)。
- 三级编码、六表协作简版、逐图及批注记录：[可填写结构与模板](../../handbook/coding-and-collaboration.md)。
- 写稿、批注和轻量协作：[写稿与审阅](../../handbook/writing-and-review.md)、[文字编辑](../../standards/editorial-style.md)。
- 正式图、字体、Logo 与配色：[视觉规范](../../standards/visual-standard.md)、[确认偏好](../../standards/approved-preferences.md)、[调色与布局](../../standards/color-and-layout.md)。
- 查找或选择以往色卡：[色卡库](../../standards/palette-library.md)，区分参考色卡、类别方案和数量色阶，不仅查询两组数量色阶。
- 不依赖 Adobe 的制图：[SVG 与代码制图](../../handbook/svg-and-code-charts.md)，可直接编写 SVG 或使用离线合成。
- Illustrator 或 MCP：[实际接口与预检](../../handbook/illustrator-and-mcp.md)。
- Photoshop 修图、合成、封面与 PSD：[Photoshop MCP](../../handbook/photoshop-and-mcp.md)，按需要配置集成，并区分标准 MCP 与包内执行器通道。
- 挑图、归档、交付与暂停：[版本与交接](../../handbook/versions-and-delivery.md)、[交付检查](../../handbook/delivery.md)、[接力模板](../../handbook/handoff-template.md)。
- 选择适用规则与实现：[规范选择](../../handbook/decision-history.md)、[方法案例](../../handbook/cases.md)、[代码入口](../../handbook/code-recipes.md)。
- 查聊天遗漏或恢复旧决定：[历史复查方法](../../handbook/history-recovery.md)，分别记录正文、附件和无法访问的来源。

## 实际执行

1. 当前输入、用户目标、合作者分工和停止条件决定范围。原件保留，新稿与输出另存；旧“完成／定稿”命名不是当前任务确认。
2. 事实与统计口径决定结论。缺失不补零，约数不变精确，关键词命中不当主题比例。分类改变后重算相关图表。
3. 正式图按适用母版、原矢量 Logo、成熟样图与已安装字体制作；可直接编写 SVG，不强制经过 Adobe；草图与正式图分开。缺品牌素材时不冒充正式成品。
4. 规则按适用图和版本选择；用户新要求优先。程序成功、计算核对、目视检查与用户确认分别记录。
5. 真实数据、来源台账、逐项决定、稿件、聊天和品牌资产留在公开仓库外；公开只放方法、通用代码、参数和虚构示例。

核心工具入口为项目 `toolkit/scripts/`，独立 Skill 包中为 `scripts/`。按脚本 `--help` 配置输入输出：

- [collect_sources.py](../../toolkit/scripts/collect_sources.py)：只获取用户指定来源，快照另存。
- [validate_dataset.py](../../toolkit/scripts/validate_dataset.py)：引用、缺失值与数值检查。
- [build_chart.py](../../toolkit/scripts/build_chart.py)：数量色阶 SVG 数据层草图。
- [preflight_chart_job.py](../../toolkit/scripts/preflight_chart_job.py)：导入／导出预检。
- [run_illustrator_jsx.sh](../../toolkit/scripts/run_illustrator_jsx.sh)：显式选择应用并执行 JSX。
- [photoshop_mcp.mjs](../../toolkit/scripts/photoshop_mcp.mjs)：Photoshop 标准 MCP、只读探测、包内执行器和可配置的分层合成；依赖安装及命令见 Photoshop 手册。
- [photoshop_patches.py](../../toolkit/scripts/photoshop_patches.py)：本地图像的供体纹理、镜像、羽化蒙版和 PNG 补片，供分层合成使用，不附真实照片或坐标。
- [layered_artwork.py](../../toolkit/scripts/layered_artwork.py)：离线分层栅格 PSD、保留文字的 SVG、预览与字体／图层清单；自备素材和合法字体，可选透明描边与阴影，细节见 Photoshop 手册。

- [inspect_illustrator.jsx](../../toolkit/scripts/inspect_illustrator.jsx)、[replace_illustrator_fonts.jsx](../../toolkit/scripts/replace_illustrator_fonts.jsx)：用现有 runner 检查 AI 混合字体、颜色与水印对象，或按明确字体映射另存副本；先读 Illustrator 手册。
- [contact_sheet.py](../../toolkit/scripts/contact_sheet.py)：按明确选图顺序输出总览与本地选图清单；不自动挑图，参数见版本交付手册。

仓库的 Illustrator 接口是 `osascript → Illustrator → ExtendScript`，MCP 接入时先发现工具、读取说明并核对连接版本。没有附已验证的 Illustrator MCP 服务器。不得关闭用户未保存文档；脚本通过后仍需核对字体、Logo、图例、比例和最终阅读尺寸。
