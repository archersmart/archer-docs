# Archer Industrial Platform Documentation

This repository contains the Simplified Chinese product user documentation for Archer (desktop app, team web app, and workspace administration)—not developer, API, or internal architecture docs. The site is built with Zensical, with dependencies managed by `uv` and `uv.lock`.

## Common Commands

```sh
make install       # Install locked dependencies
make serve         # Preview locally at http://127.0.0.1:8001
make build         # Run strict build (validates config, links, and anchors)
make images-check  # Check large PNG screenshots (>1 MB) for lossless savings
make images-fix    # Losslessly optimize large PNG screenshots in place
```

## Documentation Workflows

- Writing, rewriting, or reorganizing user docs: use [write-user-docs](.agents/skills/write-user-docs/SKILL.md) for the task-first workflow, Chinese style rules, links, and screenshot conventions.
- Syncing docs after product, UI, screenshot, or release changes: use [sync-product-docs](.agents/skills/sync-product-docs/SKILL.md) to map product changes to affected pages before making minimal updates.
- Reviewing a doc diff, PR, or pre-release build: use [review-user-docs](.agents/skills/review-user-docs/SKILL.md) to check product accuracy, task completeness, navigation, screenshot privacy, and build results.

Run `make build` after edits, and run `make images-check` when adding or updating PNG screenshots. When changing navigation, screenshots, tables, or layout, inspect the rendered pages with `make serve`. Report which checks ran and list any unverified product behavior in your handoff.
