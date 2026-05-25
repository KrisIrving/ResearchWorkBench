# 后处理流程库

后处理流程库用于沉淀 ParaView、pvpython、Python 和命令行工具中的可复用流程。这里不追求记录所有点击操作，而是保存“以后能复现同类图像或动画”的关键步骤。

## 当前流程入口

| 流程 | 入口 | 适用场景 |
| --- | --- | --- |
| ParaView 处理 OpenFOAM 结果 | [查看流程](paraview-openfoam.md) | OpenFOAM case 的场变量读取、切片、色标和动画导出。 |
| PNG 序列转 GIF | [查看流程](png-to-gif.md) | 将后处理图片序列转换为汇报或记录用动图。 |

## 工具入口

- [ParaView 工具笔记](../tools/paraview.md)
- [ImageMagick 工具笔记](../tools/imagemagick.md)
- Python / pvpython 脚本路径建议写在具体流程页中。

## 流程记录原则

- 写清楚输入数据、输出结果和路径命名规则。
- ParaView 操作步骤尽量稳定，必要时补充截图文件路径。
- 命令行步骤保留完整命令和参数。
- pvpython 或 Python 脚本只在文档中记录位置，不把大型输出结果提交到 Git。
- 标注常见问题和复用条件。

## 如何沉淀可复用流程

1. 完成一次后处理后，立即复制 [后处理模板](template.md)。
2. 先填写输入、输出和关键步骤。
3. 将可复用命令整理成代码块。
4. 将流程链接回项目页或仿真记录。
5. 如果流程失败，把报错单独写入 [报错库](../errors/index.md)。
