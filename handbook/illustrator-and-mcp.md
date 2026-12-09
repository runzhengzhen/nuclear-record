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
