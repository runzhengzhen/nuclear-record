# 🔎 核真录：和 AI 一起查证、写稿、做图

<p align="center">
  <img src="docs/assets/nuclear-record-hero.png" alt="核真录：用数据，讲故事。" width="1280">
</p>

<p align="center"><strong>简体中文</strong> · <a href="README.en.md">English</a></p>

<p align="center">
  <a href="https://github.com/runzhengzhen/nuclear-record/tags"><img src="https://img.shields.io/github/v/tag/runzhengzhen/nuclear-record?style=flat-square&amp;label=version&amp;color=7C83D4" alt="Version"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/docs/cli.md"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.10+"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/handbook/README.md"><img src="https://img.shields.io/badge/docs-%E4%B8%AD%E6%96%87-5688B8?style=flat-square" alt="中文文档"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-64A58B?style=flat-square" alt="PRs welcome"></a>
  <a href="https://github.com/runzhengzhen/nuclear-record/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-64A58B?style=flat-square" alt="License: MIT"></a>
</p>

本项目是基于南京大学“核真录”实践衍生的**事实核查与数据新闻 AI 辅助工具箱**：帮你整理资料、核对来源、分析数据、修改稿件和制作图表，也让同事能接着你的当前稿一起做。

可以直接阅读手册、使用模板，也可以把项目交给 Agent。**做图支持直接编写 SVG 和离线合成，不必先安装 Adobe。**

