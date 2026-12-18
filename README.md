# 核真录：和 AI 一起查证、写稿、做图

<p align="center">
  <img src="docs/assets/nuclear-record-hero.png" alt="核真录：用数据，讲故事。" width="1280">
</p>

<p align="center">
  <a href="https://github.com/runzhengzhen/nuclear-record/tags"><img src="https://img.shields.io/github/v/tag/runzhengzhen/nuclear-record?style=flat-square&amp;label=version&amp;color=7C83D4" alt="Version"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/docs/cli.md"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.10+"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/handbook/README.md"><img src="https://img.shields.io/badge/docs-%E4%B8%AD%E6%96%87-5688B8?style=flat-square" alt="中文文档"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-64A58B?style=flat-square" alt="PRs welcome"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-64A58B?style=flat-square" alt="License: MIT"></a>
</p>

核真录是一套用于**事实核查与数据新闻的 AI 辅助工具箱**。从[确定选题](templates/brief.md)、[查找和核对来源](handbook/data-and-evidence.md)，到[分析数据](handbook/research-methods.md)、[修改稿件](handbook/writing-and-review.md)、[制作图表](standards/visual-standard.md)，都能找到对应的方法、模板和工具。

可以直接阅读[工作手册](handbook/README.md)，使用[命令行工具](docs/cli.md)，也可以通过 [Skill](skills/nuclear-record-workflow/SKILL.md) 让 AI 助手按同一套规范参与。每个选题有独立的[本地工作目录](handbook/project-lifecycle.md)，记录资料、当前稿、进度和[交接事项](handbook/handoff-template.md)，方便多人接着做。

需要继续设计图表或处理图片时，可接入 [Illustrator](handbook/illustrator-and-mcp.md) 与 [Photoshop](handbook/photoshop-and-mcp.md)。来源核查、文字编辑、字体配色和交付要求，都在相应手册中说明。

