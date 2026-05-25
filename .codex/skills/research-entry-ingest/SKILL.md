---
name: research-entry-ingest
description: 将用户的自然语言科研记录分类并写入个人科研工作台的 Markdown 页面。
---

# research-entry-ingest

## 使用场景

当用户说“今天做了什么”“某个项目有进展”“某个工具学会了”“某个仿真崩溃了”“请帮我更新工作台”时使用。

## 输入理解规则

- 识别日期；如果用户没有给日期，使用当前日期。
- 识别关联项目，优先匹配已有项目页。
- 判断信息属于 daily、projects、tools、postprocessing、errors、simulations、summaries 中的哪几类。
- 如果包含崩溃、报错、异常、失败等信息，归入 errors。
- 如果包含 case、运行命令、时间步、结果路径、并行设置等信息，归入 simulations。
- 对不确定字段写“待确认”，不要虚构。

## 修改文件规则

- daily 文件：`docs/daily/YYYY-MM-DD.md`。
- errors 文件：`docs/errors/YYYY-MM-DD-short-slug.md`。
- simulations 文件：`docs/simulations/YYYY-MM-DD-project-slug.md`。
- 项目页面优先使用已有文件，不新建重复项目。
- 不覆盖已有内容，只追加新小节或创建新文件。
- 新增内容至少包含“状态”“现象”“初步判断”“下一步”。
- 新增页面后更新相关 index 页面和内部链接。

## 输出格式

- 列出修改文件。
- 说明每条自然语言记录被归档到了哪里。
- 提醒用户是否需要补充 case 路径、commit、日志片段、软件版本或结果路径。

## 构建检查要求

修改完成后运行 `mkdocs build`。如果失败，修复 nav、链接、Markdown 或配置错误后再次构建。
