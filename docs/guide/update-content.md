# 内容更新指南

这份指南用于日常维护个人科研工作台：新增记录、预览修改、提交到 Git，并通过 GitHub Pages 更新网站。

## 基本原则

- 先记录事实，再整理解释。
- 每条记录尽量包含日期、项目、工具、路径、命令和结果。
- 大型仿真结果、VTK、动画、压缩包不要提交到 Git。
- 未发表论文、专利敏感材料和内部数据应放在私有位置。
- 新增页面后，如果希望出现在导航栏中，需要同步修改 `mkdocs.yml`。

## 使用 Codex 对话更新内容

以后可以直接用自然语言告诉 Codex 今天做了什么、哪个项目有进展、哪个工具学会了、哪个仿真出现了什么结果。Codex 应该自动分类、写入模板、更新索引、检查构建，并给出 git commit / push 建议。

示例 1：

```text
今天我学习了 ImageMagick，用 convert 把 ParaView 导出的 PNG 序列合成为 GIF。命令是 convert -delay 5 -loop 0 frame_*.png output.gif。请帮我更新工具库和后处理流程。
```

Codex 应归档到：

- `docs/daily/YYYY-MM-DD.md`
- `docs/tools/imagemagick.md` 或新的工具记录
- `docs/postprocessing/` 下的相关流程
- 相关 index 页面

示例 2：

```text
今天 OpenFOAM 闸门算例在 0.14s 崩溃，现象是闸门顶部网格变形缺失，case 路径是 xxx，commit 是 xxx。请帮我写入 daily、projects、simulations 和 errors。
```

Codex 应归档到：

- 当天 daily log
- OpenFOAM 闸门项目页
- 一条 simulation record
- 一条 error record
- 相关索引和内部链接

示例 3：

```text
我完成了 PRISMS-PF 的 cahn_hilliard 示例运行，想记录安装环境、运行命令和 ParaView 查看方法。请帮我更新工作台。
```

Codex 应判断是否更新：

- daily log
- PRISMS-PF 项目页
- 工具笔记
- 仿真记录
- 后处理流程

Codex 更新时应尽量做到：

- 自动分类。
- 按模板写入 Markdown。
- 更新 index 页面和必要内部链接。
- 必要时更新首页当前活跃项目。
- 仅长期页面加入 `mkdocs.yml` 导航，避免 nav 过长。
- 运行 `mkdocs build`。
- 给出 git commit / push 建议。

## 使用脚本快速创建记录

仓库提供了两个轻量脚本，适合在不想手动复制模板时使用。

快速创建记录：

```powershell
python scripts/new_entry.py daily
python scripts/new_entry.py error "OpenFOAM deltaT collapse"
python scripts/new_entry.py simulation "OpenFOAM gate FSI"
python scripts/new_entry.py tool "ImageMagick"
python scripts/new_entry.py postprocessing "ParaView alpha.water animation"
```

脚本会基于已有模板生成 Markdown 文件，不覆盖已有文件，并输出生成路径。

检查站点索引和导航：

```powershell
python scripts/check_site.py
```

该脚本会检查：

- `mkdocs.yml` 的 nav 引用是否存在。
- 可能没有从 nav 或模块 index 页面链接到的 Markdown 页面。

它不是完整静态分析工具，只用于日常维护前的快速提醒。

## 新增每日记录

每日记录适合保存当天目标、完成事项、问题、命令和明日计划。

1. 复制模板：

```text
docs/daily/template.md
```

2. 新建当天文件：

```text
docs/daily/YYYY-MM-DD.md
```

示例：

```text
docs/daily/2026-05-25.md
```

3. 建议填写：

- 今日目标
- 今日完成
- 关键进展
- 遇到问题
- 关联项目
- 使用工具
- 重要命令
- 输出结果
- 明日计划
- 标签

4. 在 `docs/daily/index.md` 中加入该日志链接，方便按时间查找。

如果希望该日志也出现在左侧导航中，可以在 `mkdocs.yml` 的“每日记录”下加入新文件。日常使用中，更推荐只维护 `daily/index.md` 的日志索引，避免导航过长。

## 新增项目页

项目页适合保存一个研究方向的目标、状态、关键问题和下一步计划。

1. 在 `docs/projects/` 下新建 Markdown 文件：

```text
docs/projects/project-name.md
```

2. 推荐结构：

- 项目目标
- 当前状态
- 背景说明
- 当前进展
- 关键参数 / 关键问题
- 近期记录
- 下一步计划
- 相关文件路径
- 相关 Issues
- 阶段性结论

3. 在 `docs/projects/index.md` 的项目表格中加入该项目。
4. 在 `mkdocs.yml` 的“科研项目”导航中加入该页面。

## 新增工具笔记

工具笔记用于记录安装、配置、tutorial 运行和个人经验。

1. 复制模板：

```text
docs/tools/template.md
```

2. 新建工具页面：

```text
docs/tools/tool-name.md
```

3. 建议记录：

