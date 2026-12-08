---
name: review-user-docs
description: Use when reviewing or pre-release checking Archer user documentation—diffs, PRs, single-page audits, or site-wide reviews. Evaluates product facts, task completeness, audience boundaries, navigation links, screenshot privacy, and build results, reporting evidence-backed findings with file and line numbers.
---

# Review User Docs

Judge every change by whether a reader can complete the task safely and accurately. Report findings only by default; edit files only when the user asks you to fix them.

## Workflow

1. **Establish the actual review scope**
   - Record the branch, commit range, or file list, and read the real diff with enough surrounding context.
   - Inspect related `mkdocs.yml` navigation, linked pages, and screenshots rather than reviewing an isolated snippet.
   - Use author summaries to orient, never as proof; base findings on actual pages, product evidence, and check output.
   - **Done when:** You can list the changed pages and their ripple effects without attributing pre-existing issues to the current change.

2. **Walk each reader task**
   - Load [Review Checklist](references/review-checklist.md) and evaluate all six dimensions: product facts, task completeness, architecture/links, style/Markdown, screenshots/privacy, and verification.
   - Trace each workflow from the reader's starting point: clear entry point, stated prerequisites, understandable options, and verifiable outcome.
   - Check product evidence when behavior looks questionable; place unconfirmable behavior under `Unverified` instead of reporting speculation as a defect.
   - **Done when:** Every primary task in scope has been traced through both its success path and common failure branches—not just copy-edited.

3. **Verify every finding**
   - Give `path:line`, concrete reader impact, and the minimal fix direction for each finding.
   - Check related pages and inbound links before reporting duplication, broken links, staleness, or omissions.
   - Separate regressions introduced by this change from older issues; label the latter `Pre-existing (out of scope)`.
   - **Done when:** Every substantive finding has verifiable evidence, and pure personal preference is omitted.

4. **Run applicable checks**
   - Run `make build` when docs or site configuration changed, and report the actual output.
   - Run `make images-check` when PNG screenshots changed.
   - Use `make serve` to visually inspect navigation, screenshots, tables, or layout changes.
   - State verification limits explicitly when visual checks could not run or target product evidence is unavailable.
   - **Done when:** The report distinguishes content review, automated checks, and visual checks, and never marks skipped checks as passed.

5. **Report in standard format**

```markdown
## Review Verdict: <Pass | Pass with Suggestions | Changes Requested>

Scope: <branch, commit range, or files>

### Blocking
- **[Finding title]** (`path/to/file.md:line`)
  - Evidence: verifiable product fact, page content, or check output.
  - Impact: wrong action the reader would take or why the task cannot succeed.
  - Suggested fix: minimal change to resolve.

### Should Fix
- ...

### Optional
- ...

### Unverified
- Missing product evidence or skipped checks; write "None" if fully verified.
```

Severity definitions:

- **Blocking**: Fabricated or incorrect product behavior, unsafe instructions, exposed credentials or private data, or build failures introduced by this change.
- **Should Fix**: Missing prerequisites or outcomes, unclear entry points, broken links or navigation, screenshots contradicting written steps, or clear duplication causing maintenance drift.
- **Optional**: Conciseness, consistency, or readability improvements that do not block task completion.

When there are no `Blocking` or `Should Fix` items, say so directly rather than manufacturing findings.