[快速开始](#-快速开始) · [愿景](#-愿景) · [能做什么](#-能做什么) · [报道案例](#-报道案例) · [参与这个项目](#-参与这个项目) · [工作手册](handbook/README.md)

## 🚀 快速开始

打开 **Codex、WorkBuddy 等 Agent**，点击下面文本框右上角的复制按钮，把这句话粘贴给它：

```text
我想用核真录：https://github.com/runzhengzhen/nuclear-record 。请先读项目说明，带我做一次。我不懂代码，每次只教我一步，能替我操作的请直接完成。
```

从手头的一件事开始就行：“帮我核对这段话的出处”“按批注改这段稿子”，或“用示例数据带我做一张图”。先得到一个能检查的结果，再跟着 Agent 补材料、看结果、学会下一步。无需先学 Git 或命令行。

[给 Agent 的新手引导](handbook/getting-started-with-ai.md)

### 👀先看一张示例图！

这张图使用四行**虚构数据**，展示核真录的字体、配色、原版 Logo 和独立水印。

![核真录规范虚构示例](docs/assets/example-chart-branded.png)

[示例数据](toolkit/assets/chart-data.example.csv) · [可编辑 SVG 数据层](docs/assets/example-chart.svg) · [视觉规范](standards/visual-standard.md)

<details>
<summary><strong>💻 自行下载与运行</strong></summary>

只想查方法或用一张表格，可以直接打开[工作手册](handbook/README.md)与[模板目录](templates/)。需要在自己的电脑上运行工具，再下载项目：

```bash
git clone https://github.com/runzhengzhen/nuclear-record.git
cd nuclear-record
```

也可以[下载 ZIP](https://github.com/runzhengzhen/nuclear-record/archive/refs/heads/main.zip)，解压后进入项目文件夹。核心命令需要 **Python 3.10+**，使用 Python 标准库，无需先安装 Adobe 软件或配置 AI。

#### 📂 新建选题并查看进度

建立一个选题，并查看已记录的状态：

```bash
python3 nr.py new ../my-story --title "我的选题"
python3 nr.py status ../my-story
```

仓库旁会生成独立的 `my-story` 文件夹，放好资料、数据、稿件、图表和交付目录，以及空白模板。接下来填写[选题简报](templates/brief.md)，已有选题可以从[当前稿与交接记录](handbook/project-lifecycle.md)继续。

#### 🎨 用示例数据生成 SVG

用示例数据生成可编辑的 SVG 数据层：

```bash
python3 nr.py chart \
  --data toolkit/assets/chart-data.example.csv \
  --output ../first-chart.svg \
  --title "虚构示例：两家机构的分段项数" \
  --source-note "来源：仓库内虚构示例数据，仅用于演示工具。"
```

输出位于仓库旁的 `first-chart.svg`。这是数据层草图；上面的完整展示图是在同一组数据基础上按规范完成的。该命令支持“常设展／专题展”两组、1–5 的整数。其他图形可让 Agent 直接编写 SVG；要做规范成图，还需准备字体、原版 Logo 与水印。已有输出不会被覆盖。

[完整命令](docs/cli.md) · [SVG 与代码制图](handbook/svg-and-code-charts.md) · [运行条件](docs/code-map.md) · [Skill 接口](skills/nuclear-record-workflow/SKILL.md)

</details>

## 🌱 愿景

我希望有一天，媒体人、记者们也能够像工程师使用 GitHub 管理项目一样，管理自己的案头工作、管理自己的信源，和自己的同事协作。

随着 Agent 的普及，我相信这一天终会到来。我们终将见证XX媒体系统性变革真正发生的那一天。

## 🧰 能做什么

<p align="center">
  <img src="docs/assets/nuclear-record-features-zh.png" alt="小甄带你看五项功能：采集查证、数据分析、写稿审阅、制图和协作" width="960">
</p>

| 工作 | 方法与工具 |
|---|---|
| 采集一手资料与查证 | 按网址清单批量下载官方网页、PDF 等原始资料，记录访问时间与文件校验值；定位原文，整理证据与缺口：[采集方法](handbook/data-and-evidence.md) · [采集命令](docs/cli.md#研究与制图) |
| 检查与分析数据 | 核对来源引用、缺失值、单位、分母和分类，提供三级编码、六表协作与面板缺口记录：[编码方法](handbook/coding-and-collaboration.md) · [数据工具](docs/code-map.md#核心工具) |
| 写稿与审阅 | 组织大纲、修改正文、逐条落实批注，保留版本：[写作与审阅](handbook/writing-and-review.md) |
| 做图与处理图片 | 直接编写 SVG、离线合成，或使用 Illustrator／Photoshop：[制图方法](handbook/svg-and-code-charts.md) |
| 和同事一起推进 | 管理当前稿、分工、修改记录与交付，通过 Fork 和 PR 改进项目：[协作与交付](handbook/collaboration-playbook.md) |

详细手册保留[不同选题的统计口径](handbook/topic-methods.md)、[21 条配色方案](standards/palette-library.md)、[版式调整](standards/color-and-layout.md)与[交付检查](handbook/delivery.md)，需要时可以继续深入。

正式图使用规定字体、原版 Logo 和水印。仓库的 CSV 制图命令专用于两组 1–5 项数量色阶；其他图表可以让 Agent 直接编写 SVG。字体与品牌素材由使用者合法提供。

## 📰 报道案例

### ① [从家门口到登机口要花多少时间？25所机场便利度分析](https://mp.weixin.qq.com/s?__biz=MzI5NTkwOTU0Ng==&mid=2247495251&idx=1&sn=df4c5ec61cb68ba2f5c4178b1671410c&chksm=ed3c248bfd719681baefa8555fd8c26f9ccb17d900a6f8a01577591137a679946cb8edcfa72b#rd)

报道以 25 座机场为样本，从中心城区火车站出发，比较公共交通、打车与自驾的时间和费用，再看通过安检后走到登机口需要多久。

下面三张图均来自当时的报道，使用 AI 辅助分析、脚本制图与 Illustrator 编辑流程完成。这些制图方法、字体配色和 Logo／水印规范，已经整理进本项目，可以用于自己的选题。

<table>
  <tr>
    <td width="33%"><a href="docs/assets/airport-public-transport.png"><img src="docs/assets/airport-public-transport.png" alt="原报道图：从城市主要火车站到机场的公共交通耗时排名"></a></td>
    <td width="33%"><a href="docs/assets/airport-taxi-fare.png"><img src="docs/assets/airport-taxi-fare.png" alt="原报道图：25座机场从主要火车站出发的出租车估价"></a></td>
    <td width="33%"><a href="docs/assets/airport-transport-comparison.png"><img src="docs/assets/airport-transport-comparison.png" alt="原报道图：25座机场公共交通与驾车耗时对比"></a></td>
  </tr>
  <tr><td align="center">公共交通耗时</td><td align="center">出租车估价</td><td align="center">公共交通与驾车对比</td></tr>
</table>

点击图片查看大图。[制图规范](standards/visual-standard.md) · [Illustrator 制图流程](handbook/illustrator-and-mcp.md)

## 🤝 参与这个项目

欢迎修改说明、完善模板、补充虚构示例或改进工具。发现问题可提 [Issue](https://github.com/runzhengzhen/nuclear-record/issues)；改好后通过 **Fork → 分支 → PR** 交给大家审阅。

真实稿件、私人信源与采访资料放在约定可见范围的独立工作区，公开仓库维护方法、模板和工具。

[贡献说明](CONTRIBUTING.md) · [行为准则](CODE_OF_CONDUCT.md) · [安全政策](SECURITY.md) · [检查方法](docs/verification.md) · [项目动态](https://github.com/runzhengzhen/nuclear-record/activity)


---

[核真录](https://jc.nju.edu.cn/info/1031/6471.htm)是南京大学新闻传播学院的教学实验媒体，开展事实核查与数据新闻实践。本项目由相关实践衍生，整理其中形成的方法与工具，感谢南京大学的培养。

本项目采用 [MIT 开源许可](LICENSE)，允许使用、修改、商用与再分发，请保留版权和许可声明。第三方字体、Logo、品牌素材及报道图片的权利说明见 [NOTICE](NOTICE)。
