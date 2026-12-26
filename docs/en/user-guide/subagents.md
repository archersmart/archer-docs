# Subagents { #subagents }

Use **Subagents** to split complex work into parallel tracks inside one session. You can track each Subagent, message it directly, or stop it safely at any time.

## How Subagents Work { #how-it-works }

Think of your main chat agent as a **team lead (`lead`)**. When a job has many parts, the lead does not have to do everything alone. It calls in **specialist helpers (Subagents)** to handle focused pieces in parallel.

- **Your main session is `lead`**: Your regular chat is the root session at depth `0`.
- **Subagents work in parallel**: Each Subagent gets its own transcript. One helper checks vibration data while another audits coolant logs.
- **Results report back automatically**: When a Subagent finishes, Archer sends its result back to its parent. The lead combines every finding for you.
- **Nested helpers form a Collaboration tree**: When your workspace allows depth above `1`, a Subagent can delegate to another helper. This hierarchy forms a **Collaboration tree**, such as `lead / rca-reviewer / checker`.

### Two Modes: Spawn and Fork { #spawn-vs-fork }

Your main agent picks the right mode based on the job.

| Item | `spawn` (Fresh helper) | `fork` (Copy of current context) |
| --- | --- | --- |
| Simple analogy | Hire a new specialist and hand them a clear brief. | Photocopy the lead's notes so far and ask a reviewer to check them. |
| Starting transcript | Starts empty with only the delegated prompt. | Copies the parent transcript through the latest finished turn, plus attachment snapshots. |
| Profile and model | Can use any allowed Agent profile or model. | Keeps the parent Agent profile and Wiki setting. Reuses the parent model by default to keep KV cache hits. |
| Best for | Independent sub-tasks, parallel reports, read-only audits. | Cross-checks, reviews, or second opinions that need full context. |

## Prerequisites { #prerequisites }

- Subagents are enabled by default in Archer. Your session's Agent profile must include Subagent tools (the built-in `standard` profile includes them).
- Each workspace defaults to a max depth of `1` and up to `8` active Subagents per tree. Workspace admins can change these limits in [Settings → Subagent](settings/subagents.md).
- If a platform admin sets the platform parallelism ceiling to `0`, all new Subagent starts and wakes are disabled across the deployment.

## Delegate Tasks to Subagents { #delegate-tasks }

You do not need to type special tool commands. Describe the parallel work or review you want in plain language.

1. Open a session in your project.
2. Describe each sub-task, its file boundary, and the final summary you want.

```text
Run two Subagents in parallel to investigate this CNC spindle anomaly:
1. Have vibration-analyst analyze data/vibration_fft.csv and write reports/vibration.md.
2. Have coolant-auditor inspect coolant and tool-change logs in read-only mode without editing files.
Then fork a reviewer Subagent to cross-check both findings and give me one summary table here.
```

3. Send your message. The lead launches the Subagents and shows live progress in your session.

!!! tip "Keep parallel writes clean"
    Assign each Subagent its own output file or folder. This prevents two helpers from editing the same file at once.

### Delegate Parallel Image Tasks { #delegate-image-tasks }

