# Archer Industrial Platform

[简体中文](README.md) · **English**

[![PR Check](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml/badge.svg)](https://github.com/archersmart/archer-docs/actions/workflows/pr-check.yml)
[![Deploy Documentation](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/archersmart/archer-docs/actions/workflows/deploy.yml)

This repository contains the Simplified Chinese user guide for Archer, an AI assistant for manufacturing teams. Archer helps you organize shift handover notes, summarize spreadsheets, and draft reports. The guide covers the desktop app and the team web app.

## Start reading

- The [documentation home](docs/index.md) helps you find a guide by task.
- [Using Archer for the first time](docs/quickstart.md) walks you through opening a session and sending your first message.
- The [shift handover tutorial](docs/tutorials/shift-handover.md) shows how to upload a sample file and check the results.
- See [troubleshooting](docs/troubleshooting.md) for sign-in, model, and attachment problems.

## Install dependencies

The site uses [Zensical](https://zensical.org/) with its compatible `mkdocs.yml` configuration. Install Python 3.11 or newer, [`uv`](https://docs.astral.sh/uv/getting-started/installation/), and `make`, then run this command from the repository root:

```sh
make install
```

## Preview locally

```sh
make serve
```

The preview refreshes when you edit a Markdown file. [Open the local preview](http://127.0.0.1:8001/).

Use the `HOST` and `PORT` variables to change the listening address or port, for example `make serve PORT=8080`.

## Build the site

```sh
make build
```

The strict build checks internal links and heading anchors, then writes the static files to `site/`.

Run `make clean` to remove the generated site files, or `make help` to see all available shortcuts.

## Maintain the documentation

1. Create or edit Markdown pages in the appropriate section of [`docs/`](docs/). Use lowercase English filenames with hyphens. Organize screenshots by topic under `docs/assets/`.
2. Add new pages to `nav` in [`mkdocs.yml`](mkdocs.yml). Use relative paths to `.md` files for internal links.
3. Use the reader’s task as the title. Explain where to start, what to click, and how to confirm it worked. Check the interface labels against the target Archer version, then run `make build`.

### Check and optimize screenshots

Install [Oxipng 10.2.1](https://github.com/oxipng/oxipng/releases/tag/v10.2.1) and add it to `PATH`.

```sh
make images-check   # Read-only; fails if lossless savings are available
make images-fix     # Replaces only PNGs that get smaller
```

By default, these targets scan real PNGs over 1,000,000 bytes in `docs/assets/` without changing dimensions or paths. Set `PNG_MIN_BYTES=0` to check every PNG, or `OXIPNG=/path/to/oxipng` to use another executable location.

To check screenshots before committing, enable the Git hook once per clone:

```sh
git config --local core.hooksPath .githooks
```

The hook checks staged content without changing files and skips commits that do not change PNGs. If it fails, run `make images-fix`, then stage the images again before committing. CI continues to build the docs without running the image check. If you already use `core.hooksPath`, call `.githooks/pre-commit` from your existing hook instead of replacing your setup.
