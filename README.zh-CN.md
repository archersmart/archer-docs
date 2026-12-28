# Archer 用户文档

[English](README.md) · **简体中文**

[![PR Check](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml)
[![Deploy Documentation](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml)

**在线文档：** [docs.archersmart.ai](https://docs.archersmart.ai/)（按浏览器语言自动跳转至 `/latest/zh/` 或 `/latest/en/`）

本仓库是 **Archer** 工业 AI 平台的中英文双语、多版本用户手册，面向制造业团队，覆盖桌面版、Docker 部署、升级指南、数据接入与语义建模、Wiki 知识库、RSI 自进化、消息渠道、自动化任务与企业级权限管理。

> 如需查看开发者与架构文档，请访问 [developers.archersmart.ai](https://developers.archersmart.ai/)。

## 文档导航

| 栏目 | 简体中文（`docs/zh/`） | English（`docs/en/`） |
| --- | --- | --- |
| **概览与入门** | [概览](docs/zh/index.md) · [快速入门](docs/zh/quickstart.md) | [Overview](docs/en/index.md) · [Quickstart](docs/en/quickstart.md) |
| **安装与升级** | [本地安装](docs/zh/installation/desktop.md) · [Docker 安装](docs/zh/installation/docker.md) · [升级](docs/zh/upgrade/desktop.md) | [Desktop](docs/en/installation/desktop.md) · [Docker](docs/en/installation/docker.md) · [Upgrade](docs/en/upgrade/desktop.md) |
| **基础使用** | [模型配置](docs/zh/user-guide/models.md) · [RSI 自进化](docs/zh/user-guide/rsi-self-improvement.md) · [Skills 技能](docs/zh/user-guide/skills.md) | [Models](docs/en/user-guide/models.md) · [RSI Self-Improvement](docs/en/user-guide/rsi-self-improvement.md) · [Skills](docs/en/user-guide/skills.md) |
| **系统设置** | [系统设置概览](docs/zh/user-guide/settings/index.md) · [智能体配置](docs/zh/user-guide/settings/agent-profiles.md) | [Settings Overview](docs/en/user-guide/settings/index.md) · [Agent Profiles](docs/en/user-guide/settings/agent-profiles.md) |
| **数据与语义建模** | [数据库接入](docs/zh/user-guide/data-sources/index.md) · [语义建模](docs/zh/user-guide/semantic-modeling/index.md) · [API 接入](docs/zh/user-guide/api/index.md) | [Databases](docs/en/user-guide/data-sources/index.md) · [Semantic Modeling](docs/en/user-guide/semantic-modeling/index.md) · [API](docs/en/user-guide/api/index.md) |
| **Wiki 知识库** | [Wiki 概览](docs/zh/user-guide/wiki/index.md) · [使用示例](docs/zh/user-guide/wiki/example.md) | [Wiki Overview](docs/en/user-guide/wiki/index.md) · [Walkthrough](docs/en/user-guide/wiki/example.md) |
| **消息渠道与自动化** | [消息渠道](docs/zh/user-guide/channels/index.md) · [自动化任务](docs/zh/user-guide/automation/index.md) | [Messaging Channels](docs/en/user-guide/channels/index.md) · [Automation Tasks](docs/en/user-guide/automation/index.md) |
| **用户与认证** | [用户与认证](docs/zh/user-guide/access/index.md) · [登录方式](docs/zh/user-guide/access/sign-in-methods.md) · [绑定已有账号](docs/zh/user-guide/settings/account.md#link-account) · [审计日志](docs/zh/user-guide/access/audit.md) | [Users & auth](docs/en/user-guide/access/index.md) · [Sign-in methods](docs/en/user-guide/access/sign-in-methods.md) · [Link an account](docs/en/user-guide/settings/account.md#link-account) · [Audit log](docs/en/user-guide/access/audit.md) |
| **教程与帮助** | [整理交接班记录](docs/zh/tutorials/shift-handover.md) · [常见问题](docs/zh/faq.md) · [故障排查](docs/zh/troubleshooting.md) · [版本说明](docs/zh/release-notes.md) | [Shift Handover](docs/en/tutorials/shift-handover.md) · [FAQ](docs/en/faq.md) · [Troubleshooting](docs/en/troubleshooting.md) · [Release Notes](docs/en/release-notes.md) |

## 本地开发

文档站使用 [Zensical](https://zensical.org/) 构建，由共享配置 [`mkdocs.yml`](mkdocs.yml)、[`config/`](config/) 下的分语言导航配置和 [`scripts/build-site.py`](scripts/build-site.py) 驱动，并通过 [`uv`](https://docs.astral.sh/uv/getting-started/installation/) 管理锁定依赖。

### 环境要求

- Python 3.11 或更新版本
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- `make`

### 常用命令

```sh
make help                 # 查看分组命令和本地预览地址
make install              # 安装锁定依赖，已安装 lefthook 时注册 Git 钩子
make serve                # 中文实时预览，默认 http://127.0.0.1:8001/
make serve DOCS_LANG=en   # 英文实时预览
make serve-all            # 构建并预览双语站点，检查语言和版本切换
make preview              # 直接预览已有 site/，跳过构建
make check-pairing        # 快速核对中英文页面、锚点和导航
make check                # 检查本地改动的截图，再构建双语站点
make build                # 构建双语站点，校验配对和图片引用
make clean                # 清理 site/ 和 .build/
```

可通过 `HOST` 和 `PORT` 覆盖预览地址和端口，例如 `make serve DOCS_LANG=en PORT=8080`。设置 `ALL_VERSIONS=1 make build` 可聚合构建 [`versions.json`](versions.json) 中登记的历史版本。

运行 `make serve-all` 后可直接打开[管理员登录方式](http://127.0.0.1:8001/latest/zh/user-guide/access/sign-in-methods/)或[成员首次登录与绑定](http://127.0.0.1:8001/latest/zh/user-guide/settings/account/#external-sign-in)。

## 目录结构

```text
.
├── docs/
│   ├── zh/                # 简体中文 Markdown 文档
│   ├── en/                # 英文 Markdown 文档（与 docs/zh/ 一一对应）
│   ├── assets/            # 共享截图与架构图（英文 SVG 位于 assets/en/）
│   ├── stylesheets/       # 样式覆盖
│   └── javascripts/       # 外链新标签页脚本与多语言/多版本切换器
├── config/                # 分语言导航配置（nav.zh.yml、nav.en.yml）
├── versions.json          # 文档版本清单（v0.1 绑定 latest 别名）
├── mkdocs.yml             # 共享站点与主题配置
├── overrides/             # 主题模板覆盖
├── scripts/               # 多语言多版本构建脚本与截图无损压缩脚本
├── GLOSSARY.md            # 中英文统一术语表
├── adr/                   # 架构决策记录
├── firebase.json          # Firebase Hosting 站点、路径斜杠与缓存策略
└── .github/workflows/     # 构建校验（pr-check.yml）与线上发布（deploy.yml）
```

## 维护文档

写作规范与术语表见 [AGENTS.md](AGENTS.md) 和 [GLOSSARY.md](GLOSSARY.md)。

1. 在 [`docs/zh/`](docs/zh/) 和 [`docs/en/`](docs/en/) 的相同相对路径下同步新增或编辑 Markdown 页面，并保持所有显式 `{ #anchor }` 锚点一致。
2. 在 [`config/nav.zh.yml`](config/nav.zh.yml) 和 [`config/nav.en.yml`](config/nav.en.yml) 中同步登记新页面，站内链接使用指向 `.md` 文件的相对路径。
3. 运行 `make build` 验证中英文配对、双语严格构建与站内图片零失效。

### 检查和压缩截图

截图压缩通过 `uv.lock` 锁定的 Pillow 完成（无需额外安装外部二进制工具）。配置 [`lefthook.yml`](lefthook.yml) 后，每次 `git commit` 会自动压缩暂存区中大于 30 KB 的真彩 PNG 并重新暂存，CI 也会对 PR 变更图片做增量门禁校验：

```sh
make images-check BASE=HEAD    # 只检查本地变更，包含暂存和未跟踪截图
make images-fix BASE=HEAD      # 仅压缩这批截图
make check BASE=upstream/main  # 包含当前分支自共同祖先以来的改动，再构建双语站点
make images-check              # 全库检查，可能发现历史遗留图片
make images-fix                # 原地压缩全库截图
```

已是索引色的 PNG 以及小于等于 30 KB 的小图标会自动跳过，重复提交不会二次掉质。

## CI/CD 与发布

- **构建检查**（[`.github/workflows/pr-check.yml`](.github/workflows/pr-check.yml)）：在非草稿 Pull Request 上增量检查本次变更的 PNG 截图是否已压缩，并在非草稿 PR 及推送到 `main` 时运行 `make build`（包含配对校验、中英文严格构建与图片校验）。
- **线上发布**（[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)）：合并到 `main`（或在 `main` 上手动触发 `workflow_dispatch`）时运行 `ALL_VERSIONS=1 make build`，通过 GCP Workload Identity Federation（OIDC）自动部署 `site/` 到 **Firebase Hosting**（`archersmart-user-docs`），发布至 [https://docs.archersmart.ai/](https://docs.archersmart.ai/)。
