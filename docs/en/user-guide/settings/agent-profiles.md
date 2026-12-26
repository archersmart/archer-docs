# Agent Profiles { #agent-profiles }

Open **Settings → Profiles** to define and manage custom Agent profiles (**AgentProfile**). Each profile packages a **system prompt, default chat model, tool allowlist, Skill mounts, and guardrail rules** into a reusable template. Teams can apply consistent behavior across manufacturing roles (such as scheduling analysis, equipment troubleshooting, and shift handovers) while letting users adjust settings per session.

![Agent profiles settings page](../../assets/user-guide/settings/agent-profiles.png)

## Built-in, Public, and Custom Profiles { #types }

The **Settings → Profiles** list groups profiles by source:

- **Built-in**: Standard platform profiles marked with the `Built-in` badge. You cannot delete them; any user can open the `...` overflow menu on a card and click **Duplicate** to create a customizable copy, and platform administrators can edit them directly.
- **Public profiles**: Shared profiles available across workspaces (shown as a separate group for platform administrators; standard members see available non-built-in public profiles under **Custom**). Platform administrators can set one as the public default.
- **Custom**: Profiles scoped to the current workspace. All signed-in users can create or duplicate custom profiles and edit or delete custom profiles they created. Platform administrators can edit all profiles and set the workspace default.

!!! note
    If you create a custom profile with the **same name** as a built-in profile in the current workspace, both versions stay visible in the list and the header notes "(Workspace versions take precedence for matching names)". At runtime, Archer **prefers the workspace version**.

## Create or Edit a Profile { #create }

1. Open **Settings → Profiles** and click **+ New profile** (or click **Edit** on an existing profile card, or open its `...` menu and click **Duplicate**).
2. Complete the four sections in the inline editor inside the Settings pane (press `Esc` to return to the list):

### General

- **Name** (required) and **Description**: Help members identify the profile in sessions and project settings.
- **System prompt**: Defines the agent's identity and rules. Archer writes this text into the system prompt of every conversation.
- **Default model (optional)**:
    - Select an enabled **Chat models (LLM)** entry in the current workspace by choosing **Model provider** and **Model name**.
    - To avoid binding a specific model, select **Follow your active configuration** to use the workspace's [default chat model](../models.md#default-model).
    - This field is only a default suggestion. A model picked manually in the session composer **always wins** (see [Using Models with Agent Profiles](../models.md#agent-profile-binding)).

### Tools

- **Tool scope**: Switch between **Custom list** and **All (follow new tools)**:
    - In **Custom list** mode, check the categorized tools that should be visible to this agent; unchecked tools stay hidden.
    - In **All (follow new tools)** mode, click **+ Add exclusion** to select **Denied tool** entries that are never exposed to the agent.

### Skills

- **Skill scope**: Switch between **Custom mounts** and **All (follow new skills)**:
    - In **Custom mounts** mode, check the installed [Skills](../skills.md) to mount for this agent only.
    - In **All (follow new skills)** mode, you can also check **Workbench skill scopes (optional)** to load specialized skills from selected Industry Workbenches (workbench data and feature access remain governed by workbench permissions), and click **+ Add exclusion** to pick **Denied skill** entries.

### Guardrails

- **Guardrail rules (optional)**: Enter always-on prose rules written into the system prompt. Keep them within **2000 characters**, or Archer flags them as too long.
- **Executable policy (optional)**: Choose `None`, `Standard`, `Cautious`, or `Unattended` to control execution style and approval strictness.
- When an executable policy other than `None` is selected, two additional fields appear:
    - **+ Denied tools (optional)**: Add individual tool names (such as `file_read`) that Archer hard-denies regardless of static session permissions.
    - **Max risk level (optional)**: Set the highest action risk level this agent can trigger.

3. Click **Save** in the sticky footer. If a profile references a missing tool, skill, or policy, the list marks it `Not bindable` and shows the unknown names. Click **Edit** to fix the references and restore the profile.

## Set Defaults and Use in Projects or Sessions { #use }

- **Set a default** (platform administrators only): Toggle the **Set as workspace default** or **Set as public default** switch on a profile card and confirm in the dialog. New sessions use the default profile unless another profile is chosen.
- **Bind to a project**: Set **Default agent profile** in project settings so every new session in that project uses the same profile (see [Projects & Sessions](../projects-and-sessions.md)).
- **Pick per session**: When starting a new session draft, select a profile from the profile dropdown above the message composer.

## Delete a Profile and Check Impact { #delete }

Open the `...` overflow menu on a custom profile card and click **Delete**. Archer loads paginated delete impact details listing affected projects, sessions, and messaging channels:

- **Smooth switch on delete**: If sessions use the profile, click **Delete and switch** to confirm. The profile enters a background `Deleting` state, active turns finish normally, sessions switch to the replacement profile on the next turn, and project default bindings are cleared. If replacement is blocked later, click **Review replacement** on the card to resolve it.
- **Conditions that block deletion**:
    - You cannot delete profiles with the `Built-in` badge.
    - You cannot delete a profile currently set as the public or workspace default (the menu item is disabled as **Clear default to delete**); turn off the default toggle or select another default first.
    - If a [Messaging channels](../channels/index.md) bot connection still uses the profile, click **Open channel settings** and update that connection before deleting.
    - Deletion is also blocked if no other bindable replacement profile exists in the workspace.