[快速开始](#快速开始) · [功能](#功能) · [文档导航](#文档导航) · [与-ai-助手一起用](#与-ai-助手一起用) · [报道案例](#报道案例) · [参与改进](#参与改进) · [愿景](#愿景) · [使用许可](LICENSE)

## 快速开始

### 最快的方法：让 Agent 带你做一次

打开你正在用的 **Codex、WorkBuddy 等 Agent**，把项目链接发给它，说一句：

> 我想用一下这个，带我开始：https://github.com/runzhengzhen/nuclear-record

也可以直接复制下面这段：

```text
我想用核真录：https://github.com/runzhengzhen/nuclear-record
请先阅读项目说明和 handbook/getting-started-with-ai.md，
像带新同事一样带我做一次。我不懂代码，先问我想查证、写稿还是做图，
每次只带我完成一步。能由你完成的下载、配置和运行，请你帮我完成；
需要我操作的地方，再告诉我具体怎么做。
```

你可以从手头的一件小事开始：“帮我核对这段话的出处”“帮我按批注改这段稿子”，或者“用示例数据带我做一张图”。Agent 先了解你想做什么，再带着你补材料、看结果、继续下一步。**不必先学会 Git、命令行或安装 Skill，再开始做报道。**

项目给 Agent 准备了[新手引导](handbook/getting-started-with-ai.md)。你做一件事，它解释一步：这一步为什么要做、结果怎么看、下次可以怎么问。通过 AI 学会使用 AI，也逐渐学会整理资料、保留版本和协作。

所用 Agent 需要能读取网页或项目文件；下载、运行工具和操作设计软件取决于它的权限与本机环境。它暂时做不了时，可以先带你查方法、看示例或改一小段文字，并说明接下来还需要什么。

### 先看看能做出什么

下面是一张按核真录规范完成的示例图：原版 Logo、独立水印、汉仪魏碑标题、思源黑体正文，以及共用数量刻度的玫瑰色与灰蓝色色阶。它使用仓库内四行**虚构数据**，机构名与数量均为虚构。

![按核真录规范制作的虚构示例：原版 Logo、水印、汉仪魏碑标题和思源黑体正文](docs/assets/example-chart-branded.png)

[查看示例大图](docs/assets/example-chart-branded.png) · [四行示例数据](toolkit/assets/chart-data.example.csv) · [可编辑的数据层 SVG](docs/assets/example-chart.svg) · [制图规范](standards/visual-standard.md)

<details>
<summary>想自己下载或运行命令？展开这里</summary>

只想查方法或用一张表格，可以直接打开[工作手册](handbook/README.md)与[模板目录](templates/)。需要在自己的电脑上运行工具，再下载项目：

```bash
git clone https://github.com/runzhengzhen/nuclear-record.git
cd nuclear-record
```

也可以[下载 ZIP](https://github.com/runzhengzhen/nuclear-record/archive/refs/heads/main.zip)，解压后进入项目文件夹。核心命令需要 **Python 3.10+**，使用 Python 标准库，无需先安装 Adobe 软件或配置 AI。

建立一个选题，并查看已记录的状态：

```bash
python3 nr.py new ../my-story --title "我的选题"
python3 nr.py status ../my-story
```

仓库旁会生成独立的 `my-story` 文件夹，放好资料、数据、稿件、图表和交付目录，以及空白模板。接下来填写[选题简报](templates/brief.md)，已有选题可以从[当前稿与交接记录](handbook/project-lifecycle.md)继续。

用示例数据生成可编辑的 SVG 数据层：

```bash
python3 nr.py chart \
  --data toolkit/assets/chart-data.example.csv \
  --output ../first-chart.svg \
  --title "虚构示例：两家机构的分段项数" \
  --source-note "来源：仓库内虚构示例数据，仅用于演示工具。"
```

输出位于仓库旁的 `first-chart.svg`。这是数据层草图；上面的完整展示图是在同一组数据基础上，在 Illustrator 中按规范完成的。换成自己的 CSV 后可沿用这一流程，已有输出不会被覆盖。

[完整命令](docs/cli.md) · [制图流程](handbook/illustrator-and-mcp.md) · [运行环境](#运行环境)

</details>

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

第一次使用，可以直接把项目链接交给 Agent，按[快速开始](#快速开始)边做边学；不用先理解 Skill 的安装方式。下面是需要进一步接入时的说明。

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

### 从家门口到登机口要花多少时间？25所机场便利度分析

**甄润铮参与写作与制图。** 报道以 25 座机场为样本，从中心城区火车站出发，比较公共交通、打车与自驾的时间和费用，再看通过安检后走到登机口需要多久。

下面三张图均来自当时的报道，使用 AI 辅助分析、脚本制图与 Illustrator 编辑流程完成。这些制图方法、字体配色和 Logo／水印规范，已经整理进本项目，可以用于自己的选题。

<table>
  <tr>
    <td width="33%"><a href="docs/assets/airport-public-transport.png"><img src="docs/assets/airport-public-transport.png" alt="原报道图：从城市主要火车站到机场的公共交通耗时排名"></a></td>
    <td width="33%"><a href="docs/assets/airport-taxi-fare.png"><img src="docs/assets/airport-taxi-fare.png" alt="原报道图：25座机场从主要火车站出发的出租车估价"></a></td>
    <td width="33%"><a href="docs/assets/airport-transport-comparison.png"><img src="docs/assets/airport-transport-comparison.png" alt="原报道图：25座机场公共交通与驾车耗时对比"></a></td>
  </tr>
  <tr><td align="center">公共交通耗时</td><td align="center">出租车估价</td><td align="center">公共交通与驾车对比</td></tr>
</table>

点击图片查看大图。[阅读完整报道](https://mp.weixin.qq.com/s?__biz=MzI5NTkwOTU0Ng==&mid=2247495251&idx=1&sn=df4c5ec61cb68ba2f5c4178b1671410c&chksm=ed3c248bfd719681baefa8555fd8c26f9ccb17d900a6f8a01577591137a679946cb8edcfa72b#rd) · [制图规范](standards/visual-standard.md) · [Illustrator 制图流程](handbook/illustrator-and-mcp.md)

原报道署名：文字｜万辉辉、甄润铮；制图｜甄润铮、万辉辉；编辑｜王新、蔡翌希；排版｜万辉辉。图片保留原貌，展示的是报道当时的数据与查询条件。

## 参与改进

可以帮忙修改说明、完善表格、补充示例、测试工具，也可以提出新的做法。

发现问题时，在 [Issue](https://github.com/runzhengzhen/nuclear-record/issues) 中写清楚正在做什么、卡在哪一步；已经改好内容，可以 **Fork → 新建分支 → 修改并检查 → 提交 PR**，说明改动和检查结果。

公开仓库共同维护方法、模板和工具。具体稿件需要共同研究、写作或审阅时，先约定参与者与可见范围，在独立工作区中进行；未发表稿件、采访记录和私人资料不放进公开讨论。

[贡献说明](CONTRIBUTING.md) · [社区行为准则](CODE_OF_CONDUCT.md) · [安全政策](SECURITY.md) · [协作方法](handbook/collaboration-playbook.md) · [全部工具](docs/code-map.md)

[查看项目动态](https://github.com/runzhengzhen/nuclear-record/activity) · [Stars](https://github.com/runzhengzhen/nuclear-record/stargazers) · [Watchers](https://github.com/runzhengzhen/nuclear-record/watchers) · [Forks](https://github.com/runzhengzhen/nuclear-record/forks)

## 愿景

我们希望有一天，媒体人、记者们也能够像工程师使用 GitHub 管理项目一样，管理自己的案头工作、管理自己的信源，和自己的同事协作。

随着 Agent 的普及，我们相信这一天终会到来。我们终将见证媒体真正系统性变革的一天。

---

[核真录](https://jc.nju.edu.cn/info/1031/6471.htm)是南京大学新闻传播学院的教学实验媒体，开展事实核查与数据新闻实践。本项目整理了相关实践中形成的方法与工具，感谢南京大学的培养。

本项目采用 [MIT 开源许可](LICENSE)，允许使用、修改、商用与再分发，请保留版权和许可声明。项目非学院官方发行；第三方字体、Logo、品牌素材及报道图片的权利说明见 [NOTICE](NOTICE)。
