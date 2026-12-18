---
name: nuclear-record-workflow
description: 核真录的 AI 助手接口。用于查证、资料整理、数据分析、写稿审阅、SVG 制图、Adobe 编辑及协作交付。
---

# 核真录

从用户的当前稿与目标开始。第一次使用或不熟悉技术时，按[新手引导](../../handbook/getting-started-with-ai.md)每次带着完成一步，能代办的操作在已有权限内完成。

## 按任务读取

| 任务 | 说明 |
|---|---|
| 查证、采集、数据分析 | [资料与分析](../../handbook/research-methods.md) · [来源与数据](../../handbook/data-and-evidence.md) · [选题口径](../../handbook/topic-methods.md) |
| 编码、面板与协作表 | [编码与协作结构](../../handbook/coding-and-collaboration.md) |
| 写稿、改稿、批注 | [写作与审阅](../../handbook/writing-and-review.md) · [文字规范](../../standards/editorial-style.md) |
| 直接画 SVG、离线合成 | [SVG 与离线制图](../../handbook/svg-and-code-charts.md) |
| 字体、配色、Logo、水印 | [视觉规范](../../standards/visual-standard.md) · [色卡](../../standards/palette-library.md) · [配色与布局](../../standards/color-and-layout.md) |
| Adobe 编辑 | [Illustrator](../../handbook/illustrator-and-mcp.md) · [Photoshop](../../handbook/photoshop-and-mcp.md) |
| 版本、多人协作与交付 | [协作与交付](../../handbook/collaboration-playbook.md) · [交付检查](../../handbook/delivery.md) · [交接模板](../../handbook/handoff-template.md) |

## 执行原则

保留原件，修改另存版本。查证回到原始来源，缺失不补零，分类改变后重算有关图表。SVG 可以直接交付，不强制经过 Adobe；正式图使用合法字体与原版品牌素材。

真实数据、私人信源、稿件和品牌母版放在独立工作区，公共示例标明虚构。计算检查、视觉审阅和最终确认分别记录，不自动发送邮件或消息。

核心工具在仓库 `toolkit/scripts/`，独立 Skill 包内为 `scripts/`，按各脚本 `--help` 使用。完整工作区命令 `nr.py` 需要完整仓库。所有手册与工具同源维护，不复制第二套规范。
