# Archer 工业平台

**简体中文** · [English](README.en.md)

[![PR Check](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml/badge.svg)](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml)
[![Deploy Documentation](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml)

这里是 Archer 的简体中文用户手册。Archer 是面向制造业的 AI 工作助手，可以帮你整理交接班记录、汇总表格或起草报告。手册适用于桌面版和团队网页版。

## 开始阅读

- [文档首页](docs/index.md)按任务提供阅读入口。
- [第一次使用 Archer](docs/quickstart.md)带你打开会话并发送第一条消息。
- [整理交接班记录](docs/tutorials/shift-handover.md)用示例文件演示如何上传附件并核对结果。
- 登录、模型和附件问题见[故障排查](docs/troubleshooting.md)。

## 安装依赖

文档站使用 [Zensical](https://zensical.org/)，并沿用兼容的 `mkdocs.yml` 配置。先安装 Python 3.11 或更新版本、[`uv`](https://docs.astral.sh/uv/getting-started/installation/) 和 `make`，再在仓库根目录运行：

```sh
make install
```

## 在本地预览

```sh
make serve
```

预览会在修改 Markdown 后自动刷新。[打开本地预览](http://127.0.0.1:8001/)。

可以通过 `HOST` 和 `PORT` 变量修改监听地址和端口，例如 `make serve PORT=8080`。

## 构建站点

```sh
make build
```

严格构建会检查站内链接和标题锚点，并把静态文件写入 `site/`。

运行 `make clean` 删除生成的站点文件，运行 `make help` 查看所有快捷命令。

## 维护文档

1. 在 [`docs/`](docs/) 的对应栏目创建或编辑 Markdown 页面。文件名使用小写英文和连字符。截图按主题存放在 `docs/assets/`。
2. 在 [`mkdocs.yml`](mkdocs.yml) 的 `nav` 中登记新页面。站内链接用指向 `.md` 文件的相对路径。
3. 用读者要完成的任务作标题，写清从哪里进入、点什么、如何确认成功。对照目标 Archer 版本核对界面文案，再运行 `make build`。

### 检查和压缩截图

安装 [Oxipng 10.2.1](https://github.com/oxipng/oxipng/releases/tag/v10.2.1)，并加入 `PATH`。在仓库根目录运行：

```sh
make images-check   # 只读检查；可继续无损缩小的图片会让检查失败
make images-fix     # 只替换确实缩小的 PNG
```

默认只处理 `docs/assets/` 下大于 1,000,000 字节的真 PNG，不改变尺寸或路径。可以用 `PNG_MIN_BYTES=0` 检查所有 PNG，或用 `OXIPNG=/path/to/oxipng` 指定可执行文件。

如需在每次提交截图时自动检查，每个克隆只需启用一次：

```sh
git config --local core.hooksPath .githooks
```

Hook 只读检查 Git 暂存区里的截图版本，不修改文件；未暂存截图改动时跳过。检查失败后运行 `make images-fix`，重新暂存图片再提交。CI 只保留文档构建。若已有 `core.hooksPath`，请把 `.githooks/pre-commit` 串接到现有 hook，不要覆盖原配置。
