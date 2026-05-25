# 个人科研工作台

<section class="hero">
  <h1 class="hero-title">个人科研工作台</h1>
  <p class="hero-subtitle">Research Workbench for PhD Workflow</p>
  <p class="hero-description">Markdown 驱动、Git 管理、MkDocs 展示的个人科研过程记录系统，用于记录科研工具、仿真项目、后处理流程、报错排查、每日工作日志和阶段性总结。</p>
  <div class="hero-actions">
    <a class="hero-button" href="daily/index.md">今日记录</a>
    <a class="hero-button" href="projects/index.md">项目总览</a>
    <a class="hero-button" href="tools/index.md">工具知识库</a>
    <a class="hero-button" href="errors/index.md">报错库</a>
  </div>
</section>

## 当前活跃项目

<div class="project-table" markdown>

| 项目 | 状态 | 最近关注点 | 下一步 |
| --- | --- | --- | --- |
| [OpenFOAM 闸门流固热耦合 / overset 模拟](projects/openfoam-gate-fsi.md) | <span class="status-tag info">进行中</span> | 网格、动网格、时间步稳定性 | 检查最新算例日志与参数 |
| [LaserbeamFoam / LPBF 熔池模拟](projects/laserbeamfoam-lpbf.md) | <span class="status-tag">学习中</span> | 安装、tutorial、LIGGGHTS 耦合 | 整理安装与运行流程 |
| [PRISMS-PF 相场模拟学习](projects/prisms-pf.md) | <span class="status-tag">学习中</span> | 示例算例、结果查看 | 整理典型案例 |
| [Sn-Ti 液态金属体系研究](projects/sn-ti-liquid-metal.md) | <span class="status-tag info">研究中</span> | 热历史、稠状物机制、表征方案 | 整理机理假设与实验验证 |
| [液态金属辅助增材制造基板升降装置专利](projects/patent-lm-am-device.md) | <span class="status-tag warning">写作中</span> | 说明书、附图、实施方式 | 持续完善定稿材料 |

</div>

## 快速记录入口

<div class="quick-grid">
  <div class="quick-card">
    <h3><a href="daily/index.md">每日工作日志</a></h3>
    <p>记录今日目标、完成事项、问题、命令和明日计划。</p>
  </div>
  <div class="quick-card">
    <h3><a href="simulations/index.md">仿真运行记录</a></h3>
    <p>沉淀 case 路径、版本、网格、参数、命令、结果和异常。</p>
  </div>
  <div class="quick-card">
    <h3><a href="tools/index.md">工具安装与使用</a></h3>
    <p>保存 OpenFOAM、ParaView、GitHub 等工具的可复用经验。</p>
  </div>
  <div class="quick-card">
    <h3><a href="postprocessing/index.md">ParaView 后处理流程</a></h3>
    <p>整理可复用的可视化、批处理、图片和动画生成流程。</p>
  </div>
  <div class="quick-card">
    <h3><a href="errors/index.md">报错与解决方案</a></h3>
    <p>记录完整报错、触发场景、排查过程和最终处理方法。</p>
  </div>
  <div class="quick-card">
    <h3><a href="summaries/index.md">周报 / 月报总结</a></h3>
    <p>把 daily logs、项目进展和仿真结果整理成阶段复盘。</p>
  </div>
</div>

## 科研工作流

<div class="workflow-panel" markdown>

1. 每天记录 [daily log](daily/index.md)，先保留事实，再补充解释。
2. 重要仿真单独写 [simulation record](simulations/index.md)，保留 case、参数、命令和结果路径。
3. 遇到问题先写 [报错库](errors/index.md) 或 GitHub Issues，保留完整上下文。
4. 成熟经验沉淀到 [工具知识库](tools/index.md)、[后处理流程](postprocessing/index.md) 或 [科研项目](projects/index.md)。
5. 每周整理 [周报 / 月报](summaries/index.md)，形成阶段性输出。
6. `git commit` + `git push` 更新网站。
{ .workflow-list }

</div>

!!! note "记录原则"
    先粗略记录，后系统整理。每条记录尽量可检索、可复用、可回溯。

!!! warning "数据与隐私"
    大型仿真结果、未发表数据、专利敏感内容不要直接放入公开仓库或公开网页。

## 系统定位

这个站点不是普通博客，而是一个本地优先的科研工作台：

- 科研日志系统：保留每天的研究过程和上下文。
- 项目追踪系统：维护每个研究方向的目标、问题和下一步。
- 工具经验库：把安装、教程、命令和个人经验沉淀为可复用文档。
- 报错排查库：把试错过程变成可检索资产。
- 后处理流程库：让 ParaView 和脚本流程可以反复复用。
- 阶段性总结库：把分散记录整理成周报、月报和研究复盘。
