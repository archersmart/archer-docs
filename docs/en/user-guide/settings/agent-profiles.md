# Agent Profiles { #agent-profiles }

Open **Settings → Profiles** to define and manage custom Agent profiles (**AgentProfile**). Each profile packages a **system prompt, default chat model, tool allowlist, Skill mounts, and guardrail rules** into a reusable template. Teams can apply consistent behavior across manufacturing roles (such as scheduling analysis, equipment troubleshooting, and shift handovers) while letting users adjust settings per session.

![Agent profiles settings page](../../assets/user-guide/settings/agent-profiles.png)

## Built-in, Public, and Custom Profiles { #types }

The **Settings → Profiles** list groups profiles by source:

- **Built-in**: Standard platform profiles marked with the `Built-in` badge. You cannot delete them, but you can click **Duplicate** to copy and customize one.
- **Public profiles**: Shared profiles available across workspaces. Administrators can click **Set as public default**.
- **Custom**: Profiles scoped to the current workspace. Administrators can click **Set as workspace default**.

!!! note
    If you create a custom profile with the **same name** as a built-in profile in the current workspace, both versions stay visible in the list. At runtime, Archer **prefers the workspace version**.

## Create or Edit a Profile { #create }

1. Open **Settings → Profiles** and click **New profile**. To update or copy an existing profile, click **Edit** or **Duplicate** on its row.
2. Fill in the four sections in the dialog:

### General

- **Name** (required) and **Description**: Help members identify the profile in sessions and project settings.
- **System prompt**: Defines the agent's identity and rules. Archer writes this text into the system prompt of every conversation.
- **Default model (optional)**:
    - Select a verified **Chat models (LLM)** entry in the current workspace by choosing **Model provider** and **Model name**.
    - To avoid binding a specific model, select **Follow your active configuration** to use the workspace's [default chat model](../models.md#default-model).
    - This field is only a default suggestion. A model picked manually in the session composer **always wins** (see [Using Models with Agent Profiles](../models.md#agent-profile-binding)).

### Tools

- **Tool allowlist**: Choose **All (follow new tools)** or **Custom list**. With a custom list, only checked tools are visible to the agent and unlisted tools stay hidden.
- **Denied tools**: Click **Add exclusion** to exclude specific tools. Excluded tools are never exposed to the agent.

### Skills

- **Skill mounts (optional)**: Choose **All (follow new skills)** or **Custom mounts**. Checked [Skills](../skills.md) mount for this agent only. You can also specify **Denied skill** entries.
- **Workbench skill scopes (optional)**: Select Industry Workbenches whose specialized skills should also load. Data and feature access for each workbench remains governed by workbench permissions.

### Guardrails

- **Guardrail rules (optional)**: Enter always-on prose rules written into the system prompt. Keep them within **2000 characters**, or Archer flags them as too long.
- **Executable policy (optional)**: Choose `None`, `Standard`, `Cautious`, or `Unattended` to control execution style and approval strictness.
- **Denied tools (optional)**: Enter one tool name per line. Archer hard-denies these tools regardless of static session permissions.
- **Max risk level (optional)**: Set the highest action risk level this agent can trigger.

3. Click **Save**. If a profile references a missing tool, skill, or policy, the list marks it `Not bindable` and shows the unknown names. Click **Edit** to fix the references and restore the profile.

## Set Defaults and Use in Projects or Sessions { #use }

- **Set a default**: Click **Set as workspace default** or **Set as public default** on a profile row. Use **Clear workspace default** or **Clear public default** to unset it. New sessions use the default profile unless another profile is chosen.
- **Bind to a project**: Set **Default agent profile** in project settings so every new session in that project uses the same profile (see [Projects & Sessions](../projects-and-sessions.md)).
- **Pick per session**: When starting a new session draft, select a profile from the profile dropdown above the message composer.

## Delete a Profile and Check Impact { #delete }

Before deleting a custom profile, Archer loads delete impact details and lists every affected resource:

- **Smooth switch on delete**: If sessions use the profile, click **Delete and switch** to confirm. Any active turn finishes normally, and the session switches to the replacement profile on the next turn. Project default bindings are also cleared.
- **Conditions that block deletion**:
    - You cannot delete profiles with the `Built-in` badge.
    - Clear or replace any profile set as the public default or workspace default before deleting it.
    - If a [Messaging channels](../channels/index.md) bot connection still uses the profile, click **Open channel settings** and update that connection before deleting.
