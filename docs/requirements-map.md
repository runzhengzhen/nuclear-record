# 历史要求在项目中的去向

更新于 2026-12-09。按可复用要求分组，区分“已有说明”和“本轮补成资源”；不是按关键词命中就判断整理完成。状态只说明项目现在提供了什么，不代表真实项目已重新制作、应用内验收或用户确认。

本轮继续审阅既有历史复查提取的候选请求，沿要求回查现存源码、定义文件和原编辑手册；不重复全库扫描、不恢复已删除记录。原聊天、本机路径、私聊、逐项目数据和个人资料不放入此表。覆盖范围与仍有缺口见 [历史复查](history-review.md)。

| 历史要求／适用范围 | 现在可回查的位置 | 本轮状态与限制 |
|---|---|---|
| 是核真录项目，Skill 只是助手入口 | [项目说明](project.md)、[README](../README.md) | 原已覆盖；保留手册、工具、模板、CLI 与接口 |
| 先熟悉当前稿，分清同事负责部分 | [选题与接续](../handbook/project-lifecycle.md)、[协作方法](../handbook/collaboration-playbook.md) | 原已覆盖；不从旧任务自动扩大范围 |
| 先建数据结构，再采集与补缺 | [资料与分析](../handbook/research-methods.md)、[来源与数据](../handbook/data-and-evidence.md) | 原已覆盖；本轮没有真实采集 |
| 项目、活动、机构、遗址、来源及版本分开 | [六表结构](../toolkit/assets/collaboration-workbook-schema.json) | 本轮补齐全部列名、粒度和检查项 |
| 协作简版必须六张表，而非笼统“精简数据” | [六表使用方法](../handbook/coding-and-collaboration.md) | 本轮接入新工作区，生成仅表头 CSV；未转换真实 XLSX |
| 原表只读、简版另存、不重采、不删项目 | [schema 保留规则](../toolkit/assets/collaboration-workbook-schema.json)、[工作区实现](../nuclear_record/workspace.py) | 规则原有，本轮补结构；不修改既有工作区 |
| 合并年度、多地点、跨年同遗址、评选时与后续版本 | [协作结构](../handbook/coding-and-collaboration.md)、[口径](../handbook/topic-methods.md) | 规则原有，本轮加入 schema；不是自动清洗器 |
| 缺失不补零、约数及局部数不冒充精确整展值 | [数据与来源](../handbook/data-and-evidence.md)、[六表规则](../toolkit/assets/collaboration-workbook-schema.json) | 原已覆盖并在新结构中明确 |
| 交简版要能回查来源、字段含义与行数 | [六表检查项](../toolkit/assets/collaboration-workbook-schema.json) | 本轮补明确检查项；按当前源表核对，不固定历史行数 |
| 不能只分析数量，还要主题、历时、地域与比较 | [研究方法](../handbook/research-methods.md)、[报道规划模板](../templates/story-plan.md) | 原已覆盖；具体选题数据与结果留本地 |
| 编码先试做，说明多类、待核及判断理由 | [编码方法](../handbook/research-methods.md)、[逐项目空表](../templates/project-coding.csv) | 原有方法，本轮补可填写记录 |
| 12 开放码、6 二阶主题、4 聚合维度要做成易读层级 | [层级表](../handbook/coding-and-collaboration.md)、[完整定义](../toolkit/assets/historical-three-level-codebook.json) | 本轮补全；核对保存输出并注明旧规则两处父级不一致 |
| 所有项目逐条映射，并说明两套数据来源 | [逐项目编码空表](../templates/project-coding.csv)、[来源台账空表](../templates/source-ledger.csv) | 本轮补映射结构；实际项目、判断、来源明细不公开 |
| 不把旧关键词脚本当人工编码，不自动恢复外部模型调用 | [编码限制](../handbook/coding-and-collaboration.md)、[协作方法](../handbook/collaboration-playbook.md) | 补记兜底与因果拼接问题；只提取定义和层级 |
| 后来的九类需要定义及包括范围，减少“综合其他” | [九类定义](../toolkit/assets/exhibition-theme-definitions.json)、[选题口径](../handbook/topic-methods.md) | 前轮已补；是另一方案，重分类须重算 |
| 词频不替代主题分析，分类变化要更新关联图表 | [研究方法](../handbook/research-methods.md)、[口径](../handbook/topic-methods.md) | 原已覆盖；不公开旧项目逐项标签 |
| 长时段面板要连续，横向比较统一对象、单位与分母 | [面板登记空表](../templates/panel-coverage.csv)、[使用说明](../handbook/coding-and-collaboration.md) | 本轮补年份、断点、来源版本与可比性记录 |
| 尽量利用有关联的面板，每节说明数据、图与结论 | [报道规划](../templates/story-plan.md)、[研究方法](../handbook/research-methods.md) | 原已覆盖；不为凑图强用无关数据 |
| 数据草图与核真录正式图分开 | [Illustrator 流程](../handbook/illustrator-and-mcp.md)、[逐图模板](../templates/chart-review.md) | 原有规则，本轮将阶段写入作业记录 |
| 成熟 AI 样图、原规范与完整矢量 Logo 决定正式版式 | [视觉规范](../standards/visual-standard.md)、[设计 profile](../toolkit/assets/design-profiles.json) | 前轮已补对象细节；本轮模板记录实际来源与组合 |
| 标题字体、正文实际字重、字号和文字可编辑性 | [字体细则](../standards/visual-standard.md)、[逐图模板](../templates/chart-review.md) | 前轮已补参数并纠正旧字体误称；本轮增加逐图实际值记录 |
| 水印原组、透明度、父组叠乘、比例、位置、裁切 | [水印细则](../standards/visual-standard.md)、[逐图模板](../templates/chart-review.md) | 前轮已补不同版本；本轮增加逐项检查位置 |
| 用过多套色卡，参考、指定和实现要区分 | [色卡库与预览](../standards/palette-library.md)、[依据](palette-evidence.json) | 已有 22 条记录；不称为 22 套用户定稿 |
| 多的颜色更深；分段按各自项数着色 | [调色与布局](../standards/color-and-layout.md)、[确认偏好](../standards/approved-preferences.md) | 原已覆盖；适用数量图，不套用所有类别图 |
| 六类指定色、地图描边减淡、标题 Logo 居中、压缩无效留白 | [确认偏好](../standards/approved-preferences.md)、[视觉规范](../standards/visual-standard.md) | 原已覆盖；本轮记录实际对齐和边界检查 |
| 调色保留数据和结构；换散点图保留原有字体与风格 | [调色与布局](../standards/color-and-layout.md)、[协作方法](../handbook/collaboration-playbook.md) | 原已覆盖；不是所有新图的默认类型 |
| 正式图去内部说明，外部信源按需保留 | [确认偏好](../standards/approved-preferences.md)、[交付检查](../handbook/delivery.md) | 原已覆盖；不将当次删注要求扩成永远不标来源 |
| MCP 接口、应用版本和当年实际成功通道需分清 | [Illustrator 与 MCP](../handbook/illustrator-and-mcp.md)、[工具](../toolkit/README.md) | 原已覆盖；未附已验证 MCP 服务，未新运行 Illustrator |
| 今天已用的 Photoshop MCP 连同代码归并，后续实际复用 | [Photoshop 与 MCP](../handbook/photoshop-and-mcp.md)、[调用桥](../toolkit/scripts/photoshop_mcp.mjs)、[合成 JSX](../toolkit/scripts/photoshop_compose.jsx) | 2026-12-09 补入可配置代码、只读探测、标准 MCP、包内执行器、虚构作业及锁定依赖清单；不含人物原图、真实坐标或 node_modules |
| 今天封面制作中的导出、透明描边和字体参数代码也需归并 | [离线图层工具](../toolkit/scripts/layered_artwork.py)、[作业结构](../toolkit/assets/layered-artwork.example.json)、[限制与用法](../handbook/photoshop-and-mcp.md) | 2026-12-09 继续补入 PSD／原生文字 SVG／PNG／预览／参数清单与可选描边阴影；不公开原作品或把专属风格设为核真录默认 |
| 原始源码逐项登记，不能再用已找到等同没有遗漏 | [本轮去向汇总](reuse-review.md)、[空表](../templates/reuse-review.csv)、[复查办法](../handbook/history-recovery.md) | 2026-12-10 登记 382 份源码的哈希和读取状态；未逐项处置项明确保留，新补 AI 检查、字体映射与图集工具 |
| 可复用旧代码也要保留 | [代码地图](code-map.md)、[历史通用摘录](../toolkit/history/README.md) | 已有纯函数、OCR、布局和 Word 修订摘录；含数据的整套脚本不公开 |
| 当前稿逐条落实批注，保留真实修订和原媒体 | [Word 修订方法](../handbook/writing-and-review.md)、[批注空表](../templates/comment-resolution.csv) | 原有方法与受限辅助代码；本轮补逐条修改去向、接受／拒绝视图记录 |
| 重构保留原稿有效信息；排版不擅自加摘要或改写 | [写稿边界](../handbook/writing-and-review.md) | 原已覆盖 |
| 减少防御性套话，参考成熟报道，真正承上启下 | [写稿与审阅](../handbook/writing-and-review.md)、[编辑规范](../standards/editorial-style.md) | 原已覆盖；保留必要事实与口径限制 |
| 原编辑手册的人名、机构、数字、日期和标点 | [文字编辑规范](../standards/editorial-style.md) | 本轮回查原 DOCX 的表格正文；已有规则为主，细化外国机构格式及英文姓名 |
| 期刊来稿字体字号、灰度、页码与核真录图表规范分开 | [来稿模式边界](../handbook/writing-and-review.md) | 已有区分；未将整套期刊规范变成核真录统一标准 |
| Word 图题、实际嵌图、AI 源文件、绘图数据分别核对 | [合稿规则](../handbook/writing-and-review.md)、[逐图记录](../templates/chart-review.md) | 前轮补方法，本轮加入记录；未重新渲染真实稿件 |
| 保留选中上一版、当前定稿易找、归档范围明确 | [成果与归档](../handbook/versions-and-delivery.md)、[交付方法](../handbook/delivery.md) | 原已覆盖；文件名不等于用户终审 |
| 协作按需要先交大纲，而不是整个大型工程 | [协作方法](../handbook/collaboration-playbook.md)、[写稿与轻量协作](../handbook/writing-and-review.md) | 原已覆盖；六表是数据协作选项，不是每次必交 |
| 最新停止条件优先，MVP 收尾，换窗口可接力 | [生命周期](../handbook/project-lifecycle.md)、[接力模板](../handbook/handoff-template.md) | 原已覆盖；不无限恢复旧补缺任务 |
| 选题提报、草稿、审核、发布分别记录 | [协作平台边界](../handbook/collaboration-playbook.md) | 前轮已补；不带账号或邀请码、不自动提交 |
| 缺失历史已接受，现存材料继续增量完善 | [维护决定与缺口](history-review.md)、[复查方法](../handbook/history-recovery.md) | 原已记录；本表不宣称云端、全部附件或已删除记录已检查 |

后续新增要求沿此表回查具体规范、资源和工具行为。只有说明而缺可操作资源时继续补资源；无法验证的执行效果保留限制，不能再次用“没有遗漏”替代核对。
