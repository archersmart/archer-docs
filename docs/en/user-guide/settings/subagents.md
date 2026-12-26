# Subagent { #subagent-settings }

Open **Settings → Subagent** to set recursion depth, parallelism, models, and Agent profiles for this workspace. Platform administrators can also set cluster-wide hard ceilings at the bottom of this page.

![Subagent settings page showing workspace limits and model selection](../../assets/user-guide/settings/subagents.png)

## Permissions and When Changes Apply { #scope }

- **Workspace settings permission**: **Workspace administrators** and **platform administrators** can edit workspace settings. Standard members have read-only access.
- **Platform hard ceilings permission**: Only **platform administrators** can edit the **Platform hard ceilings** section.
- **When changes apply**: Every change applies to **new Subagent starts and wakes** only. Running Subagents continue their current turn without interruption.

## Limits { #workspace-limits }

These two numbers control how deep a Collaboration tree can grow and how many helpers can work at once. Think of depth as management layers and parallelism as active team size.

| Setting | Range and default | Description |
| --- | --- | --- |
| Maximum recursion depth | `1`–platform ceiling, default `1` | Maximum delegation layers allowed. At `1`, only `lead` can create Subagents. At `2`, Subagents can delegate one more level down. |
| Subagent parallelism limit | `1`–platform ceiling, default `8` | Maximum running Subagents at one time inside a single Collaboration tree. Extra requests wait until an active helper finishes. |

Each row shows a **Default** or **Overridden** badge plus the current effective value:

- After you edit a number, a **Reset to default** button appears next to it. Click it to clear the workspace override.
- If a platform ceiling drops below your workspace value, Archer caps the effective limit at the platform ceiling. A warning callout highlights both values.

### Additional Limits (Collapsed by Default) { #additional-limits }

To keep common settings focused, granular budget caps are folded under **Additional limits** (click the heading to expand; when any field is set, an `N configured` badge appears beside the heading):

- Configure optional limits for **Total children per tree**, **Active children per level** (`1`–`32`), **Run time per child (seconds)**, **Tokens per child**, **Tool calls per child**, and **Estimated cost per child (US cents)**.
- Leave blank for no extra limit. Usage accumulates across turns, and cost limits require model pricing data.

## Model Selection { #model-selection }

Pick one default model for Subagents, or let agents choose per task. For example, use a fast model for checks and a reasoning model for deep analysis.

| Setting | Default | Description |
| --- | --- | --- |
| Default Subagent model | **Inherit parent session model** | Used when `spawn` does not pick a specific model. `fork` keeps the parent model by default to preserve KV cache hits. |
| Allow agents to choose models for Subagents | Off | When enabled, agents can list and pick models from the checkboxes below and set per-call reasoning effort. |
| Models agents may choose | None selected | Lists **enabled and verified** workspace models grouped by provider. This box dims when the toggle above is off. |

!!! tip "Multi-model routing and image model isolation"
    - Turn on **Allow agents to choose models for Subagents** and check at least `2` verified models so Archer can route easy and hard tasks to different models. Add or verify models in [Model Configuration](../models.md).
    - Models with purpose **Image** never appear in **Default Subagent model**; image Subagents use the workspace [Default image model](../models.md#default-model) configured in **Settings → Models**. When **Allow agents to choose models for Subagents** is enabled, you may optionally check image models (marked with an **Image** badge) under **Models agents may choose**.

## Profile Delegation (`spawn`) { #profile-delegation }

![Subagent settings page showing profile delegation, auto-save bar, and platform ceilings](../../assets/user-guide/settings/subagents-platform-limits.png)

Control which [Agent Profiles](agent-profiles.md) an agent may assign when starting a fresh Subagent with `spawn`:

- **Leave all unselected (default)**: Permits every valid workspace and public Agent profile. The header shows **All valid profiles**.
- **Select specific profiles**: Click profile pills to build an allowlist. For example, restrict delegation to a standard profile and a read-only audit profile.
- **`fork` always inherits the parent**: Forked Subagents keep the parent's Agent profile automatically so context and guardrails stay consistent.

## Platform Hard Ceilings { #platform-ceilings }

The **Platform hard ceilings** card carries a **Cluster-wide** badge. These ceilings act as deployment-wide guardrails that no workspace can exceed.

| Setting | Range and default | Description |
| --- | --- | --- |
| Max depth cap | `1`–`5`, default `5` | Upper bound for recursion depth across all workspaces. |
| Max parallelism cap | `0`–`32`, default `16` | Upper bound for active Subagents per Collaboration tree across all workspaces. |

!!! warning "Setting Max parallelism cap to `0` disables Subagents deployment-wide"
    Saving `0` as **Max parallelism cap** blocks all new Subagent starts and wakes across every workspace. A warning banner also appears at the top of this page. Saved workspace overrides stay intact and resume once the ceiling rises above `0`.

## Edit and Reset Settings { #edit }

### Edit Workspace Settings (Auto-Save)

1. Open **Settings → Subagent**.
2. Adjust **Limits**, **Model selection**, or **Profile delegation (spawn)**.
3. Your changes save automatically. Look for **Saved. Applies to new Subagent activations.** in the status bar below.
4. Click **Reset all to defaults** on the right side of the status bar to restore every workspace field at once.

### Edit Platform Hard Ceilings (Platform Administrators Only)

1. Scroll to the **Platform hard ceilings** card at the bottom of **Settings → Subagent**.
2. Enter values for **Max depth cap** or **Max parallelism cap**, or click **Reset to default** on a row.
3. Click **Save platform ceilings**. Configuration is complete when **Platform ceilings saved and applied.** appears.

## Next Steps { #next-steps }

- Learn how to delegate, monitor, and control Subagents in daily sessions: [Subagents User Guide](../subagents.md)
- Connect and verify workspace models for Subagent routing: [Model Configuration](../models.md)
- Create dedicated read-only or domain-specific profiles: [Agent Profiles](agent-profiles.md)
