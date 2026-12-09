# 可公开复用的代码入口

核心脚本位于本 Skill 的 `scripts/`，配置接口见 SKILL.md。真实项目数据和原工程整套脚本不随 Skill 分发；不要从本地旧工程批量拷入公开包。

| 任务 | 公开实现 |
|---|---|
| 建表结构／项目骨架 | init_project.py |
| 用户指定公开来源的快照 | collect_sources.py；使用者自己的 URL 清单保留在项目本地 |
| 数据引用与缺失值检查 | validate_dataset.py |
| 双组数量色阶 SVG 草图 | build_chart.py；assets 仅有虚构示例和色板参数 |
| Illustrator 作业保护 | preflight_chart_job.py、job_helpers.jsxinc |
| 导入母版与导出预览 | run_illustrator_jsx.sh、import_svg_to_ai.jsx、export_ai_to_png.jsx |
| PDF／图像 OCR | 仓库 research-code/publishing/ 下两个通用 Swift 脚本；需 macOS |
| 颜色亮度计算 | 仓库 research-code/chart-helpers/color_helpers_excerpt.py |
| 真实 Word 修订标记 | 仓库 research-code/document-review/revision_helpers_excerpt.py；纯文本段落函数，不是通用改稿器 |

仓库 `docs/code-map.md` 给出输入输出与限制。历史工作中的面板、编码、调色、布局和散点思路保留在方法手册；包含真实项目记录的原脚本只留本地。要复用时先从纯函数或通用算法提取，删掉真实输入、结果、路径和稿件，再以虚构数据验证，不能把整套旧脚本直接公开。
