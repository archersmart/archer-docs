# Archer 用户文档

[English](README.md) · **简体中文**

[![PR Check](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml)
[![Deploy Documentation](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml)

**在线文档：** [docs.archersmart.ai](https://docs.archersmart.ai/)

本仓库是 **Archer** 工业 AI 平台的简体中文用户手册，面向制造业团队，覆盖桌面版、团队网页版、数据接入与语义建模、Wiki 知识库、消息渠道、自动化任务与企业级权限管理。

> 如需查看开发者与架构文档，请访问 [developers.archersmart.ai](https://developers.archersmart.ai/)。

## 文档导航

| 栏目 | 快速入口 |
| --- | --- |
| **概览与入门** | [文档首页](docs/index.md) · [第一次使用 Archer](docs/quickstart.md) |
| **安装与登录** | [安装桌面版](docs/installation/desktop.md) · [登录团队网页版](docs/installation/web.md) |
| **基础使用** | [模型配置](docs/user-guide/models.md) · [项目与会话](docs/user-guide/projects-and-sessions.md) · [附件与结果](docs/user-guide/attachments-and-results.md) · [Skills 技能](docs/user-guide/skills.md) |
| **数据与语义建模** | [数据库接入](docs/user-guide/data-sources/index.md) · [语义建模](docs/user-guide/semantic-modeling/index.md) · [API 接入](docs/user-guide/api/index.md) |
| **Wiki 知识库** | [Wiki 概览](docs/user-guide/wiki/index.md) · [使用示例](docs/user-guide/wiki/example.md) |
| **消息渠道与自动化** | [消息渠道](docs/user-guide/channels/index.md) · [自动化任务](docs/user-guide/automation/index.md) |
| **访问与权限** | [访问与权限](docs/user-guide/access/index.md) · [审计日志](docs/user-guide/access/audit.md) |
| **教程与帮助** | [整理交接班记录](docs/tutorials/shift-handover.md) · [常见问题](docs/faq.md) · [故障排查](docs/troubleshooting.md) · [版本说明](docs/release-notes.md) |

## 本地开发

文档站使用 [Zensical](https://zensical.org/) 构建，沿用兼容的 [`mkdocs.yml`](mkdocs.yml) 配置，并通过 [`uv`](https://docs.astral.sh/uv/getting-started/installation/) 管理锁定依赖。

### 环境要求

- Python 3.11 或更新版本
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- `make`

### 常用命令

```sh
make install       # 使用 uv 安装锁定依赖
make serve         # 在 http://127.0.0.1:8001/ 启动实时预览
make build         # 执行严格构建（检查站内链接和标题锚点，产物输出到 site/）
make images-check  # 只读检查大于 1 MB 的 PNG 是否可无损压缩
make images-fix    # 原地无损压缩大于 1 MB 的 PNG
make clean         # 清理生成的 site/ 目录
```

可通过 `HOST` 和 `PORT` 覆盖预览地址和端口，例如 `make serve PORT=8080`。运行 `make help` 查看全部快捷命令。

## 目录结构

```text
.
├── docs/                  # 简体中文 Markdown 文档与 docs/assets/ 截图
├── mkdocs.yml             # 站点配置、主题与导航结构
├── firebase.json          # Firebase Hosting 站点、路径斜杠与缓存策略
├── overrides/             # 主题模板覆盖
├── scripts/               # 截图无损压缩脚本
└── .github/workflows/     # 构建校验（pr-check.yml）与线上发布（deploy.yml）
```

## 维护文档

写作规范与评审流程见 [AGENTS.md](AGENTS.md)。

1. 在 [`docs/`](docs/) 对应栏目创建或编辑 Markdown 页面（文件名使用小写英文与连字符），截图按主题存放在 `docs/assets/`。
2. 在 [`mkdocs.yml`](mkdocs.yml) 的 `nav` 中登记新页面，站内链接使用指向 `.md` 文件的相对路径。
3. 以用户要完成的任务为标题，写清入口、操作步骤和成功确认方式，对照目标 Archer 版本核对界面文案后运行 `make build`。

### 检查和压缩截图

安装 [Oxipng 10.2.1](https://github.com/oxipng/oxipng/releases/tag/v10.2.1) 并加入 `PATH`：

```sh
make images-check   # 只读检查；可继续无损缩小的图片会让检查失败
make images-fix     # 仅替换确实缩小的 PNG
```

默认仅扫描 `docs/assets/` 下大于 1,000,000 字节的真 PNG，不改变尺寸或路径。可用 `PNG_MIN_BYTES=0` 检查全部 PNG，或用 `OXIPNG=/path/to/oxipng` 指定可执行文件。

如需在每次提交截图时自动检查，每个克隆启用一次 Git Hook 即可：

```sh
git config --local core.hooksPath .githooks
```

Hook 仅只读检查暂存区里的 PNG，未涉及截图改动时自动跳过；检查失败后运行 `make images-fix` 并重新暂存提交。如已有自定义 `core.hooksPath`，请从现有 Hook 中串接调用 `.githooks/pre-commit`。

## CI/CD 与发布

- **构建检查**（[`.github/workflows/pr-check.yml`](.github/workflows/pr-check.yml)）：在非草稿 Pull Request 及推送到 `main` 时运行 `uv run --locked zensical build --strict`。
- **线上发布**（[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)）：合并到 `main`（或在 `main` 上手动触发 `workflow_dispatch`）时，通过 GCP Workload Identity Federation（OIDC）自动部署 `site/` 到 **Firebase Hosting**（`archersmart-user-docs`），发布至 [https://docs.archersmart.ai/](https://docs.archersmart.ai/)。底层基础设施由 `archersmart/archer-infra` 管理。
