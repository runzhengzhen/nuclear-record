# 通用源码复用与来源记录

公开代码只保留通用方法。原始工程路径、私人来源文件哈希、真实正文与数据、逐项工作台账保留在本地。公开文件本身的哈希仍可用于版本校验。

## 已提供的工具

| 原有做法 | 公开去向 | 保留的限制 |
|---|---|---|
| 检查 AI、混合字体、颜色、Logo／水印对象 | [inspect_illustrator.jsx](../toolkit/scripts/inspect_illustrator.jsx)、[配置](../toolkit/assets/illustrator-inspect.example.json) | 只输出对象清单，不能自动认定品牌合规；实际报告含作品文字，留本地 |
| 核实字体后另存修复副本 | [replace_illustrator_fonts.jsx](../toolkit/scripts/replace_illustrator_fonts.jsx)、[映射配置](../toolkit/assets/illustrator-font-map.example.json) | 按实际 PostScript 名称逐字替换；未映射字体保留，版式变化需复核 |
| 多张图的总览、顺序、标签与选图理由 | [contact_sheet.py](../toolkit/scripts/contact_sheet.py)、[配置](../toolkit/assets/contact-sheet.example.json) | 按明确输入生成总览及本地清单，不自动挑图，不运行旧打包／复制／压缩流程 |
| 原模板预检、导入、导出及 runner | [代码地图](code-map.md)、[来源哈希](source-catalog.json) | 本轮对照确认现行实现已覆盖，不拿旧版覆盖新保护 |

本轮 Illustrator 新代码只通过虚构应用对象测试，没有启动 Illustrator 做实机验收；图集工具以虚构图片执行像素与文件保护检查。旧 Photoshop 与离线 PSD 代码的既有检查范围见 [Photoshop 手册](../handbook/photoshop-and-mcp.md)，不因本轮通过代码测试而扩大应用验收结论。

## 怎样登记后续复用

使用 [去向空表](../templates/reuse-review.csv)。一个源文件有多个方法时分多行填写：源 ID、哈希、读取状态、处置、具体方法、仓库去向、本地剩余部分、原因、验证结果。真实文件路径只写本地台账。

`read_state` 区分仅枚举、结构解析、完整源码审阅、逐行对照及先前审阅哈希匹配。`decision` 区分待审阅、部分提取、原已覆盖、仅记方法、明确保留本地、被后续实现替代。只读过一个函数，不能标整份源码已审阅；匹配哈希只能确认与那一版证据一致。

提取或原已覆盖必须指向实际存在的代码、规范或模板；部分提取写清哪些仍留在原工程。公开代码变化后更新代码索引、公开文件哈希、白名单和同源分发包；私人来源哈希只更新在本地台账中。原件变化后旧哈希标待复核。以确认的新增方法和明确缺口报告进度，不再用“没有遗漏”代替去向核对。
