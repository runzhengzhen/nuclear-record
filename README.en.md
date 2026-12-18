# 🔎 Nuclear Record: Fact-check, write and make charts with AI

<p align="center">
  <img src="docs/assets/nuclear-record-hero.png" alt="Nuclear Record (核真录): telling stories with data" width="1280">
</p>

<p align="center"><a href="README.md">简体中文</a> · <strong>English</strong></p>

<p align="center">
  <a href="https://github.com/runzhengzhen/nuclear-record/tags"><img src="https://img.shields.io/github/v/tag/runzhengzhen/nuclear-record?style=flat-square&amp;label=version&amp;color=7C83D4" alt="Version"></a>
  <a href="docs/cli.en.md"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.10+"></a>
  <a href="handbook/README.md"><img src="https://img.shields.io/badge/docs-Chinese%20%2B%20English-5688B8?style=flat-square" alt="Chinese documentation with English introductions"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-64A58B?style=flat-square" alt="PRs welcome"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64A58B?style=flat-square" alt="License: MIT"></a>
</p>

This project is an **AI-assisted toolkit for fact-checking and data journalism**, developed from the practices of Nanjing University’s Nuclear Record (核真录) platform. Use it to organize research, check sources, analyze data, revise drafts and make charts—and help colleagues pick up where you left off.

Read the guides, use the templates, or ask an AI agent to work through the project with you. **You can create SVG charts directly or compose images locally without installing Adobe software.**

