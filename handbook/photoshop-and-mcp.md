# Photoshop 与 MCP

2026-12-09，维护者明确把本机已经使用的 Photoshop MCP 纳入核真录后续制图可选工具。遇到图片处理、局部修饰、抠图与合成、封面排版、分层 PSD 交付等任务时，先检查它能否满足本轮需要；不必每次重新询问是否可以考虑 Photoshop。

## 已有依据与实际通道

本地安装记录是社区项目 [alisaitteke/photoshop-mcp](https://github.com/alisaitteke/photoshop-mcp)，包名 `@alisaitteke/photoshop-mcp`，检查时版本为 `1.7.38`，对应本机 Photoshop 2021。这是一次本机安装与使用记录，不保证其他版本或操作系统已经测试。

本机有两种调用方式：

- 标准 MCP 客户端以 stdio 启动服务，先 `listTools` 读取实际工具及参数，再执行被支持的诊断或任务。
- 本地代码直接调用该已安装包的 `MacOSExecutor`，指定 Photoshop 应用路径后执行 JSX。当天留存的实际修图记录采用这条路径，并留下分层 PSD 和预览。

两种通道分别记录。使用 MCP 包内执行器，不等于当次已经通过标准 MCP 服务成功调用。最初整理只读核对安装、适配代码与工作记录；归并代码时进一步通过新桥接只读读取到 Photoshop `22.4.2` 和文档数，没有修改、保存或关闭文档。实际修图与完整工具能力未因此重新验收。会话内未直接展示 Photoshop 工具，也不能据此认定本机集成未安装。

## 已并入的可复用代码

当天适配代码已去除私人路径与作业素材，整理为 [photoshop_mcp.mjs](../toolkit/scripts/photoshop_mcp.mjs)。它包含标准 MCP 客户端、诊断、任意已公布工具调用及包内 `MacOSExecutor` 执行通道。没有捆绑第三方 `node_modules`；[依赖清单](../toolkit/assets/photoshop-runtime/package.json) 和 [锁文件](../toolkit/assets/photoshop-runtime/package-lock.json) 固定当天版本及依赖树，可在自己的本地运行目录安装。

另保留 [只读 JSX 探测](../toolkit/scripts/photoshop_probe.jsx)，以及从当天局部图层合成脚本改写的 [通用合成 JSX](../toolkit/scripts/photoshop_compose.jsx)：复制底图、叠加本地 PNG／JPEG 图层、可选裁切，另存分层 PSD 与 PNG。原人物、修图坐标、脸部判断、私有照片和真实结果不公开。这是图层合成方法，不能声称自动完成人像修复或任意抠图。

当天的内容识别填充也作为可选 `fill_regions` 保留，复制工作图层后按传入多边形填充；[纹理补片生成器](../toolkit/scripts/photoshop_patches.py) 保留原 Python 方法中的供体裁切、可选镜像、缩放、多边形蒙版、羽化和合成预览，修正蒙版不能让供体外透明区域变成黑块的边界。两者都是按输入选区工作的局部编辑，不包含人名、原图或人物判断逻辑。

### 配置与安装

需 Node.js 18+、macOS 和合法安装的 Photoshop。下面在公开仓库外准备配置和依赖；`npm ci` 会联网安装第三方包，不因读取本页自动执行。

```bash
mkdir -p /path/to/local-photoshop/photoshop-runtime
cp toolkit/assets/photoshop-runtime/package*.json /path/to/local-photoshop/photoshop-runtime/
npm ci --prefix /path/to/local-photoshop/photoshop-runtime
cp toolkit/assets/photoshop-config.example.json /path/to/local-photoshop/config.json
```

编辑 [配置示例](../toolkit/assets/photoshop-config.example.json) 的真实 `install_dir`、`app_path`、`app_name` 和 `mcp_home`。配置路径相对配置文件解析；已有本机安装可直接填写其目录，无需重装。指定 `node_path` 时使用实际 Node 可执行文件，否则沿用当前进程 Node。

```bash
# 仅文件和版本检查；不导入第三方代码、不启动 Photoshop
node toolkit/scripts/photoshop_mcp.mjs doctor --config /path/to/local-photoshop/config.json
# 启动服务，列出当前工具和 schema；再按实际参数调用
node toolkit/scripts/photoshop_mcp.mjs list --config /path/to/local-photoshop/config.json
node toolkit/scripts/photoshop_mcp.mjs ping --config /path/to/local-photoshop/config.json
node toolkit/scripts/photoshop_mcp.mjs call --config /path/to/local-photoshop/config.json --request /path/to/request.json
# 明确使用包内原生执行器；probe 只读取应用版本和文档数
node toolkit/scripts/photoshop_mcp.mjs probe --config /path/to/local-photoshop/config.json
node toolkit/scripts/photoshop_mcp.mjs direct --config /path/to/local-photoshop/config.json --script /path/to/reviewed.jsx
```

[调用请求示例](../toolkit/assets/photoshop-ping.example.json) 只演示 `name` 和 `arguments` 格式。`call` 先检查工具确实已公布，但不替用户审查任意参数或证明调用只读。`direct` 只执行明确指定的本地 JSX，不自动回退到另一通道，也不沙箱化脚本。

### 复用图层合成

复制 [合成作业示例](../toolkit/assets/photoshop-compose.example.json) 到本地，填入自有底图、图层、名称、裁切及新输出路径，先创建输出目录。示例只有虚构文件名与坐标。`crop_px` 可删除或设为 null；指定时采用像素边界 `[left, top, right, bottom]`。

```bash
node toolkit/scripts/photoshop_mcp.mjs compose --config /path/to/local-photoshop/config.json --job /path/to/compose.json --check-only
node toolkit/scripts/photoshop_mcp.mjs compose --config /path/to/local-photoshop/config.json --job /path/to/compose.json
```

作业路径相对作业 JSON 解析；底图可为 PNG／JPEG／PSD，叠加图层限单幅 PNG／JPEG。每个叠加图层保持 Photoshop 复制时的默认位置，不从虚构示例推断实际对齐、缩放或蒙版。输出须不存在，符号链接别名、重复输入、非法裁切会被拒绝；裁切是否超出实际画布由 JSX 再检查。脚本只关闭自己打开的输入，遇到输入在应用中有未保存修改则停止，新工作副本留在应用中。PSD 和 PNG 逐个保存，不保证原子输出；失败或超时先检查已有输出与工作副本，修订时换新文件名。

内容识别填充可使用 [独立虚构示例](../toolkit/assets/photoshop-fill.example.json)，调用方式仍为 `compose --job`。填充在叠加图层与裁切之前，操作当前像素图层的副本；复杂 PSD 的文字、智能对象、锁定层等须先检查，不保证任意活动图层可直接填充。每个 `fill_regions` 项填写 `polygon_px`、`layer_name`、可选 `expand_px`／`feather_px`。这是会改图像内容的操作，不用于悄悄改动新闻证据。

生成供体纹理补片另用 [补片示例](../toolkit/assets/photoshop-patches.example.json)，每个补片保留与底图等大的透明画布，方便传给 `compose`；仍须检查 Photoshop 中的实际图层位置。Pillow 依赖按需在本地环境安装，锁定的 [可选依赖](../toolkit/assets/photoshop-pillow-requirements.txt) 对应本轮测试环境，需 Python 3.10+。

```bash
python3 -m pip install -r toolkit/assets/photoshop-pillow-requirements.txt
python3 toolkit/scripts/photoshop_patches.py --job /path/to/patches.json
```

补片输出拒绝覆盖，所有几何参数先检查再写文件；输出多张图仍非原子事务。保留原件，人工检查蒙版、色差和边缘，不能把补片合成成功当作像素未改变或新闻真实性检查。为了兼容本机 Photoshop 2021，JSX 返回普通字符串，由 Node 包装为 JSON；不依赖 ExtendScript 中不存在的原生 `JSON` 对象。

标准 MCP 的 `call` 与任意 `direct` JSX 可能产生真实修改；合成专用保护不适用于任意第三方工具。桥接会清理 MCP 连接，不自动重试、不杀死 Photoshop。离线行为测试覆盖路径保护、MCP 错误／清理／分页、通道区分及虚构对象中的图层保留；实际应用验证另在 [验证记录](../templates/chart-review.md) 记录。Skill 包使用同源 `scripts/` 和 `assets/` 路径，本文命令的 `toolkit/` 前缀在独立包中去掉。

标准 MCP 服务枚举在本轮实机检查中停在依赖加载，已中断，不算实机连接成功；当天实际使用且本轮只读复验成功的是包内执行器。CLI 对 MCP 通道采用独立工作进程，父进程按配置时限回收该工作进程及其 stdio 服务，覆盖第三方导入阻塞时普通计时器无法响应的情况。它不会终止 Photoshop；超时后应用动作仍可能已执行，先检查再决定下一步。

## 离线封面与图层交付代码

继续核对当天封面制作代码后，补入 [layered_artwork.py](../toolkit/scripts/layered_artwork.py) 和 [虚构作业结构](../toolkit/assets/layered-artwork.example.json)。原实现中的分层 PSD 写出、原生文字 SVG、缩略预览、字体与图层清单，以及透明素材描边／阴影方法已经参数化。原作品的专属装饰、人物缩放比例、照片、标题、字体文件和色卡不随代码公开，也不成为核真录默认样式。

此工具只用可选 Pillow 依赖，离线运行，不启动 Photoshop 或 MCP；与上面的应用内 JSX 合成分别使用：

```bash
python3 toolkit/scripts/layered_artwork.py --job /path/to/layout.json --output-dir /path/to/new-delivery
```

作业里的图片与字体路径相对作业 JSON；输出目录由命令明确指定，必须不存在，父目录须已创建。输出为 `artwork.psd`、`artwork.svg`、`artwork.png`、`preview.png` 和 `manifest.json`。先检查素材和渲染参数，完成编码后才创建新目录；多文件落盘仍非原子事务，失败后检查已有目录，换新路径，原件保持只读。

- `width`、`height` 是画布像素，`background` 是不透明 `#RRGGBB`。单张画布最多 1600 万像素；脚本在内存组装文件，复杂大图宜改用 Photoshop 原生工程。
- `layers` 按从下到上排列。每项填写 `name`、`path`，输入限单帧 PNG／JPEG，必须与画布等大；缩放、定位与裁切在输入素材阶段完成。透明 PNG 保留 alpha，不自动抠图。
- 可选 `sticker` 只给已有透明素材加描边与阴影，参数为 `outline_px`、`outline_color`、`shadow_blur_px`、`shadow_color`、`shadow_opacity_percent`、`shadow_dx`、`shadow_dy`。例如半径 3、白描边、黑影、模糊 6、透明度 20%、偏移 `(2, 4)`；颜色及效果由本轮决定，不默认启用。半径不超过 100，偏移限 ±1000；效果仍在原画布内，靠边内容可能被裁掉，先留出边距。
- `texts` 位于全部图片层上方，逐项填写层名、单行文字、左上角 `x/y`、像素字号 `size`、合法本地 `font_path`、真实 `font_family`、`font_weight` 和十六进制 `color`；不自动换行、排版或嵌入字体。字体集合读取第 0 字面，其他字面须先提供对应字体文件。文字超出画布会停止。
- PSD 为 RGB/8、普通混合的栅格图层，支持透明度及中文图层名；文字各自成层但已栅格化，不能当作 Photoshop 可编辑文字。SVG 保留 `<text>` 和字体属性，图片与可选描边效果作为 PNG 嵌入，并非全矢量。SVG 的字体替换、字距和基线在不同编辑器可能变化，须与 PNG 对照。
- 清单记录文字、位置、字重、字体文件名及哈希、图层顺序、素材哈希和透明边界，方便本地接续。实际字体族名与文件是否匹配由使用者核对，不因填写了族名便宣称字体正确。文件没有嵌入 ICC 配置，也未转换 CMYK；正式交付另核对颜色管理。

本次用虚构像素层完成离线行为检查，并由 Pillow 独立读取 PSD 合成预览和图层核对像素、顺序与透明度；检查 SVG 原生文字和字符转义、字体清单、原件与已有输出保护。没有在 Photoshop 中重新验收这批离线导出文件，不将编码成功写成应用验收或用户定稿。

## 任务开始时

1. 读取本轮输入、要求与实际应用版本。查本机集成位置或当前 MCP 工具；先读工具 schema，不沿用宣传中的固定工具数量。
2. 标准 MCP 可用时先做只读连接、版本和文档状态检查。需要用已有本地执行器时，先阅读当前适配代码，确认应用路径、输入、输出及脚本行为；不要直接运行包含旧人物、文件名或坐标的历史作业。
3. 原件保留，选择明确的工作副本或新文档，输出用新路径。不要关闭或修改用户其他未保存文档。调用超时后先查应用和输出状态，不能盲目重复一次可能已经执行的修改。
4. 记录实际通道、应用／包版本、输入与输出；检查实际预览、最终像素尺寸、颜色模式、色彩配置、透明度和图层。保留本轮要求的可编辑 PSD 与导出图，不把扁平预览当作分层源文件。

本地适配中曾设置 `PHOTOSHOP_PATH`、`PHOTOSHOP_MCP_HOME`、`ANALYTICS_DISABLED=1`、`PSMCP_UPDATE_CHECK=0`。这些只是当次进程配置记录，复用前检查安装版本的实际支持，不把它们当成已完成网络行为审计。本机路径、缓存、真实照片和任务脚本仍保存在仓库外；不将包内依赖整份复制到公开项目。

## 与核真录制图配合

Photoshop 处理像素素材、合成和封面，Illustrator 继续用于需要矢量对象与可编辑数据图形的工作。按本轮输出决定单独使用或串联两者；要求 AI／SVG 时保留相应矢量源，不能把位图重新嵌入就视为满足可编辑矢量交付。

两种应用共用 [视觉规范](../standards/visual-standard.md)、[色卡库](../standards/palette-library.md) 和 [逐图审阅模板](../templates/chart-review.md)。继续核对实际字体与字号、Logo 完整性、水印父子透明度、位置比例、裁切和阅读尺寸；不能因换到 Photoshop 就换一套审美规则。

新闻照片、原始截图和证据图保留原始版本与处理记录。修饰不能改变需要核查的事实、数值、标签或证据含义；合成、示意和新闻证据分别标明。程序返回成功、图层可编辑、目视检查和用户确认是不同状态。
