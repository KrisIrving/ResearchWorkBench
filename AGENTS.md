# AGENTS.md

## 项目定位

这是一个面向博士科研过程的个人科研工作台，使用 MkDocs Material、Markdown 和 GitHub Pages 构建。

本站用于记录：

- 每日工作日志
- 科研项目进展
- 工具学习笔记
- ParaView / ImageMagick / Python 后处理流程
- 报错排查过程
- 仿真运行记录
- 周报和月报总结

## 工作原则

- 优先保持 Markdown 简洁、可检索、可维护。
- 不要生成冗长空洞内容。
- 不要虚构科研结论、参数、路径、版本或实验结果。
- 不要删除已有记录，除非用户明确要求。
- 新增页面后要维护相关 index 页面和内部链接。
- 修改 `mkdocs.yml` 的 `nav` 前必须确认文件真实存在。
- 大型仿真结果、VTK、OpenFOAM 时间目录、动画文件不要加入仓库。
- 未发表数据、专利敏感内容要提醒用户谨慎公开。

## 记录规则

- `docs/daily/`：记录每日工作、问题、命令、输出和明日计划。
- `docs/projects/`：记录项目长期目标、状态、关键问题和下一步。
- `docs/simulations/`：记录一次具体仿真运行。
- `docs/errors/`：记录具体报错、触发场景和排查过程。
- `docs/tools/`：记录工具安装、使用、tutorial 和个人经验。
- `docs/postprocessing/`：记录 ParaView、ImageMagick、Python、pvpython 后处理流程。
- `docs/summaries/`：记录周报和月报。

## 工作流程

1. 先理解用户的自然语言科研记录。
2. 判断信息属于 daily、projects、tools、postprocessing、errors、simulations、summaries 中的哪几类。
3. 写入一个或多个 Markdown 页面。
4. 更新相关 index 页面。
5. 必要时更新首页当前活跃项目。
6. 必要时更新 `mkdocs.yml` 的 `nav`。
7. 运行 `mkdocs build`。
8. 总结修改结果和下一步发布命令。

## 构建命令

本地预览：

```powershell
mkdocs serve
```

构建检查：

```powershell
mkdocs build
```

发布：

```powershell
git add .
git commit -m "Update research workbench"
git push origin main
```

## 回答风格

- 用中文回答。
- 说明修改了哪些文件。
- 不要只给建议，要直接修改文件。
- 如果信息不足，先做合理归档，不要阻塞。
- 对明显不确定的信息标注“待确认”。
