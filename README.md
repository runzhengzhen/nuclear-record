# 核真录合作手册与 Skill

把过去与助手合作完成核真录工作的经验整理成可复用的 Agent Skill：怎样承接旧稿、确定选题和表结构、采集核验、分析写稿、落实批注、调整配色与版式、控制 Illustrator，以及交付和接力。具体采集过哪些数据不是这份手册的主线。

历史要求按适用图表和版本记录，区分用户明确要求、实际实现与尚未验证的结果。旧代码保留可复用做法，并标出配置和环境依赖；私人聊天全文没有公开。

## 从这里读

| 需要做什么 | 入口 |
|---|---|
| 使用 Skill | [SKILL.md](skills/nuclear-record-workflow/SKILL.md) |
| 了解完整合作过程与工作边界 | [合作过程手册](skills/nuclear-record-workflow/references/collaboration-playbook.md) |
| 查以前说定了什么、后来改了什么 | [决定沿革](skills/nuclear-record-workflow/references/decision-history.md) |
| 复现颜色、字体、Logo 与版式 | [视觉规范](skills/nuclear-record-workflow/references/visual-standard.md)、[定稿偏好](skills/nuclear-record-workflow/references/approved-preferences.md)、[调色与布局操作](skills/nuclear-record-workflow/references/color-and-layout.md) |
| 写稿、修改 Word 批注、准备协作版 | [写稿与审阅](skills/nuclear-record-workflow/references/writing-and-review.md)、[文字编辑](skills/nuclear-record-workflow/references/editorial-style.md) |
| 找当时实际用过的代码 | [代码使用地图](docs/code-map.md)、[完整静态代码索引](docs/code-index.json) |
| 查数据方法和统计口径 | [数据与证据](skills/nuclear-record-workflow/references/data-and-evidence.md)、[选题方法](skills/nuclear-record-workflow/references/topic-methods.md) |
| 交付文件与记录继续点 | [交付检查](skills/nuclear-record-workflow/references/delivery.md)、[接力模板](skills/nuclear-record-workflow/references/handoff-template.md) |

## 代码怎样复用

核心工具在 Skill 的 `scripts/`：新建项目、来源快照、表格核验、数量色阶 SVG、Illustrator 作业预检、导入与导出。核心 Python 只用标准库，要求 Python 3.10+。

公开代码保留核心通用工具，以及不含项目记录的历史函数摘录和通用 OCR 脚本。原项目的整套脚本含有逐项分类、分析结果或正文等项目内容，现只保留本地，不再批量公开。具体入口和适用限制见 [代码地图](docs/code-map.md)。

Illustrator 的历史实际通道是 `osascript → Illustrator → ExtendScript`，机场用过 2022，后续文博用过 2020。MCP 是可选适配通道，仓库没有附带已验证的 MCP 服务器。正式图需要自行提供合法使用的规范 AI、原始矢量 Logo、成熟样图和字体。

## 安装与试用

```bash
git clone https://github.com/runzhengzhen/nuclear-record-skills.git
mkdir -p ~/.codex/skills
cp -R nuclear-record-skills/skills/nuclear-record-workflow ~/.codex/skills/
```

已有同名目录先备份再更新。重新开始会话后用 `$nuclear-record-workflow` 调用。其他兼容 Agent Skills 的客户端可复制该文件夹到自己的技能目录。单独安装 Skill 包含完整手册和核心脚本；历史通用摘录需同时保留仓库。

在仓库根目录生成虚构示例：

```bash
python3 skills/nuclear-record-workflow/scripts/init_project.py ./my-news-project
python3 skills/nuclear-record-workflow/scripts/build_chart.py \
  --data skills/nuclear-record-workflow/assets/chart-data.example.csv \
  --output ./my-news-project/source/example.svg \
  --title '虚构示例：两组数量' --source-note '仅供测试，不是真实新闻数据'
```

SVG 是数据层草图。正式图仍须按母版排版，检查可编辑性、字体、Logo、图例、来源及实际阅读尺寸。

## 整理依据与验证范围

本次从可访问的核真录项目、规范、代码和相关会话记录提炼。恢复范围和证据类型见 [源码与依据](skills/nuclear-record-workflow/references/source-index.md)；存在旧会话或缺失源码的覆盖限制，不声称已找回全部历史。文件名“定稿”、助手旧回复“完成”都不代替用户确认或本轮验证。

核心工具有离线行为测试，保留的历史 Python 摘录做语法解析及哈希核对，新增 Word 摘录测试仅覆盖受限纯文本段落的修订恢复。未重跑历史采集、完整工作簿流水线、Illustrator 实机或 MCP。详见 [验证记录](docs/verification.md)。

## 公开边界与许可

公开内容限方法、规范、通用代码、参数模板和明确标记的虚构示例。真实采集数据、工作簿及其导出、统计面板、逐项分类、来源台账、稿件正文、私人聊天、项目数据清单不在本版公开范围；历史项目原件留在本地。详见 [发布范围](docs/publication-scope.md)。

这是个人工作流整理，非核真录机构官方发行。MIT 适用于仓库原创代码与说明，不授予品牌、字体和外部资料权利，详见 [NOTICE](NOTICE)。
