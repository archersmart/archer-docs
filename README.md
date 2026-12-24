# Archer User Documentation

**English** · [简体中文](README.zh-CN.md)

[![PR Check](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml)
[![Deploy Documentation](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml)

**Live site:** [docs.archersmart.ai](https://docs.archersmart.ai/)

This repository hosts the Simplified Chinese end-user documentation for **Archer**, an industrial AI platform for manufacturing teams. It covers the desktop app, team web app, data & semantic modeling, Wiki knowledge base, messaging channels, automation, and workspace administration.

> Looking for contributor or architecture docs? Visit [developers.archersmart.ai](https://developers.archersmart.ai/).

## Documentation Map

| Section | Start Here |
| --- | --- |
| **Overview & Quickstart** | [Documentation Home](docs/index.md) · [First-Time Quickstart](docs/quickstart.md) |
| **Installation & Login** | [Desktop App](docs/installation/desktop.md) · [Team Web App](docs/installation/web.md) |
| **Core Workspace** | [Models](docs/user-guide/models.md) · [Projects & Sessions](docs/user-guide/projects-and-sessions.md) · [Attachments & Results](docs/user-guide/attachments-and-results.md) · [Skills](docs/user-guide/skills.md) |
| **Data & Semantic Modeling** | [Databases](docs/user-guide/data-sources/index.md) · [Semantic Modeling](docs/user-guide/semantic-modeling/index.md) · [API Integration](docs/user-guide/api/index.md) |
| **Wiki Knowledge Base** | [Wiki Overview](docs/user-guide/wiki/index.md) · [End-to-End Example](docs/user-guide/wiki/example.md) |
| **Channels & Automation** | [Messaging Channels](docs/user-guide/channels/index.md) · [Automated Tasks](docs/user-guide/automation/index.md) |
| **Access & Administration** | [Access & Permissions](docs/user-guide/access/index.md) · [Audit Logs](docs/user-guide/access/audit.md) |
| **Tutorials & Help** | [Shift Handover Tutorial](docs/tutorials/shift-handover.md) · [FAQ](docs/faq.md) · [Troubleshooting](docs/troubleshooting.md) · [Release Notes](docs/release-notes.md) |

## Local Development

The site is built with [Zensical](https://zensical.org/) using the compatible [`mkdocs.yml`](mkdocs.yml) configuration and [`uv`](https://docs.astral.sh/uv/getting-started/installation/) for locked Python dependencies.

### Prerequisites

- Python 3.11+
- [`uv`](https://docs.astral.sh/uv/getting-started/installation/)
- `make`

### Common Commands

```sh
make install       # Install locked dependencies with uv
make serve         # Start live preview at http://127.0.0.1:8001/
make build         # Run strict build (validates links and heading anchors into site/)
make images-check  # Check large PNGs (>1 MB) for lossless savings without modifying files
make images-fix    # Losslessly optimize large PNGs in place
make clean         # Remove generated site/ output
```

Override the preview host or port with `HOST` and `PORT`, for example `make serve PORT=8080`. Run `make help` to list all targets.

## Repository Layout

```text
.
├── docs/                  # Simplified Chinese Markdown sources & docs/assets/ screenshots
├── mkdocs.yml             # Site configuration, theme, and navigation tree
├── firebase.json          # Firebase Hosting site, trailing-slash, and cache-control rules
├── overrides/             # Theme template overrides
├── scripts/               # Screenshot optimization utility
└── .github/workflows/     # CI validation (pr-check.yml) and deployment (deploy.yml)
```

## Contributing

See [AGENTS.md](AGENTS.md) for documentation workflow rules and style conventions.

1. Add or edit Markdown pages under [`docs/`](docs/) using lowercase kebab-case filenames, and organize screenshots by topic under `docs/assets/`.
2. Register new pages under `nav` in [`mkdocs.yml`](mkdocs.yml) and use relative `.md` paths for internal links.
3. Structure guides around user tasks—state where to start, what to click, and how to confirm success—verify UI labels against the target Archer release, and run `make build`.

### Screenshot Optimization

Install [Oxipng 10.2.1](https://github.com/oxipng/oxipng/releases/tag/v10.2.1) and add it to `PATH`:

```sh
make images-check   # Read-only; fails if lossless savings are available
make images-fix     # Replaces only PNGs that get smaller
```

By default, only real PNG files over 1,000,000 bytes in `docs/assets/` are checked, without altering dimensions or paths. Set `PNG_MIN_BYTES=0` to check all PNGs, or `OXIPNG=/path/to/oxipng` to specify the binary path.

To run the check automatically before committing screenshots, enable the repository Git hook once per clone:

```sh
git config --local core.hooksPath .githooks
```

The hook checks staged PNGs read-only and skips commits without PNG changes. If it fails, run `make images-fix` and re-stage the updated images. If you already use a custom `core.hooksPath`, invoke `.githooks/pre-commit` from your existing hook.

## CI/CD & Hosting

- **PR & Main Check** ([`.github/workflows/pr-check.yml`](.github/workflows/pr-check.yml)): Runs `uv run --locked zensical build --strict` on non-draft pull requests and pushes to `main`.
- **Production Deployment** ([`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)): Pushes to `main` (and manual `workflow_dispatch` on `main`) authenticate to GCP via Workload Identity Federation (OIDC) and deploy `site/` to **Firebase Hosting** (`archersmart-user-docs`), served at [https://docs.archersmart.ai/](https://docs.archersmart.ai/). Infrastructure is managed in `archersmart/archer-infra`.
