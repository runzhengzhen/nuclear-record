# 命令行使用

**简体中文** · [English](cli.en.md)

在仓库根运行 `python3 nr.py --help`。核心 Python 仅需标准库；OCR 与图像工具按各自环境配置。所有真实选题目录应在公开仓库外。

## 新建与接续

```bash
python3 nr.py new /path/to/my-story --title '我的选题'
python3 nr.py status /path/to/my-story
python3 nr.py handoff /path/to/my-story --done '完成来源核对' --next '从当前稿继续处理待核项' --unresolved '仍需核对的内容' --input '本地当前稿版本'
```

`new` 只接受不存在的新目录，现有项目拒绝覆盖。它创建数字前缀分区、空表头模板、作业配置和 `.nr/project.json`。状态记录初始待开始；使用者根据实际完成情况填写状态和依据，工具不推断用户已经确认。

新工作区还包含逐项目编码、面板可比性与缺口、批注落实、逐图作业与审阅，以及从 schema 生成的六表协作空 CSV。字段及使用方法见 [资料与分析](../handbook/research-methods.md)。这些都没有真实数据，不会读取或迁移旧工作簿。

`handoff` 另存时间戳接力记录；不改稿、不变更阶段状态。`status` 只读指定目录，不扫描其他工程。

## 研究与制图

```bash
python3 nr.py collect /path/to/source-list.json --output /path/to/new-snapshot
python3 nr.py check-data --observations /path/to/observations.csv --sources /path/to/sources.csv
python3 nr.py chart --data /path/to/chart-data.csv --output /path/to/chart.svg --title '图表标题' --source-note '外部来源与口径'
python3 nr.py preflight --job /path/to/chart-job.json
```

这些命令转交 `toolkit/scripts/` 的已有接口，`--help` 查看精确参数。collect 会联网，只抓指定清单；其他命令不自动采集。`chart` 输出可编辑 SVG 数据层，限“常设展／专题展”两组和 1–5 的整数；不自动加入品牌素材。其他图形可让 Agent 直接编写 SVG，见[SVG 与代码制图](../handbook/svg-and-code-charts.md)。新工作区的字段模板没有真实观察表，要先准备并核验当前数据。

需要 Adobe 编辑时，macOS Illustrator 使用独立 runner，应用路径显式指定：

```bash
ILLUSTRATOR_APP='/path/to/Illustrator.app' toolkit/scripts/run_illustrator_jsx.sh toolkit/scripts/import_svg_to_ai.jsx /path/to/chart-job.json
python3 nr.py preflight --job /path/to/chart-job.json --stage export
ILLUSTRATOR_APP='/path/to/Illustrator.app' toolkit/scripts/run_illustrator_jsx.sh toolkit/scripts/export_ai_to_png.jsx /path/to/chart-job.json
```

## 交付清单

```bash
python3 nr.py delivery /path/to/my-story 05_审阅与交付/AI/chart-v1.ai 05_审阅与交付/PNG/chart-v1.png --output 05_审阅与交付/delivery-v1.json
```

只读取指定文件并另存哈希清单，不修改原件，不上传或打包。拒绝重复文件、目录外文件／符号链接和已有输出。清单状态是“未由本工具核验”，事实、视觉与用户确认另行记录。

`python3 nr.py doctor` 只报告工具位置与 Python 版本，不安装依赖、不打开应用、不验证当前 MCP 或字体。完整行为边界见 [验证范围](verification.md)。
