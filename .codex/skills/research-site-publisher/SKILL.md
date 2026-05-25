---
name: research-site-publisher
description: 对科研工作台修改进行构建检查，并给出 GitHub Pages 发布步骤。
---

# research-site-publisher

## 使用场景

当用户要求检查、发布、部署、提交或完成一次工作台更新后使用。

## 输入理解规则

- 识别本次修改范围。
- 检查是否需要运行 `git status`。
- 检查是否需要运行 `mkdocs build`。
- 如果构建失败，优先修复 nav、链接、Markdown 格式或配置错误。

## 修改文件规则

- 不为发布而修改无关内容。
- 如果发现 nav 引用不存在文件，修复 nav 或创建合理占位页。
- 如果发现索引缺失，补充 index 链接。

## 输出格式

- 构建状态。
- 修改文件列表。
- 建议提交信息。
- 发布命令。
- 部署检查步骤。

## 构建检查要求

必须运行：

```powershell
mkdocs build
```

构建成功后提示用户：

```powershell
git status
git add .
git commit -m "Update research workbench"
git push origin main
```

部署后检查 GitHub Actions，并访问：

```text
https://krisirving.github.io/ResearchWorkBench/
```
