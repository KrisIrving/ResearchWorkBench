# 个人科研工作台

这是一个本地优先、Markdown 驱动、Git 管理、MkDocs Material 展示的个人科研工作台，用于记录博士科研过程中的项目进展、工具学习、仿真运行、后处理流程、报错排查和阶段性总结。

在线访问地址：

[https://krisirving.github.io/ResearchWorkBench/](https://krisirving.github.io/ResearchWorkBench/)

当前主题方案：Material for MkDocs + 亮色科研工作台布局。页面借鉴现代文档站的 Hero、快速入口、模块卡片和项目追踪结构，但保持清爽、克制、适合长时间阅读的科研文档风格。

## 功能模块

- 首页 Dashboard：科研工作台入口、活跃项目和快速记录入口。
- 每日记录：记录 daily log、今日目标、完成事项、问题和明日计划。
- 科研项目：追踪多项目目标、状态、关键问题和下一步。
- 工具知识库：沉淀 OpenFOAM、ParaView、GitHub、ImageMagick 等工具经验。
- 后处理流程：整理 ParaView、pvpython、Python 和命令行后处理流程。
- 仿真记录：记录 case、版本、网格、参数、命令、结果和异常。
- 报错库：保存完整报错、触发场景、排查过程和解决方法。
- 周报 / 月报：从日常记录中整理阶段性科研复盘。
- About：说明工作台用途、研究方向、技术栈和记录原则。
- 内容更新指南：说明如何新增记录、预览、提交和发布。
- 部署指南：记录 GitHub Pages 部署与常见问题。

## Codex 辅助维护方式

这个仓库加入了面向 Codex 的维护规范：

- `AGENTS.md`：说明本站是个人科研工作台，并约定记录规则、归档流程、构建检查和回答风格。
- `.codex/skills/`：保存可复用的本地技能说明，用于自然语言记录归档、内部链接维护、仿真记录整理和发布检查。
- `scripts/new_entry.py`：基于模板快速创建新记录。
- `scripts/check_site.py`：检查 nav 引用和可能未被索引链接到的页面。

以后可以直接对 Codex 说：

```text
今天 OpenFOAM 闸门算例在 0.14s 崩溃，现象是闸门顶部网格变形缺失，case 路径是 xxx，commit 是 xxx。请帮我写入 daily、projects、simulations 和 errors。
```

推荐流程：

1. 你用自然语言描述今天做了什么。
2. Codex 自动更新 Markdown、索引和内部链接。
3. Codex 运行 `mkdocs build`。
4. 你确认修改。
5. `git commit`。
6. `git push`。
7. GitHub Actions 自动部署。

## 目录结构

```text
docs/
├── index.md                 # 首页 Dashboard
├── about.md                 # 工作台说明
├── deploy.md                # 部署指南
├── guide/                   # 内容更新指南
├── daily/                   # 每日工作日志
├── projects/                # 科研项目管理
├── tools/                   # 工具学习笔记
├── postprocessing/          # ParaView 与后处理流程
├── errors/                  # 报错库
├── simulations/             # 仿真运行记录
├── summaries/               # 周报与月报
├── stylesheets/             # 自定义样式
└── assets/                  # 图片和附件
.codex/
└── skills/                  # Codex 维护技能说明
scripts/
├── new_entry.py             # 快速创建记录
└── check_site.py            # 检查 nav 和索引
```

核心配置文件：

- `mkdocs.yml`：站点配置、主题、导航和 Markdown 扩展。
- `requirements.txt`：Python 依赖。
- `.github/workflows/deploy.yml`：GitHub Pages 自动部署流程。

## 本地预览

建议先创建虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

启动本地预览：

```powershell
mkdocs serve
```

或：

```powershell
python -m mkdocs serve
```

访问：

```text
http://127.0.0.1:8000
```

本地构建检查：

```powershell
mkdocs build
```

## 日常记录流程

1. 每天从 `docs/daily/template.md` 复制一份新日志，例如 `docs/daily/2026-05-24.md`。
2. 重要仿真运行写入 `docs/simulations/`，保留 case 路径、参数、命令和结果摘要。
3. 工具安装和 tutorial 经验写入 `docs/tools/`。
4. ParaView、ImageMagick、Python 或 pvpython 流程写入 `docs/postprocessing/`。
5. 报错排查写入 `docs/errors/`，尽量保留完整报错和排查过程。
6. 每周或每月从 daily logs、项目页和仿真记录中整理总结。

详细步骤见：[内容更新指南](docs/guide/update-content.md)。

## 辅助脚本

快速创建记录：

```powershell
python scripts/new_entry.py daily
python scripts/new_entry.py error "OpenFOAM deltaT collapse"
python scripts/new_entry.py simulation "OpenFOAM gate FSI"
python scripts/new_entry.py tool "ImageMagick"
python scripts/new_entry.py postprocessing "ParaView alpha.water animation"
```

检查导航和索引：

```powershell
python scripts/check_site.py
```

## 日常维护流程

推荐每次更新内容时按这个顺序操作：

```powershell
.\.venv\Scripts\Activate.ps1
mkdocs serve
```

在本地确认页面正常后运行：

```powershell
mkdocs build
git status
git add .
git commit -m "Update research workbench content"
git push origin main
```

推送后到 GitHub Actions 页面确认部署成功，再访问在线站点。

## GitHub Pages 部署流程

当前部署地址：

[https://krisirving.github.io/ResearchWorkBench/](https://krisirving.github.io/ResearchWorkBench/)

推送到 GitHub：

```powershell
git status
git add .
git commit -m "Update research workbench"
git push origin main
```

GitHub 仓库设置：

```text
Settings -> Pages -> Source -> GitHub Actions
```

部署流程由 `.github/workflows/deploy.yml` 自动完成。每次 push 到 `main` 后，GitHub Actions 会安装依赖、执行 `mkdocs build`，并部署到 GitHub Pages。

更详细说明见：[部署指南](docs/deploy.md)。

## 如何新增页面

新增每日记录：

```text
docs/daily/YYYY-MM-DD.md
```

新增项目页面：

```text
docs/projects/new-project.md
```

新增工具笔记：

```text
docs/tools/new-tool.md
```

新增报错记录：

```text
docs/errors/tool-error-keyword.md
```

新增页面后，如果希望出现在左侧导航中，需要同步更新 `mkdocs.yml` 的 `nav`。

## 推荐工作流

- 先写短记录，再在周报或月报中整理成结构化总结。
- 项目页只保留当前状态和下一步，不承载所有细节。
- 仿真记录尽量包含版本、路径、命令和结果摘要。
- 报错库要保留完整报错，方便以后全文搜索。
- 工具笔记优先写成可复制执行的步骤。
- GitHub Issues 可用于临时追踪问题，解决后再沉淀到文档。

## 隐私与大文件注意事项

- 不要把大型 OpenFOAM 结果、VTK、图片序列、动画和压缩包提交到 Git。
- 未发表论文内容、专利敏感材料、实验原始数据和内部路径需要谨慎处理。
- 如果 GitHub Pages 对外可见，只放适合公开的模板、流程和非敏感摘要。
- 大型结果文件建议保存在本地数据盘、实验室存储或对象存储中，文档中只记录路径和摘要。

## 后续扩展方向

- 为每个项目增加固定的里程碑记录。
- 增加文献笔记模块或论文写作模块。
- 为常用后处理流程增加 pvpython 脚本索引。
- 将 GitHub Issues 与报错库建立更稳定的互链。
- 在保持 Markdown 优先的前提下继续优化首页 Dashboard。
