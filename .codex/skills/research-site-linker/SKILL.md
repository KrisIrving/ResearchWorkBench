---
name: research-site-linker
description: 维护科研工作台的索引页、内部链接、首页项目表格和 MkDocs 导航。
---

# research-site-linker

## 使用场景

当新增或修改 daily、projects、tools、postprocessing、errors、simulations、summaries 页面后使用。

## 输入理解规则

- 判断新增页面属于哪个模块。
- 判断该页面是否应进入 `mkdocs.yml` 的 `nav`。
- 判断首页当前活跃项目表格是否需要更新。
- 判断相关 index 页面是否需要增加链接、状态或摘要。

## 修改文件规则

- 更新 `docs/index.md` 的当前活跃项目表格，但不要把首页变成长列表。
- 更新 `docs/daily/index.md` 的日志列表。
- 更新 `docs/projects/index.md` 的项目状态。
- 更新 `docs/tools/index.md` 的工具列表。
- 更新 `docs/postprocessing/index.md` 的流程列表。
- 更新 `docs/errors/index.md` 的报错索引。
- 更新 `docs/simulations/index.md` 的仿真记录索引。
- 必要时更新 `mkdocs.yml` 的 `nav`。
- daily log、临时报错和临时仿真记录优先进入 index，不一定进入 nav。
- nav 引用的文件必须真实存在。

## 输出格式

- 列出更新的索引页。
- 列出新增或调整的内部链接。
- 说明是否修改了 `mkdocs.yml`。

## 构建检查要求

修改完成后运行 `mkdocs build`，确认 nav 和链接不会导致构建失败。
