# 部署指南

本页记录当前科研工作台的本地预览、构建检查和 GitHub Pages 自动部署流程。

## 当前地址

- GitHub Pages：[https://krisirving.github.io/ResearchWorkBench/](https://krisirving.github.io/ResearchWorkBench/)
- GitHub 仓库：[https://github.com/KrisIrving/ResearchWorkBench](https://github.com/KrisIrving/ResearchWorkBench)

## 本地预览

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
mkdocs serve
```

也可以使用：

```powershell
python -m mkdocs serve
```

启动后访问：

```text
http://127.0.0.1:8000
```

## 本地构建检查

```powershell
mkdocs build
```

如果使用虚拟环境中的命令：

```powershell
.\.venv\Scripts\mkdocs.exe build
```

## Git 推送

```powershell
git status
git add .
git commit -m "Improve research workbench theme and docs"
git push origin main
```

## GitHub Pages 设置

在 GitHub 仓库中进入：

```text
Settings -> Pages -> Source -> GitHub Actions
```

保存后，仓库中的 `.github/workflows/deploy.yml` 会负责构建和部署站点。

## 查看部署状态

1. 打开仓库的 `Actions` 页面。
2. 找到 `Deploy MkDocs to GitHub Pages` workflow。
3. 确认最近一次运行是绿色成功状态。
4. 打开 Pages 地址检查页面是否更新。

## 访问网页

部署成功后访问：

[https://krisirving.github.io/ResearchWorkBench/](https://krisirving.github.io/ResearchWorkBench/)

## 常见问题

### 404

- 确认 `Settings -> Pages -> Source` 已设置为 `GitHub Actions`。
- 确认 workflow 已成功运行。
- 确认 `mkdocs.yml` 中 `site_url` 为 `https://krisirving.github.io/ResearchWorkBench/`。

### Actions 失败

- 打开失败的 workflow 日志，先看 `Install dependencies` 和 `Build MkDocs site` 步骤。
- 确认 `requirements.txt` 至少包含 `mkdocs` 和 `mkdocs-material`。
- 本地先运行 `mkdocs build` 复现问题。

### nav 引用不存在文件

如果日志中出现页面不存在，检查 `mkdocs.yml` 的 `nav` 路径是否拼写正确，文件是否实际存在于 `docs/` 目录中。

### mkdocs.yml 缩进错误

YAML 对缩进敏感。建议同一级统一使用两个空格，不要混用 Tab。

### requirements.txt 缺少依赖

如果新增了插件或扩展，需要同步写入 `requirements.txt`，否则 GitHub Actions 构建时会失败。

### 页面没有更新

- 确认改动已经 commit 并 push 到 `main`。
- 确认 Actions 已完成。
- 浏览器强制刷新或清理缓存。
- 等待 GitHub Pages 短暂刷新延迟。

### 私有仓库 Pages 可见性和隐私风险

如果仓库或 Pages 对外可见，不要提交未发表论文内容、专利敏感材料、实验原始数据和大型仿真结果。必要时使用私有仓库，并检查 GitHub Pages 的可见性设置。