[Quick start](#-quick-start) · [Vision](#-vision) · [What you can do](#-what-you-can-do) · [Reporting in practice](#-reporting-in-practice) · [Contribute to this project](#-contribute-to-this-project) · [Handbook](handbook/README.md)

This introduction, the [agent getting-started guide](handbook/getting-started-with-ai.en.md), [CLI guide](docs/cli.en.md) and [palette guide](standards/palette-library.en.md) are available in English. The remaining guides, templates, chart labels and CLI messages are currently in Chinese; your agent can translate and explain them as you work.

## 🚀 Quick start

Open an agent such as **Codex or WorkBuddy**. Use the copy button at the top right of this text block, then paste it into your conversation:

```text
I'd like to use Nuclear Record: https://github.com/runzhengzhen/nuclear-record . Please read README.en.md and guide me through a task in English. I don't know how to code, so teach me one step at a time and handle any setup or operations you can do for me.
```

Start with something you already need: “Find the original source for this claim,” “Revise this paragraph using the editor's comments,” or “Walk me through a chart using the sample data.” Get something you can check, then work with the agent to fill in gaps and take the next step. You do not need to learn Git or the command line first.

[Getting started with an agent](handbook/getting-started-with-ai.en.md)

### 👀 A sample chart!

This chart uses four rows of **fictional data** to demonstrate Nuclear Record's typography, colors, original logo and separate watermark.

![Sample chart with fictional data, using Nuclear Record's visual standards](docs/assets/example-chart-branded.png)

[Sample data](toolkit/assets/chart-data.example.csv) · [Editable SVG data layer](docs/assets/example-chart.svg) · [Visual standards](standards/visual-standard.md)

<details>
<summary><strong>💻 Download and run it yourself</strong></summary>

If you only need a method or a blank worksheet, open the [handbook](handbook/README.md) or [templates](templates/). To run the tools on your computer, download the repository:

```bash
git clone https://github.com/runzhengzhen/nuclear-record.git
cd nuclear-record
```

You can also [download a ZIP](https://github.com/runzhengzhen/nuclear-record/archive/refs/heads/main.zip), extract it and open the project folder. Core commands require **Python 3.10+** and use only its standard library. Adobe software and AI configuration are not prerequisites.

#### 📂 Create a reporting project and check its status

```bash
python3 nr.py new ../my-story --title "My story"
python3 nr.py status ../my-story
```

This creates a separate `my-story` folder next to the repository, with directories for research, data, drafts, charts and deliverables, plus blank templates. Fill in the [story brief](templates/brief.md), or use the [current draft and handoff notes](handbook/project-lifecycle.md) to resume existing work.

#### 🎨 Generate an SVG from sample data

```bash
python3 nr.py chart \
  --data toolkit/assets/chart-data.example.csv \
  --output ../first-chart.svg \
  --title "Fictional exhibition counts" \
  --source-note "Source: fictional repository sample data, for demonstration only."
```

The output is `first-chart.svg`, next to the repository. It is an editable data-layer draft; the finished example above uses the same data with the full visual treatment. This command supports two groups—`常设展` (permanent exhibitions) and `专题展` (thematic exhibitions)—with integer segment counts from 1 to 5. Keep those group labels in input CSVs. For other charts, ask your agent to write SVG directly. Finished charts also need the required fonts, original logo and watermark. Existing output files are not overwritten.

[CLI guide](docs/cli.en.md) · [SVG and code-based charts](handbook/svg-and-code-charts.md) · [Tools and requirements](docs/code-map.md) · [Agent skill](skills/nuclear-record-workflow/SKILL.md)

</details>

## 🌱 Vision

I hope that one day, journalists and other media professionals will use GitHub to organize their research, manage their sources and collaborate with colleagues, just as engineers use it to manage projects.

As AI agents become more widely used, I believe that day will come. We will witness the day when systemic change in XX media becomes a reality.

## 🧰 What you can do

<p align="center">
  <img src="docs/assets/nuclear-record-features-en.png" alt="Five ways to work with Nuclear Record: sources, data, writing, charts and collaboration" width="960">
</p>

| Task | Methods and tools |
|---|---|
| Collect primary sources and fact-check | Batch-download official pages, PDFs and other source files from a URL list; record access times and file hashes, locate original passages, and track evidence and gaps: [collection methods](handbook/data-and-evidence.md) · [collection commands](docs/cli.en.md#-research-and-charts). |
| Data checks and analysis | Check source references, missing values, units, denominators and categories. Use three-level coding, a six-table collaboration structure and panel-coverage records: [coding guide](handbook/coding-and-collaboration.md) · [data tools](docs/code-map.md#核心工具). |
| Writing and editing | Build outlines, revise drafts, resolve comments individually and keep versions: [writing and review](handbook/writing-and-review.md). |
| Charts and image editing | Write SVG directly, compose images locally, or work with Illustrator and Photoshop: [chart-making methods](handbook/svg-and-code-charts.md). |
| Working with colleagues | Keep track of the current draft, responsibilities, revisions and deliverables. Improve the toolkit through forks and pull requests: [collaboration and handoff](handbook/collaboration-playbook.md). |

Go deeper with [topic-specific measurement rules](handbook/topic-methods.md), [21 color palettes](standards/palette-library.en.md), [layout guidance](standards/color-and-layout.md) and [delivery checks](handbook/delivery.md).

Finished charts follow the specified typography, logo and watermark requirements. The CSV chart command is limited to the two groups and 1–5 count scales described above; agents can create other chart types directly in SVG. Users supply fonts and brand assets they have permission to use.

## 📰 Reporting in practice

### ① [How long from your doorstep to the boarding gate? An analysis of access to 25 airports](https://mp.weixin.qq.com/s?__biz=MzI5NTkwOTU0Ng==&mid=2247495251&idx=1&sn=df4c5ec61cb68ba2f5c4178b1671410c&chksm=ed3c248bfd719681baefa8555fd8c26f9ccb17d900a6f8a01577591137a679946cb8edcfa72b#rd)

The report examines 25 airports, comparing travel times and costs from a central-city railway station by public transport, taxi and car. It also looks at the walk from security to the boarding gate.

The three charts below appeared in the original report. They were made with AI-assisted analysis, scripted chart generation and editing in Illustrator. The chart-making methods, typography, palettes, logo and watermark standards are now documented in this project for use in other reporting.

<table>
  <tr>
    <td width="33%"><a href="docs/assets/airport-public-transport.png"><img src="docs/assets/airport-public-transport.png" alt="Original reporting chart: public transport times from central-city railway stations to airports"></a></td>
    <td width="33%"><a href="docs/assets/airport-taxi-fare.png"><img src="docs/assets/airport-taxi-fare.png" alt="Original reporting chart: estimated taxi fares to 25 airports"></a></td>
    <td width="33%"><a href="docs/assets/airport-transport-comparison.png"><img src="docs/assets/airport-transport-comparison.png" alt="Original reporting chart: public transport versus driving times to 25 airports"></a></td>
  </tr>
  <tr><td align="center">Public transport times</td><td align="center">Estimated taxi fares</td><td align="center">Public transport vs. driving</td></tr>
</table>

Click a chart to view it at full size. [Visual standards](standards/visual-standard.md) · [Illustrator workflow](handbook/illustrator-and-mcp.md)

## 🤝 Contribute to this project

Help improve the guides, templates, fictional examples or tools. Report a problem in an [issue](https://github.com/runzhengzhen/nuclear-record/issues), or submit changes for review through **Fork → branch → pull request**.

Keep real drafts, confidential sources and interview material in separate workspaces with agreed access. This public repository is for methods, templates and tools.

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security policy](SECURITY.md) · [Verification](docs/verification.md) · [Project activity](https://github.com/runzhengzhen/nuclear-record/activity)


---

[Nuclear Record (核真录)](https://jc.nju.edu.cn/info/1031/6471.htm) is a teaching and experimental newsroom at Nanjing University's School of Journalism and Communication, where students practice fact-checking and data journalism. This toolkit is a separate project derived from that practice, bringing together its methods and tools. Thank you to Nanjing University for the education that made it possible.

This project is released under the [MIT License](LICENSE), allowing use, modification, commercial use and redistribution with the copyright and license notices retained. See [NOTICE](NOTICE) for the rights covering third-party fonts, logos, brand assets and reporting images.
