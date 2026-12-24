# Versioned Documentation on Firebase Hosting (`versions.json` + Git Refs)

Status: accepted

Archer user documentation deploys atomically to Firebase Hosting (`archersmart-user-docs`, `https://docs.archersmart.ai/`) from the built `site/` directory rather than GitHub Pages (`gh-pages`). Because every `firebase deploy` replaces the live hosting tree, we declare active documentation versions in a root `versions.json` manifest (starting with `v0.1` aliased as `latest`) and assemble all published versions into `site/<version>/{zh,en}/` and `site/latest/{zh,en}/` inside `scripts/build-site.py` before deployment.

## Considered Options

- **Declarative `versions.json` + Git branch/tag source aggregation (chosen)**: Keeps version history in Git source refs (`ref: "HEAD"` for the active version, tagged or release branches such as `v0.1` for frozen versions), allows rebuilding historical versions if CSS or security fixes are needed, avoids committing binary HTML artifacts into a `gh-pages` branch, and matches Firebase Hosting's atomic `site/` deploy model (where Firebase deduplicates identical files between `v0.1/` and `latest/` by hash).
- **`mike` + `gh-pages` branch**: Designed for GitHub Pages; using it with Firebase Hosting would require CI to check out, merge, and force-sync a separate static artifact branch on every release.
- **302 redirect `/latest/*` → `/v0.1/*`**: Locks shared links to a specific version number instead of letting `/latest/<lang>/...` bookmarks track the latest release automatically.

## Consequences

- `site/latest/` is served as a real static route mirroring the `latest` version so bookmarks and external links stay evergreen when `v0.2` ships.
- `make build` builds the current version locally for fast iteration (`v0.1` + `latest`), while `ALL_VERSIONS=1 make build` (used in release CI) checks out and builds any additional Git refs declared in `versions.json`.
- A shared client-side script (`docs/javascripts/locale-version.js`) reads `/versions.json`, renders the Material-styled version switcher in the header, preserves the active language and page path across version switches (with graceful fallback to the version's locale homepage on 404), and automatically shows a localized outdated-version banner whenever the active version is not the `latest` version.
