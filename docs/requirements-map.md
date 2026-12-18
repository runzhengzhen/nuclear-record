# 功能与资源索引

按工作需要查找方法、可填写模板和工具。模板提供记录结构，具体事实与审核结论由参与者核实。

| 工作 | 方法与规范 | 可用资源 |
|---|---|---|
| 开始一个选题 | [新手引导](../handbook/getting-started-with-ai.md)、[生命周期](../handbook/project-lifecycle.md) | `nr.py new/status/handoff`、[选题简报](../templates/brief.md) |
| 收集与核对来源 | [资料与来源](../handbook/data-and-evidence.md) | [来源台账](../templates/source-ledger.csv)、`collect_sources.py` |
| 检查数据与可比性 | [研究方法](../handbook/research-methods.md)、[选题口径](../handbook/topic-methods.md) | `validate_dataset.py`、[面板缺口表](../templates/panel-coverage.csv) |
| 分类与多人编码 | [编码与六表结构](../handbook/coding-and-collaboration.md) | [代码本](../toolkit/assets/historical-three-level-codebook.json)、[九类定义](../toolkit/assets/exhibition-theme-definitions.json)、[逐项编码表](../templates/project-coding.csv) |
| 组织大纲与改稿 | [写稿与审阅](../handbook/writing-and-review.md)、[文字规范](../standards/editorial-style.md) | [报道规划](../templates/story-plan.md)、[批注记录](../templates/comment-resolution.csv) |
| 直接写 SVG 或运行示例 | [SVG 与代码制图](../handbook/svg-and-code-charts.md) | `nr.py chart`、[示例数据](../toolkit/assets/chart-data.example.csv) |
| 字体、Logo、水印与配色 | [视觉规范](../standards/visual-standard.md)、[色卡库](../standards/palette-library.md) | [版式参数](../toolkit/assets/design-profiles.json)、[逐图审阅表](../templates/chart-review.md) |
| Illustrator 编辑与检查 | [Illustrator 手册](../handbook/illustrator-and-mcp.md) | 导入／导出、对象检查、字体映射脚本 |
| 离线合成与 Photoshop | [SVG 与代码制图](../handbook/svg-and-code-charts.md)、[Photoshop 手册](../handbook/photoshop-and-mcp.md) | `layered_artwork.py`、`photoshop_mcp.mjs`、`photoshop_patches.py` |
| 交付、版本与接续 | [交付检查](../handbook/delivery.md)、[版本管理](../handbook/versions-and-delivery.md) | `nr.py delivery`、[交接模板](../handbook/handoff-template.md) |
| 共同维护项目 | [贡献说明](../CONTRIBUTING.md)、[源码复用](reuse-review.md) | Fork、分支、PR、[验证方法](verification.md) |

全部脚本的输入、输出与运行条件见[代码地图](code-map.md)。
