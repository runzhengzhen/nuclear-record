# 协作、版本与交付

## 共同推进一个选题

约定当前稿、负责部分、可见范围和交付形式。讨论选题可以先给大纲；审稿给当前正文；审图给预览和源文件；复核计算时再提供数据与来源。

原稿保留，修改另存版本。用清楚的文件名和当前稿入口管理版本，不把“final”或“已生成”当作已确认。已有工程可以直接接续，不必为了套模板迁移全部资料。

需要新工作区时运行：

```bash
python3 nr.py new ../my-story --title "我的选题"
python3 nr.py status ../my-story
```

工作区提供资料、数据、稿件、图表、交付与记录目录；状态由参与者维护，工具不自动判断任务完成。

## 用 Fork 和 PR 改进公共项目

**Fork → 新建分支 → 修改并检查 → 发起 PR → 审阅合并。** 贡献文档、模板或工具，具体步骤见[贡献说明](https://github.com/runzhengzhen/nuclear-record/blob/main/CONTRIBUTING.md)。紧密协作也可以在有写入权限的共享分支上进行。

公共项目共同维护方法与工具。未发表稿件、采访记录、私人信源和真实工作数据，放在参与者约定可见范围的独立工作区。

## 交付前检查

- 数字、单位、年份、分母、图例与来源一致，缺失未被补成零。
- 正文、图表和对应源文件是同一版；SVG／AI 的文字与图形确实可编辑，PSD 图层与交付要求一致。
- 在实际阅读尺寸查看字体、Logo、水印、裁切和留白，使用[逐图检查表](../templates/chart-review.md)。
- 写清已检查内容、待解决问题和最终确认状态。源文件与预览一起交付，原件继续保留。

暂停或换人时，留一句明确的继续点：

```bash
python3 nr.py handoff ../my-story --done "已核对来源" --next "从当前稿修改第二节" --input "draft-v2.docx" --unresolved "一项数字待核"
```

`nr.py delivery` 可给选定文件生成哈希清单，用于确认交付的是哪一版；它不代替事实或视觉审阅。完整参数见[命令行](https://github.com/runzhengzhen/nuclear-record/blob/main/docs/cli.md)。

需要更完整的过程说明时，使用[选题与接续](project-lifecycle.md)、[版本与图集](versions-and-delivery.md)、[交付检查](delivery.md)和[交接模板](handoff-template.md)。这些是按任务选用的工具，不要求每次全部填写。
