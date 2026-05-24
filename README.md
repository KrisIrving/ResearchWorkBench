# 个人科研工作台

这是一个本地优先、Markdown 驱动、Git 管理、MkDocs Material 展示的个人科研知识库。它用于记录科研工具、仿真项目、ParaView 后处理流程、报错排查、每日工作日志和周报 / 月报。

## 目录结构说明

```text
docs/
├── index.md                 # 首页 Dashboard
├── daily/                   # 每日工作日志
├── projects/                # 多项目进展管理
├── tools/                   # 工具学习笔记
├── postprocessing/          # ParaView 与后处理流程
├── errors/                  # 报错库
├── simulations/             # 仿真运行记录
├── summaries/               # 周报与月报
└── assets/                  # 图片和附件
```

核心配置文件：

- `mkdocs.yml`：MkDocs 站点配置和导航。
- `requirements.txt`：Python 依赖。
- `.github/workflows/deploy.yml`：GitHub Pages 自动部署流程。

## 本地安装依赖

建议先创建 Python 虚拟环境：

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

macOS / Linux：

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## 本地预览命令

```bash
mkdocs serve
```

启动后在浏览器访问：

```text
http://127.0.0.1:8000
```

## 如何新增每日记录

复制每日记录模板：

```text
docs/daily/template.md
```

新建文件，例如：

```text
docs/daily/2026-05-24.md
```

建议每天至少记录今日目标、完成事项、遇到问题、重要命令和明日计划。

## 如何新增项目页面

在 `docs/projects/` 下新建 Markdown 文件，例如：

```text
docs/projects/new-project.md
```

建议包含项目目标、当前状态、背景说明、当前进展、关键参数、运行记录、当前问题和下一步计划。

新增后，在 `mkdocs.yml` 的 `nav` 中加入该页面，保证左侧导航可访问。

## 如何新增工具笔记

复制工具模板：

```text
docs/tools/template.md
```

新建工具页面，例如：

```text
docs/tools/new-tool.md
```

建议记录官方链接、版本信息、安装步骤、基本使用、tutorial 运行、常见问题和个人经验。

## 如何新增报错记录

复制报错模板：

```text
docs/errors/template.md
```

新建报错页面，例如：

```text
docs/errors/openfoam-mesh-error.md
```

报错记录应尽量保留完整报错信息、触发场景、排查过程和解决方法。

## 如何部署到 GitHub Pages

本仓库已包含 GitHub Actions workflow：

```text
.github/workflows/deploy.yml
```

部署流程：

1. 将仓库推送到 GitHub。
2. 确认默认分支为 `main`。
3. 在 GitHub 仓库设置中进入 `Settings -> Pages`。
4. 将 Source 设置为 `GitHub Actions`。
5. 每次 push 到 `main` 后，GitHub Actions 会自动执行 `mkdocs build` 并部署到 GitHub Pages。

## 推荐使用方式

- 每日工作先写 `docs/daily/`，保持低成本记录。
- 每个科研方向维护一个 `docs/projects/` 页面，只放关键状态和下一步计划。
- 每次重要仿真单独写入 `docs/simulations/`，保留 case 路径、参数、命令和结果。
- 工具学习写入 `docs/tools/`，尽量沉淀为可复用步骤。
- 后处理流程写入 `docs/postprocessing/`，便于以后复用 ParaView 和命令行流程。
- 报错排查写入 `docs/errors/`，积累自己的科研问题库。
- 每周和每月从日志、项目和仿真记录中整理总结，形成阶段性输出。
