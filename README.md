# 核真录：和 AI 一起查证、写稿、做图

<p align="center">
  <img src="docs/assets/nuclear-record-hero.png" alt="核真录：用数据，讲故事。" width="1280">
</p>

<p align="center">
  <a href="https://github.com/runzhengzhen/nuclear-record/tags"><img src="https://img.shields.io/github/v/tag/runzhengzhen/nuclear-record?style=flat-square&amp;label=version&amp;color=7C83D4" alt="Version"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/docs/cli.md"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.10+"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/handbook/README.md"><img src="https://img.shields.io/badge/docs-%E4%B8%AD%E6%96%87-5688B8?style=flat-square" alt="中文文档"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-64A58B?style=flat-square" alt="PRs welcome"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-Personal%20Noncommercial-8C92A0?style=flat-square" alt="License: Personal Noncommercial"></a>
</p>

核真录是一套用于**事实核查与数据新闻的 AI 辅助工具箱**。从[确定选题](templates/brief.md)、[查找和核对来源](handbook/data-and-evidence.md)，到[分析数据](handbook/research-methods.md)、[修改稿件](handbook/writing-and-review.md)、[制作图表](standards/visual-standard.md)，都能找到对应的方法、模板和工具。

可以直接阅读[工作手册](handbook/README.md)，使用[命令行工具](docs/cli.md)，也可以通过 [Skill](skills/nuclear-record-workflow/SKILL.md) 让 AI 助手按同一套规范参与。每个选题有独立的[本地工作目录](handbook/project-lifecycle.md)，记录资料、当前稿、进度和[交接事项](handbook/handoff-template.md)，方便多人接着做。

需要继续设计图表或处理图片时，可接入 [Illustrator](handbook/illustrator-and-mcp.md) 与 [Photoshop](handbook/photoshop-and-mcp.md)。来源核查、文字编辑、字体配色和交付要求，都在相应手册中说明。

