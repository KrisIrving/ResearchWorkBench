---
name: research-simulation-log
description: 记录 OpenFOAM、LaserbeamFoam、PRISMS-PF 等科研仿真运行及其异常。
---

# research-simulation-log

## 使用场景

当用户描述一次具体仿真运行、case 结果、崩溃时间、日志片段、后处理结果或参数变化时使用。

## 输入理解规则

识别并整理：

- 软件与版本
- 项目名称
- case 路径
- 代码仓库与 commit
- 网格信息
- 物理模型
- 边界条件
- 初始条件
- 时间步设置
- 并行设置
- 运行命令
- 崩溃时间
- 报错信息
- 结果路径
- ParaView 后处理结果
- 当前判断
- 下一步

## 修改文件规则

- 生成或更新：`docs/simulations/YYYY-MM-DD-project-slug.md`。
- 如果出现错误，同时更新 `docs/errors/`。
- 如果是项目关键进展，同时更新对应 `docs/projects/` 页面。
- 如果包含后处理流程，同时更新 `docs/postprocessing/`。
- 如果属于每日工作，同时更新 `docs/daily/YYYY-MM-DD.md`。
- 不要把大文件复制进仓库，只记录路径、关键参数和结论。
- 缺失字段写“未记录”或“待补充”。
- 用户提供日志片段时，原样保留关键报错，不要改写为猜测。
- 不要虚构数值。

## 输出格式

- 仿真记录文件路径。
- 关联项目、报错、后处理和 daily 的更新位置。
- 仍需用户补充的信息。

## 构建检查要求

修改完成后运行 `mkdocs build`。如果新增文件未被索引链接，更新相关 index 页面。
