# Archer Industrial Platform Documentation

This repository contains the bilingual (Simplified Chinese and English) product user documentation for Archer (desktop app, team web app, and workspace administration)—not developer, API, or internal architecture docs. The site is built with Zensical into versioned, localized routes (`/<version>/<lang>/` and `/latest/<lang>/`), with dependencies managed by `uv` and `uv.lock`.

## Source Layout

- `docs/zh/`: Simplified Chinese Markdown pages (paired 1:1 with `docs/en/`).
- `docs/en/`: English Markdown pages (same relative paths and explicit `{ #anchor }` IDs as `docs/zh/`).
- `docs/assets/`, `docs/stylesheets/`, `docs/javascripts/`: Shared static assets (optional English-specific diagrams live under `docs/assets/en/`).
- `config/nav.zh.yml` and `config/nav.en.yml`: Per-locale navigation trees and site metadata.
- `versions.json`: Documentation version manifest (`v0.1` aliased as `latest`).
- `GLOSSARY.md` and `adr/`: Canonical bilingual domain terms and architecture decision records.

## Common Commands

```sh
make install        # Install locked dependencies and register lefthook git hooks
make serve          # Preview Chinese locally at http://127.0.0.1:8001 (use DOCS_LANG=en for English)
make serve-all      # Build and preview full multi-language/versioned site locally
make preview        # Serve existing site/ without a rebuild
make check          # Check local PNG changes and build both languages (BASE=upstream/main for branch changes)
make check-pairing  # Verify zh/en file, explicit anchor, and navigation parity
make build          # Run pairing check, strict zh & en builds, and image integrity check
make images-check   # Audit all PNG screenshots over 30 KB (BASE=HEAD for local changes)
make images-fix BASE=HEAD  # Optimize locally changed PNG screenshots only
```

## Documentation Workflows

- Writing, rewriting, or reorganizing user docs: use [write-user-docs](.agents/skills/write-user-docs/SKILL.md) for the task-first workflow, style rules, links, and screenshot conventions. Keep `docs/zh/` and `docs/en/` in sync and preserve explicit `{ #anchor }` IDs across both locales.
- Syncing docs after product, UI, screenshot, or release changes: use [sync-product-docs](.agents/skills/sync-product-docs/SKILL.md) to map product changes to affected pages before making minimal updates.
- Reviewing a doc diff, PR, or pre-release build: use [review-user-docs](.agents/skills/review-user-docs/SKILL.md) to check product accuracy, task completeness, navigation, screenshot privacy, and build results.

Run `make build` after edits, and run `make images-check` when adding or updating PNG screenshots. When changing navigation, screenshots, tables, or layout, inspect the rendered pages with `make serve` or `make serve-all`. Report which checks ran and list any unverified product behavior in your handoff.
