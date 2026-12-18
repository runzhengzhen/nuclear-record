# Photoshop：连接与合成

Photoshop 用于图片处理、封面与分层合成。不需要应用内编辑时，直接用[离线制图](svg-and-code-charts.md)。

## 安装与连接

需要 Node.js 18+、本地配置及第三方包。包内原生执行器还需要 macOS 与已安装的 Photoshop。依赖固定为 `@alisaitteke/photoshop-mcp` 1.7.38：

```bash
mkdir -p /path/to/local-photoshop/photoshop-runtime
cp toolkit/assets/photoshop-runtime/package*.json /path/to/local-photoshop/photoshop-runtime/
npm ci --prefix /path/to/local-photoshop/photoshop-runtime
cp toolkit/assets/photoshop-config.example.json /path/to/local-photoshop/config.json
```

在[配置](../toolkit/assets/photoshop-config.example.json)填写实际安装目录、应用路径和运行目录。已有依赖可直接复用，无需重装。

```bash
node toolkit/scripts/photoshop_mcp.mjs doctor --config /path/to/local-photoshop/config.json
node toolkit/scripts/photoshop_mcp.mjs list --config /path/to/local-photoshop/config.json
```

`doctor` 只检查文件与版本；`list` 启动标准 MCP 服务，列出实际工具与参数。按[请求格式](../toolkit/assets/photoshop-ping.example.json)配置后使用 `call --request /path/to/request.json`。

另一条通道是包内 `MacOSExecutor`：`probe` 只读应用版本和文档数，`direct --script /path/to/reviewed.jsx` 执行指定 JSX。两条通道分别检查，执行器可用不等于标准 MCP 已连接；任意工具或 JSX 可能真实修改文档。

## 图层合成

复制[合成作业](../toolkit/assets/photoshop-compose.example.json)，填写底图、图层及新输出路径，先创建输出目录：

```bash
node toolkit/scripts/photoshop_mcp.mjs compose --config /path/to/local-photoshop/config.json --job /path/to/compose.json --check-only
node toolkit/scripts/photoshop_mcp.mjs compose --config /path/to/local-photoshop/config.json --job /path/to/compose.json
```

底图可用 PNG／JPEG／PSD，叠加层使用单帧 PNG／JPEG。作业路径相对 JSON 解析；图层保持复制时的位置，不自动完成对齐、缩放或抠图。`crop_px` 使用 `[left, top, right, bottom]`，不用时留空。

脚本复制底图后操作，输出新的 PSD 和 PNG，保留已打开的其他文档。文件已存在、输入互相别名或裁切参数不合法时停止。输出不是原子操作；失败或超时后先检查应用与已写文件，避免重复执行。

## 局部处理

- [内容识别填充配置](../toolkit/assets/photoshop-fill.example.json)：`fill_regions` 接受多边形选区，在像素层副本上填充；复杂 PSD 需检查活动图层是否适用。
- [纹理补片配置](../toolkit/assets/photoshop-patches.example.json)：提供供体裁切、镜像、缩放、蒙版和羽化，生成同画布透明 PNG。运行 `python3 toolkit/scripts/photoshop_patches.py --job /path/to/patches.json`，需要 Pillow。

原始照片、截图与证据图保留。局部处理不能改变新闻证据含义；合成和示意图明确标注。交付前按[视觉规范](../standards/visual-standard.md)检查字体、颜色、品牌素材与实际图层，不把扁平 PNG 当作分层源文件。
