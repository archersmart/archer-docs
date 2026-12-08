---
name: sync-product-docs
description: Use when Archer UI, product behavior, screenshots, or release details change and user documentation must be updated. Maps product diffs, PRs, release notes, screenshots, or change lists to affected pages and applies minimal, consistent updates across steps, terminology, navigation, and images.
---

# Sync Product Docs

Map **product change → reader impact → doc pages** before editing. Update every affected page consistently without rewriting unrelated content.

## Workflow

1. **Establish the change baseline**
   - Confirm the target product version or scope and available evidence: product diff, PR, release notes, screenshots, recordings, or a confirmed change list.
   - Separate user-visible changes from internal-only changes; internal refactors rarely require user-doc updates.
   - List open questions before editing when UI or behavior evidence is missing; never infer user workflows from variable names or outdated screenshots.
   - **Done when:** Every change has a target version, fact source, and reader impact, or is explicitly listed as unverified.

2. **Build the documentation impact inventory**
   - Search with `rg` for feature names, old UI labels, related commands, page paths, and screenshot references.
   - Inspect `mkdocs.yml`, feature overviews, quickstart, FAQs, troubleshooting, and related tutorials—not only the main feature page.
   - Search inbound links to affected pages and explicit anchors to capture rename or move impact.
   - **Done when:** Every user-visible change maps to concrete pages, sections, or screenshots backed by search rather than guesswork.

3. **Plan minimal updates**
   - Categorize work into copy/label updates, step updates, screenshot replacements, new pages, navigation changes, or removals.
   - Update existing canonical pages first; create a new page only when a new task cannot fit naturally into an existing one.
   - Follow [Authoring Guide](../write-user-docs/references/authoring-guide.md) for style, links, and screenshot conventions.
   - **Done when:** Every file in the edit list has a clear reason and unrelated pages or formatting-only churn are excluded.

4. **Sync content and assets**
   - Update step order, prerequisites, outcomes, and failure branches to match the new workflow—not just button labels.
   - Keep referenced file paths and explicit anchors intact; if a move is required, update `mkdocs.yml` and all inbound references together.
   - Reshoot screenshots only when outdated visuals hinder comprehension or show stale UI. Match the target version, redact sensitive data, and run `make images-fix` on large PNGs.
   - Follow the repository's existing release-notes policy; avoid duplicating external release pages unless requested.
   - **Done when:** Copy, steps, links, and screenshots reflect the new behavior consistently, with no stale workflow left as current.

5. **Check for stale references and regressions**
   - Re-search old feature names, old UI labels, and replaced paths to verify any remaining hits are intentional (such as historical notes).
   - Run `make build`, run `make images-check` if PNGs changed, and inspect affected pages, navigation, and screenshots via `make serve`.
   - For pre-release syncs, run through [Review Checklist](../review-user-docs/references/review-checklist.md) on the changed scope.
   - **Done when:** Strict build passes, affected pages are verified, and cross-page links and anchors remain valid.

6. **Deliver the sync summary**
   - List product sources, updated pages, added or replaced screenshots, and checks run.
   - Separately list uncovered legacy docs, unverified branches, and missing product evidence.
   - **Done when:** Reviewers can distinguish synced facts from unverified items and trace each doc edit back to a product change.
