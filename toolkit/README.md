# 核真录工具集

- scripts/：来源快照、数据检查、SVG 草图、Illustrator 预检与导入导出、Photoshop MCP／包内执行器及分层合成、离线分层 PSD／文字 SVG 交付、AI 对象检查与字体映射、多图总览；图像辅助工具另需可选 Pillow，其他 Python 核心仅标准库。
- assets/：机器可读规范参数、作业模板与明确标记的虚构示例。
- history/：通用 OCR、颜色亮度、受限 Word 修订函数；没有真实项目数据。

Photoshop 的配置、请求、合成作业示例及锁定依赖清单位于 assets/；不包含 node_modules、商业软件或真实图片。[安装与调用](../handbook/photoshop-and-mcp.md) 说明标准 MCP、direct JSX、分层 PSD／PNG 合成，以及离线 PSD／SVG／清单导出。

不依赖 Adobe 的方法见 [SVG 与代码制图](../handbook/svg-and-code-charts.md)。项目入口为根目录 nr.py，工具也可单独调用。具体输入输出和依赖见 [代码地图](../docs/code-map.md)。真实输入和输出放在用户自己的本地工作区，原件保持不变。
