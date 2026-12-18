# 不用 Adobe，也能做图

SVG 本身就是一种可编辑的图形文件。Agent 可以直接编写文字、线条、矩形、路径和分组，再用浏览器预览；不必先装 Illustrator。需要封面合成时，也可以用离线工具输出 SVG、PNG 和分层 PSD。

## 选适合当前工作的方式

| 想完成什么 | 可以怎么做 | 需要准备什么 |
|---|---|---|
| 先跑通一张数据图 | 仓库的 CSV → SVG 命令 | Python 3.10+，无需第三方库 |
| 按自己的数据和版式画图 | 让 Agent 直接写 SVG，逐步修改预览 | 数据、图形要求；正式图另备字体、原版矢量 Logo 和水印 |
| 用鼠标调整 SVG | 在 Inkscape 等 SVG 编辑器中打开 | 自行安装编辑器，并检查字体与导出效果 |
| 批量统计图、复杂数据处理 | 按需要使用 Matplotlib 等绘图库，再导出 SVG | 自行配置相应依赖；这些库不随仓库安装 |
| 图片、文字和装饰合成 | 使用 `layered_artwork.py` 离线输出 | Pillow、图片素材与合法字体 |
| 编辑已有 AI 或使用设计软件功能 | [Illustrator](illustrator-and-mcp.md) 或 [Photoshop](photoshop-and-mcp.md) | 对应软件及配置 |

这里的 SVG 命令和离线合成有仓库内工具；直接编写 SVG 是制作方法。Inkscape、Matplotlib 是可选外部工具，项目不代装，也不保证其每个版本的效果。

## 用四行示例数据做第一张图

在仓库根目录运行，输出文件使用一个尚不存在的路径：

```bash
python3 nr.py chart \
  --data toolkit/assets/chart-data.example.csv \
  --output ../first-chart.svg \
  --title "虚构示例：两家机构的分段项数" \
  --source-note "来源：仓库内虚构示例数据，仅用于演示工具。"
```

用浏览器打开 `first-chart.svg` 即可查看，也能用文本编辑器或 SVG 编辑器继续修改。

这个命令专门演示两组数量色阶：CSV 列为 `label,series,value`，`series` 只能是“常设展”或“专题展”，数量为 1–5 的整数，两组共用刻度。标题最多 30 个字符，标签最多 14 个字符。超出范围应先调整设计或工具，不能把数量截成第五档。脚本不是任意图表生成器，也不会自动加入品牌 Logo 和水印。

## 让 Agent 直接画 SVG

可以把数据和要求交给 Agent：

> 请先读核真录的 SVG 制图方法与视觉规范，用这份数据画一张 SVG。保留原生文字和可编辑图形，列明单位、来源和统计范围。先给我预览，再按反馈修改；输出另存新版本。

先确认图形表达：比较数量、比例、变化还是关系，再确定坐标、排序、标签和尺寸。把数据图形、文字、Logo、水印分组管理。文字用 `<text>`，数据用原生路径或形状；将整张 PNG 嵌入 SVG 不会让数据变得可编辑。

正式核真录图使用[规定字体](../standards/visual-standard.md)、原版完整矢量 Logo 和独立矢量水印。素材需使用者合法提供；不能重打文字或描摹替代 Logo。SVG 默认水印透明度为 `0.05`，父组不再叠加同样透明度。其他适用版式按规范选择。

缺字体或品牌素材时，可以先做清楚的数据草图，并说明缺什么。浏览器预览、编辑器和导出器可能采用不同的替代字体，需逐一核对中文、数字、换行及边界。

## 不启动 Photoshop 的图片合成

复制[离线合成作业示例](../toolkit/assets/layered-artwork.example.json)，填入画布、图片、文字和字体路径，再运行：

```bash
python3 -m pip install -r toolkit/assets/photoshop-pillow-requirements.txt
python3 toolkit/scripts/layered_artwork.py \
  --job /path/to/layout.json \
  --output-dir /path/to/new-delivery
```

父目录需已存在，输出目录必须是新目录。工具生成 `artwork.svg`、`artwork.png`、`artwork.psd`、`preview.png` 和 `manifest.json`，不启动 Adobe 或 MCP。

图片层需为与画布同尺寸的 PNG／JPEG，事先完成缩放和定位。SVG 保留原生文字，但图片仍是嵌入的位图；PSD 保留栅格图层，文字也已栅格化。二者都不能称为全矢量或 Photoshop 可编辑文字。工具不自动换行、不嵌入字体，也不自动转换 CMYK。完整参数见 [Photoshop 手册中的离线工具说明](photoshop-and-mcp.md#离线封面与图层交付代码)。

## 交付前检查

核对数据、比例、单位、分母、图例和来源，再看实际阅读尺寸下的文字、留白、Logo 与水印。保存可编辑 SVG 和对应预览；需要印刷时另核对色彩配置。选择 SVG 路线不要求再经过 Illustrator，最终是否可用取决于内容与导出检查。
