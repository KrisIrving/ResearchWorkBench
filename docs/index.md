# 个人科研工作台

欢迎来到我的个人科研工作台。这里用于沉淀博士科研过程中的项目进展、工具学习、仿真记录、后处理流程、报错排查和阶段总结。

## 当前活跃项目

| 项目 | 当前状态 | 入口 |
| --- | --- | --- |
| OpenFOAM 闸门流固热耦合 / overset 模拟 | 结构整理中 | [查看项目](projects/openfoam-gate-fsi.md) |
| LaserbeamFoam / LPBF 熔池模拟 | 学习与复现实验中 | [查看项目](projects/laserbeamfoam-lpbf.md) |
| PRISMS-PF 相场模拟学习 | 工具链学习中 | [查看项目](projects/prisms-pf.md) |
| Sn-Ti 液态金属体系研究 | 文献与方案积累中 | [查看项目](projects/sn-ti-liquid-metal.md) |
| 液态金属辅助增材制造基板升降装置专利 | 专利材料整理中 | [查看项目](projects/patent-lm-am-device.md) |

## 最近工作入口

- [每日工作日志](daily/index.md)：记录每天的目标、进展、问题和明日计划。
- [仿真记录](simulations/index.md)：记录每一次 case 的参数、命令、结果和结论。
- [周报 / 月报](summaries/index.md)：将零散记录整理为阶段性输出。

## 快速记录入口

- [每日记录模板](daily/template.md)
- [仿真记录模板](simulations/template.md)
- [报错记录模板](errors/template.md)

## 工具知识库入口

- [OpenFOAM](tools/openfoam.md)
- [ParaView](tools/paraview.md)
- [ImageMagick](tools/imagemagick.md)
- [GitHub](tools/github.md)

## ParaView / 后处理入口

- [后处理流程总览](postprocessing/index.md)
- [ParaView 处理 OpenFOAM 结果](postprocessing/paraview-openfoam.md)
- [PNG 序列转 GIF](postprocessing/png-to-gif.md)

## 报错库入口

- [报错库总览](errors/index.md)
- [OpenFOAM 常见报错](errors/openfoam-errors.md)

## 周报 / 月报入口

- [周报模板](summaries/weekly-template.md)
- [月报模板](summaries/monthly-template.md)

## 使用建议

1. 每天先写 `daily`，不要追求完整，先把关键事实记录下来。
2. 每次仿真单独建立一条 `simulations` 记录，方便以后追溯参数和结果。
3. 遇到报错时优先记录完整报错信息和触发场景。
4. 工具学习笔记尽量写成可复用步骤，而不是只写心得。
5. 每周从每日记录、仿真记录和项目页面中整理一份周报。
