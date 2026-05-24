# ParaView 处理 OpenFOAM 结果

## 流程名称

ParaView 处理 OpenFOAM 结果

## 适用场景

- OpenFOAM case 的流场、温度场、压力场和界面结果可视化。

## 输入数据

- 输入路径：OpenFOAM case 目录。
- 数据格式：`case.foam` 或 `paraFoam` 生成的读取入口。

## 输出结果

- 截图。
- 动画。
- 切片数据。

## ParaView 操作步骤

1. 在 case 目录创建或打开 `case.foam`。
2. 选择需要加载的区域和变量。
3. 使用 Slice、Clip、Contour 等过滤器提取关注区域。
4. 固定色标范围，保证不同时间步可比较。
5. 保存截图或导出动画。

## 命令行处理步骤

```bash
touch case.foam
# 或在 OpenFOAM 环境中使用 paraFoam
paraFoam
```

## Python / pvpython 脚本位置

```text
待补充 pvpython 脚本路径
```

## 常见问题

- 时间步没有加载：检查 OpenFOAM 输出目录和读取器设置。
- 色标变化导致对比困难：手动固定范围。
- 图片分辨率不统一：统一保存截图尺寸。

## 复用方法

- 将视角、过滤器和色标设置保存为 ParaView state 文件。
- 对重复 case 使用 pvpython 批量导图。
