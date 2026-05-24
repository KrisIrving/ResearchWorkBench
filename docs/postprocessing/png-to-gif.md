# PNG 序列转 GIF

## 流程名称

PNG 序列转 GIF

## 适用场景

- 将 ParaView 导出的时间序列图片合成为动画。
- 快速展示仿真结果演化过程。

## 输入数据

- 输入路径：图片序列目录。
- 数据格式：按编号排序的 PNG 文件。

## 输出结果

- 输出格式：GIF。
- 输出文件：`output.gif`。

## ParaView 操作步骤

1. 固定视角、色标和图片尺寸。
2. 按时间步导出 PNG 序列。
3. 确认文件名按时间顺序排序。

## 命令行处理步骤

```bash
magick -delay 10 -loop 0 *.png output.gif
```

## Python / pvpython 脚本位置

```text
待补充批量导图脚本路径
```

## 常见问题

- GIF 过大：降低图片尺寸或增大 delay。
- 顺序错误：使用带前导零的文件名，例如 `frame_0001.png`。

## 复用方法

- 在每个项目中统一使用 `figures/frames` 保存 PNG 序列。
