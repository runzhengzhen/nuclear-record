# SVG 与离线制图

SVG 是可编辑的图形文件。Agent 可以直接编写文字、线条、形状和路径，用浏览器预览，再按反馈修改，无需安装 Adobe。

## 先选合适的方式

| 要做什么 | 方式 |
|---|---|
| 跑通第一张示例图 | 仓库的 CSV → SVG 命令 |
| 按自己的数据与版式画图 | 让 Agent 直接编写 SVG |
| 用鼠标调整图形 | 在 Inkscape 等 SVG 编辑器中打开 |
| 图片、文字和装饰合成 | 使用离线工具输出 SVG、PNG、PSD |
| 编辑现有 AI 或使用专业修图功能 | [Illustrator](illustrator-and-mcp.md) · [Photoshop](photoshop-and-mcp.md) |

Inkscape、Matplotlib 等是可选外部工具，按需要自行配置，不随仓库安装。

## 第一张 SVG

在仓库根目录运行，输出使用一个尚不存在的路径：

```bash
python3 nr.py chart \
  --data toolkit/assets/chart-data.example.csv \
  --output ../first-chart.svg \
  --title "虚构示例：两家机构的分段项数" \
  --source-note "来源：仓库内虚构示例数据。"
```

用浏览器打开输出即可查看。这个命令专用于两组数量色阶：列为 `label,series,value`，系列只能是“常设展”或“专题展”，数量为 1–5 的整数。标题最多 30 字符，标签最多 14 字符。它生成数据层，不自动加入 Logo 和水印。

其他图表可以直接这样交给 Agent：

> 按核真录视觉规范，用这份数据制作 SVG。保留原生文字和可编辑图形，标明单位、范围与来源，先给我预览，再按反馈修改。输出另存新版本。

先确定比较数量、比例、变化还是关系，再选择图形、坐标和标签。将整张 PNG 嵌入 SVG 不会让数据变得可编辑。字体与品牌素材按[视觉规范](../standards/visual-standard.md)准备，颜色和留白可参考[色卡库](../standards/palette-library.md)与[配色方法](../standards/color-and-layout.md)；缺素材时先做草图并说明。

## 离线合成图片与文字

准备[作业配置](../toolkit/assets/layered-artwork.example.json)、同画布尺寸的 PNG／JPEG 和合法字体，然后运行：

```bash
python3 -m pip install -r toolkit/assets/photoshop-pillow-requirements.txt
python3 toolkit/scripts/layered_artwork.py --job /path/to/layout.json --output-dir /path/to/new-delivery
```

输出目录必须是新目录，父目录需已存在。工具生成 `artwork.svg`、`artwork.png`、`artwork.psd`、`preview.png` 和 `manifest.json`，不启动 Photoshop 或 MCP。

SVG 保留文字，但图片仍是位图；PSD 保留栅格图层，文字也已栅格化。工具不自动换行、嵌入字体或转换 CMYK。配置参数与其他图像工具见[工具说明](https://github.com/runzhengzhen/nuclear-record/blob/main/docs/code-map.md)。

最终核对数据与图例，按实际阅读尺寸检查文字、品牌素材和边界，保存可编辑源文件及对应预览。SVG 路线不要求再经过 Illustrator。
