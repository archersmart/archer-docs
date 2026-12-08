# Archer User Documentation Review Checklist

Apply the dimensions relevant to the change; short edits do not need to satisfy every item mechanically. Verify every finding against the actual page and product evidence.

## 1. Product Facts & Audience Boundaries

- Page targets the right reader: end users, workspace administrators, or another explicit role.
- Content stays focused on user tasks without leaking maintainer-only architecture, implementation internals, or unreleased design details.
- Entry points, menus, buttons, fields, permissions, defaults, and outcomes match the target product version.
- Product, platform, and version differences state their conditions instead of generalizing to all deployments.
- Unconfirmed details are not written as settled facts; sample data is clearly fictional.
- Scope matches the product change or user request without unrelated rewrites.

## 2. Task Completeness

- Title and opening paragraph explain what the reader can accomplish; the page centers on one primary task.
- Required workspaces, permissions, models, files, and setup are listed before the steps.
- Step 1 starts from an entry point the reader can actually find rather than assuming a dialog or subpage is already open.
- Steps follow real execution order with clear actions, options, and required inputs.
- Error-prone steps explain recovery or branches instead of leaving readers to guess from error messages.
- An observable success criterion closes the flow (page state, list item, generated file, or expected output).
- Tutorials include concrete examples and verification checks; troubleshooting is organized by symptom and likely cause rather than generic "contact your admin" advice.

## 3. Information Architecture & Links

- New pages appear once in `mkdocs.yml` under a section and order matching reader workflows.
- Page H1 aligns with its `mkdocs.yml` `nav` title; heading renames preserve referenced explicit anchors.
- Pages are reachable from relevant overviews or body links without duplicating canonical procedures.
- Internal links use valid relative `.md` paths and anchors—never localhost URLs or generated `site/` paths.
- Cross-referenced headings use stable English explicit anchors.
- Moving, renaming, or deleting a page updates `nav`, overview links, body references, and asset paths together.
- "Next steps" links lead to natural follow-up tasks without pointless link loops.

## 4. Simplified Chinese Style & Markdown

- Prose is concise and direct, free of marketing slogans, filler intros, or repeated conclusions.
- Concepts, UI labels, and product names are spelled consistently and match the target version UI.
- Menus, buttons, and fields use `「」`; config values, filenames, commands, and shortcuts use backticks.
- Each step highlights one primary action; tables are used for lookup/comparison rather than sequential procedures.
- Heading levels are sequential; lists, admonitions, and fenced code blocks render cleanly under Zensical.
- Sample commands are copyable, use obvious placeholders, and avoid author-machine-specific paths.

## 5. Screenshots, Examples & Privacy

- Images support a specific step and carry descriptive alt text naming the screen or outcome.
- Screenshot version, UI language, and theme match the documentation target, and visible labels match the written steps.
- Screenshots are cropped to the relevant area, and any numbered callouts are explained below the image.
- Written steps remain executable without the screenshot; copyable commands, paths, and values are not trapped inside images.
- Screenshots, examples, and logs contain no real passwords, API keys, tokens, personal info, customer data, or business secrets.
- New images live in the appropriate `docs/assets/<feature>/` folder with descriptive filenames, valid links, and pass `make images-check`.

## 6. Verification & Delivery

- `make build` ran and passed; any failures are reported verbatim rather than bypassed by weakening checks.
- `make images-check` ran and passed when PNG screenshots were added or updated.
- Navigation, screenshot, table, and layout changes were inspected in local preview (`make serve`).
- A passing build is reported as a passing site check—never as proof of unverified product behavior.
- Handoff notes list fact sources, changed scope, checks run, and unverified items.
- Every substantive review finding cites `path:line`, concrete reader impact, and a minimal actionable fix.
