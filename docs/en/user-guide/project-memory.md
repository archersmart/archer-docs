# Project Memory { #project-memory }

**Long-term memory** is a core component of Archer [RSI Self-Improvement](rsi-self-improvement.md). It has two layers: **Session memory** and **Project memory**. Archer distills confirmed project facts from settled sessions in the background and injects them into later sessions. You do not need to repeat metric definitions or environment constraints in every new conversation.

## Understand Session Memory and Project Memory { #memory-layers }

| Layer | Scope | Stored Content and Trigger |
| --- | --- | --- |
| **Session memory** | Current session | After each settled turn that produces confirmed progress or decisions, Archer updates `.memory/<session-id>.md` in the project directory. This file preserves manual notes alongside automated summaries so long tasks can continue accurately and supply candidate clues for project memory. |
| **Project memory** | Entire project (cross-session) | After a session remains idle, the background learning pipeline combines session notes with raw tool evidence to distill cross-session facts into one plain-text `memory.md` file per project. Subsequent requests in the project inject the latest memory automatically. |

The project memory document uses four fixed sections, with one fact per line:

- **Project Conventions**: Project standards such as report formats, timezone rules, historical cutoff dates, and delivery formats.
- **Procedural Knowledge**: Operating procedures such as metric calculation methods, backtest prerequisites, and analysis workflows.
- **Project Map**: Project scope and goals so the agent understands the project context quickly.
- **Environment and Integration**: Environment and integration facts such as API parameter constraints, sandbox boundaries, and tool behavior.

## View Project Memory { #view-memory }

1. Hover over a project name in the left sidebar, click `...`, and choose **Project memory**.
2. Review the learned facts in the dialog. The top status line displays the line count and byte budget (for example, `20 lines · 1962/12288 bytes`).
3. If the document exceeds the per-turn injection budget, the status line shows **Truncated in injection**. Extra lines are not discarded, and Archer can still read the full memory file by path when needed.

![Project memory dialog with distilled facts](../assets/user-guide/projects/project-memory-panel.png)

## Edit or Clear Project Memory { #edit-and-clear }

You retain full control over the memory document. You can fix inaccurate lines or reset the project's memory at any time:

1. Click **Edit** in the top-right corner of the **Project memory** dialog to open raw Markdown editing mode.
2. Keep the four `## ` section headings. Add, edit, or delete entries using `- one fact` per line, then click **Save**.
3. If another window or the background pipeline updates the document while you edit, Archer flags a conflict. Click **Load latest** to prevent silent overwrites.

![Edit raw project memory document](../assets/user-guide/projects/project-memory-edit.png)

4. To reset all memory for the project, click **Clear all memory** in the top-right corner and confirm. **Clearing cannot be undone.** Active sessions stop carrying old memory starting on the next turn. Clearing memory never deletes chat history, business system data, or external backups.

## Control Project and Session Learning { #learning-controls }

You can pause or resume automatic learning at either the project level or the session level:

- **Project-level toggle**: Switch **Learn from this project** at the top left of the **Project memory** dialog. Turning it off pauses cross-session distillation for this project. The existing memory document stays intact and continues to inject, and active sessions still update their session notes.
- **Session-level toggle**: Click **More session actions** (`...`) at the top of a session and toggle **Learn from this conversation** (**On** / **Off**). Turning it off stops automatic session-note updates and excludes the session from background project-memory distillation. Use this for temporary brainstorming or one-off tests.

![Learn from this conversation toggle in the session menu](../assets/user-guide/projects/session-learning-menu.png)

## Safety and Anti-Pollution Safeguards { #safety }

Archer enforces four safeguards to prevent wrong guesses or sensitive data from polluting long-term memory:

- **Propose-commit separation**: Neither the chat model nor the background distillation model can write memory files directly. Models only propose line-level edits, which deterministic application code validates before saving.
- **Evidence and deduplication checks**: Every distilled line must be backed by a user decision or tool output. Unsupported guesses, drafts from incomplete runs, sensitive credentials, and near-duplicate entries are blocked automatically.
- **Low-priority data channel**: Project memory is injected as reference data during requests. It never enters the system prompt, cannot override [Agent Profiles](settings/agent-profiles.md), and never grants extra permissions.
- **Manual edits take precedence**: After you edit or clear memory manually, your change takes effect on the next turn. Queued background proposals cannot overwrite your edits.

## Next Steps { #next-steps }

- See how long-term memory works with Wiki, Skills, and Agent Profiles: [RSI Self-Improvement](rsi-self-improvement.md)
- Store shared documents and verified replies in a team knowledge base: [Wiki Overview](wiki/index.md)
- Turn verified recurring steps into reusable Skills: [Skills](skills.md)
- Manage customer shorthands and entity bindings as a table or graph in Smart sales: [Memory management](workbenches/sales-orders/memory-management.md)
