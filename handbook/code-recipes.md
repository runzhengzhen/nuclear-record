# 可公开复用的代码入口

项目命令为根目录 `nr.py`，核心脚本位于 `toolkit/scripts/`，配置接口见项目 `docs/cli.md`。真实项目数据和原工程整套脚本不随公开项目分发；不要从本地旧工程批量拷入公开包。

| 任务 | 公开实现 |
|---|---|
| 新建完整本地选题／接续记录 | nr.py new、status、handoff、delivery；旧 init_project.py 保留为单个图表作业骨架 |
| 用户指定公开来源的快照 | collect_sources.py；使用者自己的 URL 清单保留在项目本地 |
| 数据引用与缺失值检查 | validate_dataset.py |
| 直接编写 SVG、运行示例与离线合成 | [SVG 与代码制图](svg-and-code-charts.md) |
| 双组数量色阶 SVG 草图 | build_chart.py；assets 仅有虚构示例和色板参数 |
| Illustrator 作业保护 | preflight_chart_job.py、job_helpers.jsxinc |
| 导入母版与导出预览 | run_illustrator_jsx.sh、import_svg_to_ai.jsx、export_ai_to_png.jsx |
| Photoshop MCP／包内执行器、内容识别填充和合成 | [Photoshop 手册](photoshop-and-mcp.md)；photoshop_mcp.mjs、photoshop_compose.jsx |
| 本地纹理补片 | photoshop_patches.py；供体、镜像、蒙版和羽化 |
| 离线分层 PSD、文字 SVG、预览与字体清单 | layered_artwork.py；可选透明素材描边／阴影，Pillow 依赖 |
| AI 对象／混合字体／水印祖先属性清单 | inspect_illustrator.jsx；[使用与限制](illustrator-and-mcp.md) |
| 按字体映射另存 AI | replace_illustrator_fonts.jsx；保留未映射的标题／正文字体 |
| 多图总览与选图清单 | contact_sheet.py；明确输入、顺序和标签，Pillow 可选依赖 |
| PDF／图像 OCR | 仓库 toolkit/history/publishing/ 下两个通用 Swift 脚本；需 macOS |
| 颜色亮度计算 | 仓库 toolkit/history/chart-helpers/color_helpers_excerpt.py |
| 保留可编辑文字的字形边界对齐 | 仓库 toolkit/history/chart-helpers/branding_helpers_excerpt.jsxinc；临时副本转曲量取边界，原文本只移动 |
| 真实 Word 修订标记 | 仓库 toolkit/history/document-review/revision_helpers_excerpt.py；纯文本段落函数，不是通用改稿器 |

仓库 `docs/code-map.md` 给出输入输出与限制。历史工作中的面板、编码、调色、布局和散点思路保留在方法手册；包含真实项目记录的原脚本只留本地。要复用时先从纯函数或通用算法提取，删掉真实输入、结果、路径和稿件，再以虚构数据验证，不能把整套旧脚本直接公开。
