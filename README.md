<p align="center">
  <img src="docs/assets/nuclear-record-hero.png" alt="小甄与核真录：用数据，讲故事。" width="1280">
</p>

# 核真录 · 数据新闻项目

面向核真录的研究、写作、制图与协作项目。把过去实际工作中的方法、编辑和视觉规范、可复用代码、版本决定与接力方式放在同一个长期维护的工程中。

可以直接阅读手册、用命令行建立选题、调用工具制作和检查成果，也可以通过 Skill 让助手参与工作。真实数据、稿件和本地聊天保存在独立的选题工作区。

## 从项目开始

```bash
git clone https://github.com/runzhengzhen/nuclear-record.git
cd nuclear-record
python3 nr.py new /path/outside/repository/my-story --title '新选题'
python3 nr.py status /path/outside/repository/my-story
```

Python 3.10+，项目核心仅用标准库，无需先安装 Skill 或全部历史依赖。创建时生成空白模板、目录与待开始状态，不采集数据、不打开 Adobe，也不改旧工程。

| 现在要做什么 | 入口 |
|---|---|
| 熟悉项目定位与工作阶段 | [项目说明](docs/project.md)、[工作手册](handbook/README.md) |
| 开新选题、继续旧任务 | [选题与接续](handbook/project-lifecycle.md)、[命令行](docs/cli.md) |
| 采集、核验、编码与分析 | [资料和分析](handbook/research-methods.md)、[数据与来源](handbook/data-and-evidence.md) |
| 写稿、落实批注、与同事协作 | [写稿与审阅](handbook/writing-and-review.md)、[协作方法](handbook/collaboration-playbook.md)、[配套媒体工作台](https://github.com/runzhengzhen/media-workbench) |
| 做正式图或改颜色、布局 | [规范入口](standards/README.md)、[字体、Logo 与水印细则](standards/visual-standard.md)、[Illustrator 与 MCP](handbook/illustrator-and-mcp.md) |
| 用 Photoshop 修图、合成或做封面 | [Photoshop MCP 与本机使用记录](handbook/photoshop-and-mcp.md) |
| 找以前提供或使用过的色卡 | [历史色卡库与色块预览](standards/palette-library.md)，含参考、指定方案与历史版本 |
| 挑图、整理版本、打包或交接 | [成果与归档](handbook/versions-and-delivery.md)、[交付检查](handbook/delivery.md) |
| 查曾经确定的要求 | [要求去向对照](docs/requirements-map.md)、[决定沿革](handbook/decision-history.md)、[方法案例](handbook/cases.md) |
| 直接用编码、六表协作和审阅结构 | [结构说明与空模板](handbook/coding-and-collaboration.md) |
| 找可运行的工具和代码 | [代码地图](docs/code-map.md)、[源码复用去向](docs/reuse-review.md)、[toolkit](toolkit/README.md) |
| 让助手调用项目 | [Skill 接口](skills/nuclear-record-workflow/SKILL.md) |

## 项目结构

```text
nuclear-record/
├── nr.py                 项目命令行
├── nuclear_record/       本地选题、状态、接力和交付工具
├── handbook/             研究、写作、协作、版本和操作手册
├── standards/            核真录编辑与视觉规范、配色和版式
├── toolkit/              核心脚本、通用历史摘录和虚构示例
├── templates/            选题、大纲、来源、编码、审阅模板
├── skills/               助手使用接口
├── docs/                 项目使用、代码、复查与发布范围
├── tests/                核心行为和原件保护验证
└── tools/                索引、发布检查和 Skill 打包
```

## 制图工具仍可单独使用

```bash
python3 nr.py chart --help
python3 nr.py check-data --help
python3 nr.py preflight --help
python3 nr.py doctor
```

历史实际 Illustrator 通道为 `osascript → Illustrator → ExtendScript`；机场和后续文博用过不同版本。MCP 可以接入，但仓库没有附已验证的 Illustrator MCP 服务器。正式图须自行提供合法使用的规范 AI、原始矢量 Logo、成熟样图和字体，工具返回成功后仍需目视验收。

## 历史经验如何进入项目

把研究、编辑与制图中的可复用方法整理进手册，并区分规则、实现和实际验收；不把“完成”文件名当用户确认。私人协作记录及其规模、清单和指纹保留在仓库外，公开的验证边界见 [方法整理说明](docs/history-review.md)。

保留原件、另存修订。旧工程不强制迁移，新建目录不继承旧任务的采集或覆盖许可。详细公开边界见 [发布范围](docs/publication-scope.md)。

这是个人整理的核真录工作项目，非机构官方发行。作者持有版权的代码、说明、示例和模板允许个人非商业使用；商用、再分发需事先书面授权，见 [LICENSE](LICENSE)；Logo、品牌母版、商业字体和外部资料权利见 [NOTICE](NOTICE)。
