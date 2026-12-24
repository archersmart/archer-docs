# Multilingual Zensical Architecture (`docs/zh` + `docs/en`)

Status: accepted

Archer user documentation serves both Simplified Chinese (`zh`) and English (`en`) audiences under `/<version>/<lang>/...` URLs while keeping `zensical==0.1.5` locked in `uv.lock`. Because Zensical `0.1.5` does not ship a built-in `mkdocs-static-i18n` plugin and builds a full site in under 0.5 seconds, we split Markdown sources into `docs/zh/` and `docs/en/`, share static assets under `docs/assets/`, `docs/stylesheets/`, and `docs/javascripts/` (with optional per-locale overrides under `docs/assets/en/`), and run two strict Zensical builds from a single shared base `mkdocs.yml` plus per-locale `config/nav.{zh,en}.yml` via `scripts/build-site.py`.

## Considered Options

- **Directory-per-locale + dual Zensical builds (chosen)**: Keeps `zensical==0.1.5` with zero unmaintained third-party plugin risk, isolates Chinese and English search indexes and UI chrome (`theme.language`), preserves existing relative `assets/...` links via `.build/<lang>/` symlink staging, and preserves fast single-locale `make serve` hot reload.
- **Suffix-per-file with `mkdocs-static-i18n` or community `zensical-i18n`**: Would either require downgrading away from Zensical to legacy MkDocs or depending on pre-1.0 community wrappers outside the locked toolchain.

## Consequences

- Every Markdown page must exist at the identical relative path in both `docs/zh/` and `docs/en/` with matching explicit `{ #anchor }` IDs; `scripts/build-site.py` enforces this pairing check during `make build` and PR CI.
- Root and version entry URLs (`/`, `/latest/`, `/<version>/`) serve lightweight static HTML redirectors that check `localStorage` first and fall back to browser `navigator.languages` (`zh*` → `zh`, all others → `en`), while explicit language deep links (`/<version>/<lang>/...`) are never forcefully redirected.
- Switching languages in the header preserves the active version, relative page path, and `#anchor`, gracefully falling back to the target locale's homepage if a page does not exist.
