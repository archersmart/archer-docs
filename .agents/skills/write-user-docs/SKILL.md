---
name: write-user-docs
description: Use when writing, rewriting, or reorganizing Archer Simplified Chinese user documentation—quickstart, user guides, tutorials, FAQs, troubleshooting, or navigation. Organizes content around user tasks, verifies product facts, and applies repository terminology, link, and screenshot conventions.
---

# Write User Docs

Help the reader complete a task and verify the result—do not inventory UI widgets.

## Workflow

1. **Define audience, task, and outcome**
   - Identify whether the reader is an end user or a workspace administrator, what they need to accomplish, and what confirms success.
   - Choose one primary page type: overview, quickstart, user guide, tutorial, FAQ, troubleshooting, or settings reference.
   - Read sibling pages and adjacent entries in `mkdocs.yml` to inherit established structure.
   - **Done when:** You can state "who accomplishes what on this page" in one sentence and have chosen one primary page type.

2. **Verify product facts**
   - Ground behavior in the target product version using the live UI, user-provided screenshots or recordings, or confirmed change notes.
   - Read [Authoring Guide](references/authoring-guide.md) for Simplified Chinese style, UI label formatting, Markdown, links, and screenshot rules.
   - Use existing docs to check terminology and related pages, never as sole proof of current product behavior.
   - Record unverified details as open items for handoff rather than stating guesses as confirmed steps.
   - **Done when:** Every entry point, UI label, prerequisite, and outcome is backed by a source or explicitly marked unverified.

3. **Choose the canonical page and bound scope**
   - Extend an existing topic page before creating a new file so each procedure has a single source of truth.
   - Search with `rg` for the same task, UI label, or similar heading before adding a new page.
   - Search inbound links before renaming headings, editing anchors, or moving pages; preserve explicit anchors that are still referenced.
   - **Done when:** Each topic has one canonical location and every modified file maps directly to the user task.

4. **Write in task order**
   - Open with what the page helps the reader accomplish rather than internal architecture.
   - List required permissions, workspaces, models, files, or setup, then write steps in actual execution order.
   - Give one clear action and UI location per step; place common failure branches immediately after the step where they happen.
   - Close with an observable success result and link to the natural next task when one exists.
   - **Done when:** A reader can move from a known entry point to a verifiable outcome without reading developer docs.

5. **Integrate with the site**
   - Register new pages once in `mkdocs.yml` under the right section, align the page H1 with its `nav` title, and link from relevant overviews or task entry points.
   - Use relative `.md` links for internal pages and stable English explicit anchors (`{ #... }`) for headings referenced across pages.
   - Place screenshots in the feature's folder under `docs/assets/`, provide descriptive alt text, redact credentials and business data, and run `make images-fix` on large PNGs.
   - **Done when:** The page is reachable from navigation and related docs, with no orphan pages, broken anchors, duplicate nav entries, or unoptimized large PNGs.

6. **Verify and deliver**
   - Run `make build` and resolve any warnings or errors introduced by your changes.
   - Run `make images-check` when adding or replacing PNG screenshots.
   - Use `make serve` to inspect navigation, screenshots, tables, or layout changes.
   - Include modified pages, fact sources, checks run, and items still needing product confirmation in your handoff.
   - **Done when:** Strict build passes, applicable image and visual checks are done, and unverified items are clearly separated from verified facts.
