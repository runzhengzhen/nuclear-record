# Illustrator、MCP 与脚本

本页说明 Illustrator 通道；图片处理、合成和分层 PSD 可使用本机已有的 [Photoshop MCP 集成](photoshop-and-mcp.md)。按任务选工具，共用核真录视觉规范。

## 历史实际路径

机场制作记录确认 `osascript → Adobe Illustrator 2022 → ExtendScript`。后续文博机器运行过 Illustrator 2020 / 24.3.0。它们不是同一个安装版本，不能硬称本机总有 2022。

社区 [ie3jp/illustrator-mcp-server](https://github.com/ie3jp/illustrator-mcp-server) 曾评估但未作为机场成品通道。官方 Illustrator MCP 与社区工具的当前系统要求应查其当前文档；本仓库不固定其工具数或宣称旧版本兼容。

有 MCP 时，先发现可调用工具并读取说明，确认连接应用、当前文档和读写能力。先做只读对象检查，再执行小范围修改；不要因为工具名含 Illustrator 就假设支持任意版本。连接密钥放本地凭据，不进 `SKILL.md` 或 git。

## 可复用自动化

每张图先复制 [逐图作业与审阅记录](../templates/chart-review.md)，记录实际字体、配色、Logo、水印和分层验收结果；不是只勾选“符合规范”。新选题工作区已附一份空模板。

1. 新建独立作业目录。复制 `toolkit/assets/chart-job.example.json`，将路径设为相对 job 文件或绝对路径。
2. 先用 `preflight_chart_job.py` 检查数据、SVG、规范/Logo 母版、样图、字体名、来源说明和输出路径。`allow_overwrite` 固定为 false；用新文件名修订。
3. 检查 Illustrator 没有未保存文档。不要关闭、另存或修改用户预先打开的文档。核心 JSX 在发现作业输入已打开时拒绝继续。
4. 用明确的 `ILLUSTRATOR_APP` 运行 runner。若不传，尝试 2022 标准安装路径；不存在即退出，不自选别的版本。
5. 母版只读检查。若 Logo 尚未命名，先另存工作副本并给完整矢量组合唯一名称，在 job 中填写，不在原规范文件上直接改名保存。
6. 导入复制 Logo 与可选水印，保存新的 AI。脚本只是素材拼装，不会自动达到最终美术版式；字体、对齐、颜色、留白及图例仍需看图调整。
7. 输出 AI 后做 `--stage export` 预检并导出 PNG。导出器保留已打开的文档；对脚本自己打开的文档不保存更改地关闭。改字体也只另存。

核心 JSX 接收受限 JSON：不执行配置中的表达式。图表 job 中禁止同一输入/输出路径，PNG 导出要求新文件。`expected_artboard_pt` 检查实际画板，避免 SVG 像素与 AI 点数换算造成尺寸误报。

当前通用导入器从 `master_ai` 同一文档复制命名 Logo 和可选水印；`standard_ai` 目前只在预检中核对存在，不自动充当另一个复制来源。若两种对象来自不同原件，先在新的工作母版中复制组合并命名，不能填写两个路径就认为程序已自动合成。`watermark_group_name` 为空就不会加入水印；填写时导入器把所选组设为 5%，不会自动缩放、定位、裁切或检查父组叠乘。这个拼装结果仍要按本轮 [水印版本](../standards/visual-standard.md) 调整，不能冒充完整正式成品。

历史 `create_chart.jsx` 中用于保留可编辑文字的对齐办法已提取为 `toolkit/history/chart-helpers/branding_helpers_excerpt.jsxinc`：临时副本转曲量取字形边界，再移动原文本。它不包含真实数据，也不自动运行；新作业先检查字体与当前稿。

Windows 或其他自动化桥接可沿用相同 job 和验收要求，但本轮没有测试，不能报告已支持。本轮亦未在用户 Illustrator 内生成新成品；历史应用成功记录与本次纯代码测试分开。

## 对象检查与字体副本

2026-12-10 对照历史规范复核、母版检查和旧模板字体替换脚本后，补入两个通用入口，仍通过现有 runner 执行。分别复制 [检查配置](../toolkit/assets/illustrator-inspect.example.json) 或 [字体映射配置](../toolkit/assets/illustrator-font-map.example.json) 到本地，按本轮填写路径；这两种作业不使用导入／导出的 `preflight_chart_job.py` 配置结构。

```bash
ILLUSTRATOR_APP="/path/to/Illustrator.app" zsh toolkit/scripts/run_illustrator_jsx.sh toolkit/scripts/inspect_illustrator.jsx /path/to/inspect.json
ILLUSTRATOR_APP="/path/to/Illustrator.app" zsh toolkit/scripts/run_illustrator_jsx.sh toolkit/scripts/replace_illustrator_fonts.jsx /path/to/font-map.json
```

[inspect_illustrator.jsx](../toolkit/scripts/inspect_illustrator.jsx) 只打开明确的 AI，读取后不保存地关闭；输入已在应用打开时停止，由用户决定如何处理。它记录所有画板、顶层图层状态、逐文字框的字体／字号／填色及字符数、读取失败数、命名组及顶层组的透明度和祖先透明度、路径填色统计、置入／栅格对象数，可选记录已安装字体名称、族和字重。混合字体逐字检查，不用整段首字字体冒充全部字体；无法读到的字符明确计数。实际报告含稿中文字，应留本地，输出 JSON 必须是新文件。

对象清单不是自动品牌判定：未自动核对 Logo 是否为正确母版、描边或渐变的视觉效果、实际裁切、文字是否溢出、每个未命名子组或父子透明度的最终渲染效果。按报告定位对象，再与原 Logo、水印版本和实际导出图核对。

[replace_illustrator_fonts.jsx](../toolkit/scripts/replace_illustrator_fonts.jsx) 按 `font_map` 中的“旧 PostScript 名称 → 新 PostScript 名称”逐字替换，标题、正文分别映射，其他字体不变。所有目标字体先核实安装，随后收集实际匹配的字符；没有匹配项或属性不可读取时停止，不另存空结果。不自动恢复遗失字体的原始名称；若应用已替换缺字或字体，先检查实际对象与来源。锁定对象等修改失败时关闭本次打开的工作文档，不保存到原件。成功另存新 AI 并关闭自己的副本，保留其他已打开文档和原活动文档。输出存在即拒绝，不接受覆盖。

换字体可能改变行宽、换行和字形边界，不能把另存成功当作版式验收。保存失败可能留下部分输出，先检查并换新路径；不自动重试。两个新脚本已用虚构应用对象检查混合字体、映射、已有输入／输出保护和失败清理，本轮未在 Illustrator 内重新运行。独立 Skill 包使用 `scripts/` 路径，本文命令去掉 `toolkit/` 前缀。