- 工具名称
- 适用场景
- 官方链接
- GitHub 仓库
- 版本信息
- 安装环境
- 安装步骤
- 基本使用
- Tutorial 运行
- 常见问题
- 个人经验
- 参考资料

4. 在 `docs/tools/index.md` 和 `mkdocs.yml` 中加入入口。

## 新增后处理流程

后处理流程适合记录 ParaView、pvpython、Python、ImageMagick 或命令行批处理步骤。

1. 复制模板：

```text
docs/postprocessing/template.md
```

2. 新建流程页面：

```text
docs/postprocessing/workflow-name.md
```

3. 建议记录：

- 流程名称
- 适用场景
- 输入数据
- 输出结果
- ParaView 操作步骤
- 命令行处理步骤
- Python / pvpython 脚本位置
- 常见问题
- 复用方法

4. 在 `docs/postprocessing/index.md` 和 `mkdocs.yml` 中加入入口。

## 新增报错记录

报错记录要保留完整上下文，方便以后全文搜索。

1. 复制模板：

```text
docs/errors/template.md
```

2. 新建报错页面：

```text
docs/errors/tool-error-keyword.md
```

3. 建议记录：

- 报错标题
- 报错环境
- 完整报错信息
- 触发场景
- 初步判断
- 排查过程
- 解决方法
- 是否已解决
- 关联项目
- 标签

4. 如果报错来自某个项目，在项目页中加入链接。
5. 如果这个报错已经解决，在 `docs/errors/index.md` 中更新状态。

## 新增仿真记录

仿真记录用于追踪每一次重要 case 的上下文。

1. 复制模板：

```text
docs/simulations/template.md
```

2. 新建仿真记录：

```text
docs/simulations/YYYY-MM-DD-project-case-name.md
```

3. 建议记录：

- 仿真编号
- 日期
- 项目
- 软件与版本
- case 路径
- 网格信息
- 物理模型
- 边界条件
- 初始条件
- 关键参数
- 运行命令
- 并行设置
- 运行结果
- 崩溃或异常
- 结果路径
- 结论
- 下一步

不要把完整结果目录提交到 Git，只记录路径、摘要和关键截图。

## 新增周报或月报

周报和月报用于从 daily logs、项目页、仿真记录和报错库中整理阶段性输出。

周报模板：

```text
docs/summaries/weekly-template.md
```

月报模板：

```text
docs/summaries/monthly-template.md
```

建议命名：

```text
docs/summaries/weekly-YYYY-WW.md
docs/summaries/monthly-YYYY-MM.md
```

## 本地预览

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
mkdocs serve
```

Linux / WSL：

```bash
source .venv/bin/activate
mkdocs serve
```

也可以使用 Python 模块方式：

```powershell
python -m mkdocs serve
```

打开：

```text
http://127.0.0.1:8000
```

## 本地构建检查

发布前建议运行：

```powershell
mkdocs build
```

如果使用虚拟环境中的命令：

```powershell
.\.venv\Scripts\mkdocs.exe build
```

如果构建失败，优先检查：

- `mkdocs.yml` 缩进是否正确。
- `nav` 是否引用了不存在的文件。
- 新增 Markdown 文件名和路径是否拼写一致。
- `requirements.txt` 是否包含新增插件所需依赖。

## 提交并发布

```powershell
git status
git add .
git commit -m "Update research workbench content"
git push origin main
```

推送到 `main` 后，GitHub Actions 会自动构建并部署到 GitHub Pages。

## 查看网站更新

1. 打开 GitHub 仓库的 `Actions` 页面。
2. 确认 `Deploy MkDocs to GitHub Pages` workflow 运行成功。
3. 访问：

```text
https://krisirving.github.io/ResearchWorkBench/
```

如果页面没有更新，可以尝试强制刷新浏览器，或等待 GitHub Pages 完成缓存刷新。

## 常见问题

### 网页没更新

- 确认改动已经 `git push origin main`。
- 打开 GitHub Actions，确认部署 workflow 已经绿色成功。
- 等待 GitHub Pages 刷新缓存，或在浏览器中强制刷新。

### Actions 失败

- 打开失败的 workflow 日志。
- 优先查看 `Install dependencies` 和 `Build MkDocs site` 两步。
- 在本地运行 `mkdocs build`，先复现并修复错误。

### nav 引用了不存在文件

如果构建日志提示某个页面不存在，检查 `mkdocs.yml` 中的路径是否与 `docs/` 下的真实文件一致。

### mkdocs.yml 缩进错误

YAML 对缩进敏感。建议统一使用两个空格，不要混用 Tab。列表项和子项的层级要保持一致。

### 浏览器缓存

页面部署成功但内容没有变化时，先尝试强制刷新，或换一个浏览器窗口访问。

### GitHub Pages Source 没有设置为 GitHub Actions

进入仓库：

```text
Settings -> Pages -> Source -> GitHub Actions
```

如果 Source 没有设置为 GitHub Actions，即使 workflow 正常，也可能无法更新到预期地址。