When your workspace has a **Default image model** configured (see [Model Configuration](models.md#default-model)), you can ask `lead` to delegate multiple image generation or editing tasks in parallel:

- Reference images uploaded in the main session are authorized and passed to image Subagents automatically without re-uploading.
- When a Subagent finishes, its **Settlement notice** in the main timeline includes clickable generated-image chips for quick preview and comparison.
- See [Image Generation → Delegate Parallel Image Tasks to Subagents](image-generation.md#delegate) for full steps.

## Track Subagent Progress { #monitor-progress }

Subagents never clutter your left session list. Archer keeps all Subagent activity inside four clear places in your main session.

- **Left sidebar badge**: When Subagents run, the root session shows a live active-count badge.
- **Inline chat rows and grouped live turns**: Your timeline groups live Subagent activity within a turn into a compact collapsible card showing each helper's name, brief, elapsed time, and status. When a Subagent finishes, an expandable **Settlement notice** appears (image Subagents also show clickable generated-image chips).
- **Waiting bar above the composer**: While Subagents run, a slim bar lists active helpers. Click **Details** to inspect them or **Stop** to halt them.
- **Session details drawer**: Click **Session details** in the top bar, or press `⇧⌘L` (`Ctrl + Shift + L` on Windows and Linux).

![Sticky Session details drawer showing environment and Subagent collaboration tree](../assets/user-guide/subagents/sticky-drawer-overview.png)

The **Session details** drawer floats cleanly on the top right without shifting your chat layout. It shows three sections:

1. **Environment**: Shows the active workspace, project, Agent profile, and working directory. Copy the path in one click, or click **Dock** to preview changed outputs and workspace files.
2. **Collaboration tree**: Displays live capacity and max depth, such as `Active 1 / 4 · Depth 2`. Active trees split into **Running** and **History**, with indentation for nested helpers. Running rows show the current tool (such as `bash`), **Cold resume** badges, and live elapsed time.
3. **Shared tasks**: Lists shared tasks and completion progress for the session.

!!! note "How to close Session details"
    Clicking blank space or pressing `Esc` does not close **Session details**. Click the top **Session details** button again, or press `⇧⌘L` (`Ctrl + Shift + L`) again, to close it.

## Inspect, Message, and Stop Subagents { #inspect-and-control }

You can open any Subagent to inspect its evidence, review tool steps, or message it directly.

### Inspect and Message in the Right Panel { #right-dock }

1. Click any Subagent row in **Session details** or the inline timeline list.
2. The Subagent opens in the right dock so you can compare it side by side with `lead`.
3. Switch between **Chat** and **Trajectory** at the top of the dock panel to inspect messages or tool events. Long transcripts scroll independently, and scrolling up reveals a floating **Back to latest message** button that glides smoothly back to the bottom.

![Right dock panel displaying a Subagent transcript and isolated human composer](../assets/user-guide/subagents/right-dock-panel.png)

You can type directly into the Subagent's composer at the bottom of the right panel:

- **Does not wake `lead`**: Direct human messages run inside that Subagent only. They never wake or interrupt the root session.
- **Wakes sleeping helpers automatically**: Sending a message to a finished or sleeping Subagent wakes it up. Archer shows a **Cold resume** badge when it reloads prior context.
- **Steer while running**: While a Subagent is active, the send button becomes **Steer** so you can guide its current turn.

### Focus in the Main View { #focus-main }

Open a Subagent in the main view when you want full screen width for long reports or nested branches.

1. Hover over a Subagent row in **Session details** and click the **Focus** (`↗`) icon. You can also click **Focus ↗** in the right dock header.
2. The main view header shows a breadcrumb path such as `lead / rca-reviewer / checker`.
3. Click any ancestor in the breadcrumb to jump back up. Click the current agent name to open the switcher menu and browse sibling or nested helpers.

![Breadcrumb header focusing a depth-2 nested Subagent in the main view](../assets/user-guide/subagents/breadcrumb-main-focus.png)

### Stop Subagents Safely { #stop-subagents }

Archer protects running work from accidental clicks with two-step confirmation and cascading stops:

- **Stop one Subagent from the drawer**: Hover over a running row in **Session details** and click its stop icon. Click **Confirm stop** within 3.5 seconds to stop it.
- **Stop from the dock or main view**: Open the Subagent and click the red **Stop** button next to its composer.
- **Stop all active Subagents**: Click **Stop** on the waiting bar above the main composer, then click **Confirm stop (N)**. Archer stops descendants from deepest to shallowest.
- **Stopping `lead` stops the whole tree**: When you stop the root session, Archer automatically cancels every running descendant Subagent.

## Permissions, Memory, Usage, and Lifecycle { #safety-and-lifecycle }

Archer enforces strict safety and lifecycle rules for every Subagent:

- **Frozen `never` approval mode**: Background Subagents cannot pause for interactive approval popups. Their permission mode stays locked to `never`, shown as a read-only `never` badge near the composer.
- **Non-widening sandbox**: A Subagent keeps the parent's sandbox level or narrows it (for example, from **Workspace Write** to **Read Only**). It can never gain wider access.
- **No Project memory pollution**: Subagents read existing [Project memory](project-memory.md) as reference context. Background memory learning skips Subagent transcripts so intermediate drafts never pollute shared memory.
- **Tree-wide token and cost roll-up**: The bottom usage bar adds up tokens, duration, and per-image costs across the whole Collaboration tree. Forked Subagents count only new tokens after the fork. Parent history never counts twice.
- **Root-controlled archive, restore, and delete**: You cannot archive, restore, or manually fork a Subagent on its own. When you archive, restore, or delete the root session, Archer applies that action to every Subagent.
- **Full tree included in session export**: Exporting the root session (`export.zip`) includes `subagents/tree.json` and every Subagent's event log without waking sleeping helpers.

## Next Steps { #next-steps }

- Set depth limits, parallelism, allowed models, and allowed profiles: [Settings → Subagent](settings/subagents.md)
- Create dedicated read-only or specialist profiles for Subagents: [Agent Profiles](settings/agent-profiles.md)
- Review root session permission presets and sandbox rules: [Session Permissions & Approvals](session-permissions.md)
- Learn how shared project knowledge works: [Project Memory](project-memory.md)
