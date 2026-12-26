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
| **Access & Administration** | [Access & Permissions](docs/en/user-guide/access/index.md) · [Audit Log](docs/en/user-guide/access/audit.md) | [访问与权限](docs/zh/user-guide/access/index.md) · [审计日志](docs/zh/user-guide/access/audit.md) |
| **Tutorials & Help** | [Shift Handover](docs/en/tutorials/shift-handover.md) · [FAQ](docs/en/faq.md) · [Troubleshooting](docs/en/troubleshooting.md) · [Release Notes](docs/en/release-notes.md) | [整理交接班记录](docs/zh/tutorials/shift-handover.md) · [常见问题](docs/zh/faq.md) · [故障排查](docs/zh/troubleshooting.md) · [版本说明](docs/zh/release-notes.md) |

## Local Development

The site is built with [Zensical](https://zensical.org/) using the shared [`mkdocs.yml`](mkdocs.yml), per-locale navigation configs under [`config/`](config/), and [`scripts/build-site.py`](scripts/build-site.py), with Python dependencies locked by [`uv`](https://docs.astral.sh/uv/getting-started/installation/).

### Prerequisites

- Python 3.11+
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- `make`

### Common Commands

```sh
make install        # Install locked dependencies with uv and register lefthook git hooks
make serve          # Start live Chinese preview at http://127.0.0.1:8001/
make serve LANG=en  # Start live English preview at http://127.0.0.1:8001/
make serve-all      # Build and serve full /<version>/<lang>/ site locally (test switchers & auto-redirect)
make check-pairing  # Verify zh/en page, explicit anchor, and navigation parity
make build          # Run pairing check, strict zh & en builds, and image check into site/
make images-check   # Check PNG screenshots (>30 KB) for compression savings without modifying files
make images-fix     # Optimize PNG screenshots (>30 KB) in place (idempotent Pillow PNG)
make clean          # Remove generated site/ and .build/ directories
```

Override the preview host or port with `HOST` and `PORT`, for example `make serve LANG=en PORT=8080`. Set `ALL_VERSIONS=1 make build` to build archived Git refs listed in [`versions.json`](versions.json).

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
make install        # Installs locked uv dependencies and registers lefthook hooks
make images-check   # Read-only; fails if compressible truecolor PNGs (>30 KB) are found
make images-fix     # Compresses PNGs in place (idempotent 256-color Median-Cut PNG)
```

Already palette-indexed PNGs and small icons (≤30 KB) are skipped automatically so repeated commits never degrade image quality.

## CI/CD & Hosting

- **PR & Main Check** ([`.github/workflows/pr-check.yml`](.github/workflows/pr-check.yml)): Verifies that PNG screenshots added or modified in pull requests are compressed, then runs `make build` (pairing check + strict `zh` and `en` Zensical builds + image integrity check) on non-draft pull requests and pushes to `main`.
- **Production Deployment** ([`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)): Runs `ALL_VERSIONS=1 make build` on `main` (and manual `workflow_dispatch`), authenticates to GCP via Workload Identity Federation (OIDC), and deploys `site/` to **Firebase Hosting** (`archersmart-user-docs`), served at [https://docs.archersmart.ai/](https://docs.archersmart.ai/).
