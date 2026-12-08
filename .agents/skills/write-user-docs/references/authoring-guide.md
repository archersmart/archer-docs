# Archer User Documentation Authoring Guide

Load this reference when writing or updating user documentation. It defines content boundaries, Simplified Chinese writing conventions, and site formatting; see `SKILL.md` for the step-by-step workflow.

## Content Boundaries

- Target people using Archer to get work done: end users handling sessions, files, and tasks, and workspace administrators managing accounts, models, permissions, and integrations.
- Explain only the concepts needed to complete the task. Exclude internal architecture, implementation details, code internals, and private API fields unless they are public configuration an administrator must operate.
- Keep one primary task per page. Split distinct major tasks into separate pages and connect them with links.
- Distinguish verified product behavior, deployment-specific admin differences, and unverified items. State applicable conditions instead of presenting deployment-specific behavior as universal.
- Use fictional, reproducible sample data. Exclude real passwords, API keys, tokens, personal information, and business secrets.

## Simplified Chinese Style & Terminology

- Write concise, plain Simplified Chinese: state directly what to click, what to enter, and what appears. Remove marketing fluff such as `简单易用`, `强大`, or `无缝`.
- Use second person or omit the subject (for example, `打开项目`, `你可以选择模型`). Avoid `笔者` or `本系统致力于`.
- Keep one main action or decision per sentence. Split sequential actions into numbered steps instead of packing multiple conditions into one long sentence.
- Keep official spelling for product and technical names (`Archer`, `Wiki`, `OpenAI`, `MySQL`, `PostgreSQL`, `Slack`) and use one consistent Chinese term per concept across a page.
- Enclose menu items, buttons, fields, tabs, and dialog names in `「」`, matching the target product version verbatim. Format nested paths as `「设置 → 模型」`.
- Format config values, filenames, commands, keyboard shortcuts, and literal user input in backticks. Use obvious placeholders in command examples, such as `YOUR_API_KEY`.
- Use precise action verbs: `点击` (buttons/links), `选择` (menus/options), `填写` (fields), `勾选` (checkboxes), `按` (shortcuts).
- Name headings after reader tasks (for example, `创建自动化任务`) rather than vague labels like `功能介绍` or `相关说明`. Avoid Chinese numeric prefixes (`一、二、三`) unless sequence itself is the topic.

## Page Types & Structure

| Page Type | When to Use | Questions It Must Answer |
| --- | --- | --- |
| Overview | Entry point for a feature area | What it does, who it is for, which pages to read first |
| Quickstart | First-time use | Shortest path to complete one end-to-end task |
| User Guide | Single feature or daily operation | Entry point, prerequisites, steps, outcome, and common branches |
| Tutorial | End-to-end learning | What sample input to use, how to follow step by step, how to verify |
| FAQ | Short, standalone questions | One direct answer per question, linking to canonical pages when needed |
| Troubleshooting | Error or unexpected behavior | Symptom, likely causes, ordered recovery steps, what to report if unresolved |
| Settings / Field Reference | Item-by-item lookup | What each option is, when to use it, and what changing it affects |

Use this skeleton for task pages as needed; omit empty sections instead of padding them:

```markdown
# 完成某个任务

一段话说清本页能帮助谁完成什么。

## 准备工作

- 权限、工作区、模型、资料或其他前提。

## 完成任务

1. 从明确入口开始。
2. 完成一个动作，并说明必要的选项。
3. 提交前检查关键设置。

## 确认结果

说明成功后应看到的页面、状态、文件或结果。

## 下一步

链接自然的后续任务，或说明常见异常去哪里处理。
```

Authoring rules:

- Keep quickstarts to one happy path; move advanced options to the corresponding user guide.
- Give tutorials concrete sample inputs and verifiable outputs rather than abstract steps.
- Use tables for option comparison or field lookup; use numbered lists for sequential actions.
- Maintain each detailed procedure in one canonical page and reuse it elsewhere via a brief summary plus a link.
- Place cautions immediately next to the relevant step. Reserve admonitions for genuine warnings, caveats, or destructive actions.

## Markdown, Navigation & Links

- Use lowercase hyphenated English filenames and place new files in the closest task-oriented section under `docs/`.
- Register each new page once in `mkdocs.yml` under `nav`, ordered by the sequence in which readers perform tasks.
- Align each page's H1 with its `mkdocs.yml` `nav` title. When renaming an H1, keep an explicit anchor if other pages link to it.
- Use relative `.md` paths for internal links (for example, `../user-guide/models.md#add-model`), never localhost URLs or generated `site/` paths.
- Add stable English explicit anchors to cross-referenced headings (for example, `## 添加模型 { #add-model }`) and keep them unchanged when editing heading text.
- Search all inbound references before moving or deleting a page, and update `nav`, overview links, and body links together.
- Tag fenced code blocks with a language (`text`, `sh`, `json`). Use Markdown extensions supported by the current Zensical config.
- Keep copyable paths, commands, and sample text in prose or code blocks rather than inside screenshots.

## Screenshots & Privacy

- Pair every screenshot with a specific step and place it after the text. Skip screenshots when text alone is clear.
- Reuse the feature's existing asset folder or create `docs/assets/<feature>/`. Name files in lowercase hyphenated English describing the screen or state (avoid `image1.png`).
- Write descriptive alt text naming the shown screen or state (for example, `![新建自动化任务表单]`), not generic words like `图片` or `截图`.
- Match the target product version, UI language, and theme; crop out areas unrelated to the step.
- Redact or replace real accounts, URLs, tokens, business data, and customer information. Prefer dedicated fictional demo data.
- Explain numbered callouts immediately below the image while keeping the written steps executable without the screenshot.
- Skip reshooting screenshots when product changes do not affect documented steps.
- Run `make images-check` after adding or replacing PNG screenshots; if any large PNG (>1 MB) can be reduced losslessly, run `make images-fix`.

## Minimum Completion Bar

The page has a clear task, target reader, prerequisites, executable steps, and observable outcome; new pages are reachable from navigation and related docs; fact sources and unverified items are explicit; `make build` passes (and `make images-check` passes when PNGs changed).