[快速开始](#快速开始) · [功能](#功能) · [文档导航](#文档导航) · [与-ai-助手一起用](#与-ai-助手一起用) · [报道案例](#报道案例) · [参与改进](#参与改进) · [使用许可](LICENSE)

## 获取项目

只想查方法或用一张表格，可以直接打开[手册](handbook/README.md)与[模板目录](templates/)。需要在自己的电脑上运行工具，再下载项目：

```bash
git clone https://github.com/runzhengzhen/nuclear-record.git
cd nuclear-record
```

也可以[下载 ZIP](https://github.com/runzhengzhen/nuclear-record/archive/refs/heads/main.zip)，解压后进入项目文件夹。

核心命令需要 **Python 3.10 或更高版本**，使用 Python 标准库，无需先安装 Adobe 软件或配置 AI。其他功能的依赖见[运行环境](#运行环境)。

## 快速开始

### 建立一个选题

在项目根目录运行：

```bash
python3 nr.py new ../my-story --title "我的选题"
python3 nr.py status ../my-story
```

这会在仓库旁边生成独立的 `my-story` 文件夹，放好资料、数据、稿件、图表和交付目录，以及选题与协作的空白模板。第二条命令显示已记录的阶段状态。接下来填写[选题简报](templates/brief.md)，把要查的问题和已有线索写下来。

已有选题可以从[当前稿与交接记录](handbook/project-lifecycle.md)继续。完整命令见[新建与接续](docs/cli.md#新建与接续)。

### 先生成一张图

仓库附带四行**虚构数据**，可以直接试做一张可编辑的 SVG 草图：

```bash
python3 nr.py chart \
  --data toolkit/assets/chart-data.example.csv \
  --output ../first-chart.svg \
  --title "虚构示例：两家机构的分段项数" \
  --source-note "来源：仓库内虚构示例数据，仅用于演示工具。"
```

![由仓库内四行虚构数据生成的可编辑 SVG 草图](docs/assets/example-chart.svg)

输出文件是仓库旁边的 `first-chart.svg`。换成自己的 CSV 后可以继续生成图表；这里生成的是数据层草图，正式使用前还要检查数据和版式。已有输出不会被覆盖。

[查看示例数据](toolkit/assets/chart-data.example.csv) · [制图命令](docs/cli.md#研究与制图) · [制图规范](standards/visual-standard.md)

## 功能

### 从选题开始，把要查的问题写清楚

用选题简报记录要核查的说法、已有线索和还缺的证据。资料收集工具可以按给定的链接清单保存网页原始内容和抓取记录，方便之后回看出处；手册说明如何评估信源、比对不同说法，以及处理证据不足的情况。

[选题简报](templates/brief.md) · [资料与来源](handbook/data-and-evidence.md) · [研究方法](handbook/research-methods.md)

### 检查数据，再决定怎么分析

数据检查工具核对观察表与来源表的引用关系，检查空值、非有限数值等问题。数据手册说明怎样处理年份、单位、样本范围与统计口径的差异，避免把不能直接比较的数据放在一起。

需要做内容分类或多人编码时，可以使用三级编码和六表协作模板，把分类定义、逐项记录与来源分开记清楚。

[数据检查命令](docs/cli.md#研究与制图) · [编码与协作模板](handbook/coding-and-collaboration.md)

### 写稿、审稿，逐条落实修改

从大纲、正文到图表说明，写作手册提供编辑规则和审阅方法。收到批注后，可以用修改记录表对应原文位置，记录处理方式、完成情况和仍需确认的问题。

原稿、修订稿和当前稿分开保留；下一位参与者能看到改到了哪里、为什么改，以及接下来需要处理什么。

[写稿与审阅](handbook/writing-and-review.md) · [文字规范](standards/editorial-style.md) · [批注修改表](templates/comment-resolution.csv)

### 把数据做成图，继续编辑到能用

将 CSV 数据生成可编辑的 SVG 草图，再按报道内容选择配色、字体、Logo、水印和版式。仓库提供制图规范、色卡，以及 Illustrator 的素材导入、对象检查、字体替换和导出工具。

需要图片合成、封面或分层文件时，可以按 Photoshop 接入说明处理，并保留 PSD 和预览图。正式图所需的字体、品牌母版及图片由使用者提供。

[制图规范](standards/visual-standard.md) · [色卡](standards/palette-library.md) · [Illustrator](handbook/illustrator-and-mcp.md) · [Photoshop](handbook/photoshop-and-mcp.md)

### 把选题接着做下去

新建选题命令生成独立工作目录和空白模板，将资料、数据、稿件、图表与交付文件分开放置。状态命令读取已记录的进度；交接命令另存本轮完成事项、未解决问题、当前输入和下一步。

多人参与或隔一段时间再回来时，可以从当前稿继续，不必重新翻找整个过程。交付工具还可为选定文件生成清单，便于核对收到的是哪一版。

[新建选题与交接](docs/cli.md#新建与接续) · [协作方法](handbook/collaboration-playbook.md) · [交付检查](handbook/delivery.md)

## 文档导航

| 你要做什么 | 从这里开始 |
|---|---|
| 了解项目内容、选题阶段和日常流程 | [项目说明](docs/project.md) · [选题与接续](handbook/project-lifecycle.md) · [工作手册](handbook/README.md) |
| 收集资料、评估来源、核对说法 | [资料与来源](handbook/data-and-evidence.md) · [研究方法](handbook/research-methods.md) · [不同选题的口径](handbook/topic-methods.md) |
| 检查数据、分类编码、填写协作表 | [数据检查工具](toolkit/scripts/validate_dataset.py) · [编码与六表结构](handbook/coding-and-collaboration.md) |
| 写作、审稿、落实批注 | [写稿与审阅](handbook/writing-and-review.md) · [文字规范](standards/editorial-style.md) · [批注修改表](templates/comment-resolution.csv) |
| 做图、调颜色、设置字体和水印 | [视觉规范](standards/visual-standard.md) · [色卡](standards/palette-library.md) · [配色与布局](standards/color-and-layout.md) |
| 配置 Adobe 软件与图像处理工具 | [Illustrator](handbook/illustrator-and-mcp.md) · [Photoshop](handbook/photoshop-and-mcp.md) · [工具目录](docs/code-map.md) |
| 管理版本、交付文件、留下交接说明 | [版本与归档](handbook/versions-and-delivery.md) · [交付检查](handbook/delivery.md) · [交接模板](handbook/handoff-template.md) |
| 让 AI 助手参与任务 | [Skill 入口](skills/nuclear-record-workflow/SKILL.md) · [协作方法](handbook/collaboration-playbook.md) |
| 查看代码、运行条件与已验证范围 | [代码地图](docs/code-map.md) · [命令行](docs/cli.md) · [验证记录](docs/verification.md) |

## 与 AI 助手一起用

通过 `nuclear-record-workflow` Skill，支持这类接口的助手可以按任务读取研究、写作、制图和审阅手册，使用相应工具，依据本轮材料继续处理。

手册、规范和模板来自同一个项目，既供人查阅，也供助手使用。AI 参与时同样需要保留来源、区分已核实内容和待核问题；事实判断、审稿和最终确认仍由参与者完成。Adobe 软件接口需另行配置。

[Skill 入口](skills/nuclear-record-workflow/SKILL.md) · [工具及运行条件](docs/code-map.md)

在能读取项目文件的助手中，可以这样交代任务：

```text
先阅读 AGENTS.md 和 skills/nuclear-record-workflow/SKILL.md。
本轮要核对当前 CSV 的数据和来源，请按项目手册检查，
列出发现的问题和需要进一步核实的项，保留原文件。
```

提供自己的当前材料、任务范围和输出要求，再按需要配置软件接口。具体安装或导入方式取决于所用助手，见 [Skill 入口](skills/nuclear-record-workflow/SKILL.md)。

## 运行环境

| 要使用的功能 | 所需环境 |
|---|---|
| 阅读手册、使用空白模板 | 浏览器、文本编辑器或表格软件 |
| 新建选题、查看状态、数据检查、SVG 草图 | Python 3.10+，核心仅使用标准库 |
| 离线图层合成、图集预览 | Python 与可选 Pillow 依赖，见[代码地图](docs/code-map.md) |
| Illustrator 的 JSX 导入、检查和导出 | macOS、已安装的 Illustrator；字体与母版按任务准备 |
| Photoshop MCP 与应用内合成 | Node.js 18+、相应的本地配置；原生执行通道需要 macOS Photoshop，见[接入手册](handbook/photoshop-and-mcp.md) |
| AI 辅助工作 | 能使用相应 Skill 或读取项目文件的助手；模型和软件工具由使用者配置 |

可以运行 `python3 nr.py doctor` 查看 Python 版本和工具位置；它不会自动安装依赖。详细说明见[命令行文档](docs/cli.md)与[验证范围](docs/verification.md)。

真实选题保存在仓库外的本地工作区。公开协作前，请检查[发布范围](docs/publication-scope.md)；上传到某个 AI 服务的材料如何处理，取决于该服务与所配置的工具。

## 报道案例

核真录源于南京大学新闻传播学院的教学实践，自 2017 年起开展事实核查与数据新闻报道。以下已发表作品展示了查证、数据整理和可视化的实际用途，供理解报道方法；它们的原始研究资料不包含在本仓库中。

### 医学生不是研究生就“完蛋”？

报道查阅行业调查、学校就业质量报告和卫生健康统计年鉴，用图表呈现医学生的就业、收入与学制情况，核对网络上流传的就业判断。

[阅读《不是研究生就“完蛋”？——数说医学生就业现状》](https://www.thepaper.cn/newsDetail_forward_29937140)

### 从 510 篇裁判文书看代孕问题

从裁判文书中的时间、地区、案件类型等信息入手，梳理代孕纠纷，再结合调查报道与相关资料讨论背后的问题。

[阅读《510个案件揭露代孕真相》](https://www.huxiu.com/article/3895742.html)

[学院对核真录的介绍](https://jc.nju.edu.cn/info/1031/6471.htm) · [更多报道与年度记录](https://jc.nju.edu.cn/sjpt/wlbjb/hzl.htm)

## 参与改进

可以帮忙修改说明、完善表格、补充示例、测试工具，也可以提出新的做法。

发现问题时，在 [Issue](https://github.com/runzhengzhen/nuclear-record/issues) 中写清楚正在做什么、卡在哪一步；已经改好内容，可以 **Fork → 新建分支 → 修改并检查 → 提交 PR**，说明改动和检查结果。

公开仓库共同维护方法、模板和工具。具体稿件需要共同研究、写作或审阅时，先约定参与者与可见范围，在独立工作区中进行；未发表稿件、采访记录和私人资料不放进公开讨论。

[贡献说明](CONTRIBUTING.md) · [协作方法](handbook/collaboration-playbook.md) · [全部工具](docs/code-map.md)

---

本仓库整理相关工作方法和工具，非学院官方发行。个人非商业使用见 [LICENSE](LICENSE)；商用与再分发需书面授权。Logo、品牌素材及外部资料的权利见 [NOTICE](NOTICE)。
