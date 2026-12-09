---
name: nuclear-record-workflow
description: 核真录数据新闻协作工作流：承接旧稿、选题研究、来源核验、分析写作、批注修订、配色排版与可编辑 Illustrator 制图。用于核真录项目、历史工作方法与代码复用、图表改稿和交付。
---

# 核真录数据新闻

将可追溯的证据转成可编辑、经复核的数据新闻。先辨认用户本轮要做采集、分析、制图还是改稿，不自动重启历史任务。

## 按任务读取

- 接手项目、推进大纲、判断本轮范围或收尾：读 [合作过程手册](references/collaboration-playbook.md)；交接可用 [记录模板](references/handoff-template.md)。
- 需要沿用以前的要求或判断哪版优先：读 [决定沿革](references/decision-history.md)，区分用户明确要求、历史实现和本轮未验证。
- 开始选题、采集或核数：读 [数据与证据](references/data-and-evidence.md)。
- 接入用户指定的本地数据或工作簿：读 [本地资料边界](references/research-materials.md)。
- 机场、文博、出版产业、A 股事实核查：再读 [选题口径](references/topic-methods.md) 对应段落。
- 制图、调色、排版：读 [视觉规范](references/visual-standard.md)、[定稿偏好](references/approved-preferences.md) 和 [Illustrator 与 MCP](references/illustrator-and-mcp.md)。
- 只改颜色或版式、复现数量色阶与居中紧凑版：再读 [调色与布局操作](references/color-and-layout.md)。
- 交付：读 [交付检查](references/delivery.md)。
- 写稿、核对人名机构及日期数字：读 [文字编辑规范](references/editorial-style.md)。
- 正文重构、Word 批注审阅、简版协作交付：读 [写稿与批注修订](references/writing-and-review.md)。
- 需要具体历史实现时：先读 [代码任务入口](references/code-recipes.md)，再按仓库 `docs/code-map.md` 找公开通用代码及输入输出。[源码依据](references/source-index.md) 说明边界；原项目整套脚本只留本地。

## 工作原则

1. 数据与来源决定能够声称什么；叙事决定需要什么图；正式规范和本图最新确认版本决定视觉。不能为了图好看修改事实。
2. 保留原件。新稿、派生表、AI 和预览另存，改稿先核对输入版本。历史“完成”“定稿”标签不等于本轮已核验。
3. 每个用于报道的数字可回查到来源 ID、原文件及页码/表格/网页段落。缺失不是零，约数不是精确值，关键词命中不是经过人工判定的主题。
4. 制图前检查数据、叙事目标、规范 AI、原始矢量 Logo、最接近的成熟样图。分析可以继续；缺少品牌资产时不得冒充已完成核真录正式图。公开仓库不附商业字体或未明确授权再分发的品牌母版。
5. 用户明确的新要求优先；历史偏好按适用图表复用，不把文博某张图的类别颜色或字号强加给所有选题。

6. 公开发布仅含方法、规范、通用代码和虚构示例。真实数据、工作簿导出、来源台账、逐项分类和稿件只留本地，不嵌入公开代码常量，也不加入 Git 历史或下载包。

## 可运行入口

以下路径相对于本 Skill 文件夹。Python 工具仅用标准库，要求 Python 3.10+。

```bash
python3 scripts/init_project.py /path/to/new-project
python3 scripts/collect_sources.py /path/to/sources-to-fetch.json --output /path/to/new-snapshot
python3 scripts/validate_dataset.py --observations /path/to/observations.csv --sources /path/to/sources.csv
python3 scripts/build_chart.py --data /path/to/chart-data.csv --output /path/to/chart.svg --title '图表标题' --source-note '资料来源及口径'
python3 scripts/preflight_chart_job.py --job /path/to/chart-job.json
ILLUSTRATOR_APP='/Applications/Adobe Illustrator 2022/Adobe Illustrator.app' scripts/run_illustrator_jsx.sh scripts/import_svg_to_ai.jsx /path/to/chart-job.json
python3 scripts/preflight_chart_job.py --job /path/to/chart-job.json --stage export
ILLUSTRATOR_APP='/Applications/Adobe Illustrator 2022/Adobe Illustrator.app' scripts/run_illustrator_jsx.sh scripts/export_ai_to_png.jsx /path/to/chart-job.json
```

SVG 生成器只负责数据层示范，不能替代母版排版与目视验收。检查字体、Logo、水印、比例尺、标签、图例、来源后，交付 AI + PNG + 制图数据 + 来源台账；按要求附 SVG 和修改记录。

本套历史实际制图接口是 `osascript → Illustrator → ExtendScript`。使用 MCP 时先检查可用工具、应用版本和连接状态，执行同样的验收门槛；不要称曾经评估过的 MCP 为已验证实现。
