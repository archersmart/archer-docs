# Archer User Documentation

**English** · [简体中文](README.zh-CN.md)

[![PR Check](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml)
[![Deploy Documentation](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml)

**Live site:** [docs.archersmart.ai](https://docs.archersmart.ai/) (auto-detects browser language and redirects to `/latest/zh/` or `/latest/en/`)

This repository hosts the bilingual (**English** and **Simplified Chinese**), versioned end-user documentation for **Archer**, an industrial AI platform for manufacturing teams. It covers the desktop app, Docker deployment, upgrade guides, data & semantic modeling, Wiki knowledge base, RSI self-improvement, messaging channels, automation, and workspace administration.

> Looking for contributor or architecture docs? Visit [developers.archersmart.ai](https://developers.archersmart.ai/).

## Documentation Map

| Section | English (`docs/en/`) | Simplified Chinese (`docs/zh/`) |
| --- | --- | --- |
| **Overview & Quickstart** | [Overview](docs/en/index.md) · [Quickstart](docs/en/quickstart.md) | [概览](docs/zh/index.md) · [快速入门](docs/zh/quickstart.md) |
| **Installation & Upgrade** | [Desktop](docs/en/installation/desktop.md) · [Docker](docs/en/installation/docker.md) · [Upgrade](docs/en/upgrade/desktop.md) | [本地安装](docs/zh/installation/desktop.md) · [Docker 安装](docs/zh/installation/docker.md) · [升级](docs/zh/upgrade/desktop.md) |
| **Core Usage** | [Models](docs/en/user-guide/models.md) · [RSI Self-Improvement](docs/en/user-guide/rsi-self-improvement.md) · [Skills](docs/en/user-guide/skills.md) | [模型配置](docs/zh/user-guide/models.md) · [RSI 自进化](docs/zh/user-guide/rsi-self-improvement.md) · [Skills 技能](docs/zh/user-guide/skills.md) |
| **Settings** | [Settings Overview](docs/en/user-guide/settings/index.md) · [Agent Profiles](docs/en/user-guide/settings/agent-profiles.md) | [系统设置概览](docs/zh/user-guide/settings/index.md) · [智能体配置](docs/zh/user-guide/settings/agent-profiles.md) |
| **Data & Semantic Modeling** | [Databases](docs/en/user-guide/data-sources/index.md) · [Semantic Modeling](docs/en/user-guide/semantic-modeling/index.md) · [API](docs/en/user-guide/api/index.md) | [数据库接入](docs/zh/user-guide/data-sources/index.md) · [语义建模](docs/zh/user-guide/semantic-modeling/index.md) · [API 接入](docs/zh/user-guide/api/index.md) |
| **Wiki Knowledge Base** | [Wiki Overview](docs/en/user-guide/wiki/index.md) · [Walkthrough](docs/en/user-guide/wiki/example.md) | [Wiki 概览](docs/zh/user-guide/wiki/index.md) · [使用示例](docs/zh/user-guide/wiki/example.md) |
| **Channels & Automation** | [Messaging Channels](docs/en/user-guide/channels/index.md) · [Automation Tasks](docs/en/user-guide/automation/index.md) | [消息渠道](docs/zh/user-guide/channels/index.md) · [自动化任务](docs/zh/user-guide/automation/index.md) |
| **Users & auth** | [Users & auth](docs/en/user-guide/access/index.md) · [Sign-in methods](docs/en/user-guide/access/sign-in-methods.md) · [Link an account](docs/en/user-guide/settings/account.md#link-account) · [Audit log](docs/en/user-guide/access/audit.md) | [用户与认证](docs/zh/user-guide/access/index.md) · [登录方式](docs/zh/user-guide/access/sign-in-methods.md) · [绑定已有账号](docs/zh/user-guide/settings/account.md#link-account) · [审计日志](docs/zh/user-guide/access/audit.md) |
| **Tutorials & Help** | [Shift Handover](docs/en/tutorials/shift-handover.md) · [FAQ](docs/en/faq.md) · [Troubleshooting](docs/en/troubleshooting.md) · [Release Notes](docs/en/release-notes.md) | [整理交接班记录](docs/zh/tutorials/shift-handover.md) · [常见问题](docs/zh/faq.md) · [故障排查](docs/zh/troubleshooting.md) · [版本说明](docs/zh/release-notes.md) |

## Local Development

The site is built with [Zensical](https://zensical.org/) using the shared [`mkdocs.yml`](mkdocs.yml), per-locale navigation configs under [`config/`](config/), and [`scripts/build-site.py`](scripts/build-site.py), with Python dependencies locked by [`uv`](https://docs.astral.sh/uv/getting-started/installation/).

### Prerequisites

- Python 3.11+
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- `make`

### Common Commands

```sh
make help                 # List grouped commands and the local preview URL
make install              # Install locked dependencies and register hooks if lefthook is available
make serve                # Live Chinese preview at http://127.0.0.1:8001/
make serve DOCS_LANG=en   # Live English preview
make serve-all            # Build and preview the bilingual site with language and version switching
make preview              # Serve an existing site/ without rebuilding
make check-pairing        # Quickly check pages, anchors and navigation in both languages
make check                # Check local screenshot changes and build both languages
make build                # Build both languages, verify pairing and check image references
make clean                # Remove site/ and .build/
```

Override the preview host or port with `HOST` and `PORT`, for example `make serve DOCS_LANG=en PORT=8080`. Set `ALL_VERSIONS=1 make build` to build archived Git refs listed in [`versions.json`](versions.json).

After `make serve-all`, open [Sign-in methods for admins](http://127.0.0.1:8001/latest/en/user-guide/access/sign-in-methods/) or [First sign-in and account linking for members](http://127.0.0.1:8001/latest/en/user-guide/settings/account/#external-sign-in).

## Repository Layout

```text
.
├── docs/
│   ├── zh/                # Simplified Chinese Markdown sources
│   ├── en/                # English Markdown sources (1:1 paired with docs/zh/)
│   ├── assets/            # Shared screenshots and SVG diagrams (English SVGs under assets/en/)
│   ├── stylesheets/       # Theme customizations
│   └── javascripts/       # External link handler & version/language switcher
├── config/                # Per-locale navigation trees (nav.zh.yml, nav.en.yml)
├── versions.json          # Documentation version manifest (v0.1 aliased as latest)
├── mkdocs.yml             # Shared Zensical site & theme configuration
├── overrides/             # Theme template overrides
├── scripts/               # Bilingual/versioned build script & screenshot optimizer
├── GLOSSARY.md            # Canonical bilingual product terminology
├── adr/                   # Architecture Decision Records
├── firebase.json          # Firebase Hosting site, trailing-slash, and cache-control rules
└── .github/workflows/     # CI validation (pr-check.yml) and deployment (deploy.yml)
```

## Contributing

See [AGENTS.md](AGENTS.md) and [GLOSSARY.md](GLOSSARY.md) for documentation workflow rules, terminology, and style conventions.

1. Add or edit matching Markdown pages under both [`docs/zh/`](docs/zh/) and [`docs/en/`](docs/en/) using identical lowercase kebab-case filenames and explicit `{ #anchor }` IDs.
2. Register new pages in both [`config/nav.zh.yml`](config/nav.zh.yml) and [`config/nav.en.yml`](config/nav.en.yml) and use relative `.md` paths for internal links.
3. Run `make build` to verify pairing, strict Zensical builds for both languages, and zero broken images.

### Screenshot Optimization

Screenshot compression uses Pillow locked in `uv.lock` (no external binaries required). Staged PNGs under `docs/assets/` (>30 KB) are automatically compressed on `git commit` via [`lefthook.yml`](lefthook.yml), and PRs are verified incrementally in CI:

```sh
make images-check BASE=HEAD    # Check local changes, including staged and untracked screenshots
make images-fix BASE=HEAD      # Optimize just those screenshots
make check BASE=upstream/main  # Include branch changes since the merge base, then build both languages
make images-check              # Audit all screenshots, including older ones
make images-fix                # Optimize all screenshots in place
```

Already palette-indexed PNGs and small icons (≤30 KB) are skipped automatically so repeated commits never degrade image quality.

## CI/CD & Hosting

- **PR & Main Check** ([`.github/workflows/pr-check.yml`](.github/workflows/pr-check.yml)): Verifies that PNG screenshots added or modified in pull requests are compressed, then runs `make build` (pairing check + strict `zh` and `en` Zensical builds + image integrity check) on non-draft pull requests and pushes to `main`.
- **Production Deployment** ([`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)): Runs `ALL_VERSIONS=1 make build` on `main` (and manual `workflow_dispatch`), authenticates to GCP via Workload Identity Federation (OIDC), and deploys `site/` to **Firebase Hosting** (`archersmart-user-docs`), served at [https://docs.archersmart.ai/](https://docs.archersmart.ai/).
