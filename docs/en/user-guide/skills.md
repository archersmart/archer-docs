# Skills { #skills }

A **Skill** is a reusable instruction package for a specific task that guides Archer to follow a standard workflow. For example, a charting skill can instruct Archer on how to build charts from business metrics. Within Archer's [RSI Self-Improvement](rsi-self-improvement.md) system, Skills turn verified recurring procedures into shared team capabilities.

On this page, **workspace** follows the label used in the Skills UI and refers to the current tenant (namespace).

## Browse and Filter Skills { #browse }

1. Open **Plugins** in the left navigation bar and switch to the **Skills** tab. If **Plugins** is not pinned to the sidebar, open it from **More**.
2. Enter a skill name in the top search box, or narrow the list with the filter bar:
    - **Workbench**: Switch between **General Skills** and skills specific to each industry workbench.
    - **Scope**: Filter by **Current workspace** or **Global**.
    - **Source**: Filter by **Official**, **Custom**, or **Shared**.
    - **Status & Category**: Filter by **Enabled** / **Disabled** and skill category. Click **Clear filters** to show the full list.
3. Check the card for each skill's name, description, source, and enabled status. Click a skill name to view its details and bundled files.

![Skills catalog and multi-facet filters](../assets/user-guide/basics/skills-catalog.png)

A **Global** badge on a card marks a shared skill. The **Workspace usage** switch in the top-right corner of a card controls whether the current workspace uses that skill. It does not change other workspaces or global defaults.

## Skill Sources, Cross-Tool Sharing, and Precedence { #sources }

Archer discovers skills from multiple sources and watches files for automatic hot-reload without restarting the app:

| Source | Description | Name Precedence |
| --- | --- | --- |
| **Custom** | Skills uploaded through the UI, created with **Build with Archer**, or placed in the user skills directory (`~/.archersmart/skills`). | Highest |
| **Shared** | Cross-tool shared skills discovered automatically from `~/.agents/skills`, compatible with tools such as Claude Code and Codex. | Second |
| **Official** | Pre-built skills bundled with Archer or added from the official library. | Default fallback |

When multiple sources define the same skill name, the higher-precedence source wins automatically. If two sources conflict at the same level or a `SKILL.md` file is invalid, check the **Needs attention** banner at the top. It displays the exact reason and file path for troubleshooting.

## Add or Create a Skill { #add }

On the Skills page, click **+ Add** and choose an option:

![Entry points for adding a Skill](../assets/user-guide/basics/skills-add.jpg)

- **Build with Archer**: Turn verified steps, metric definitions, or output templates into a new Skill through conversation.
- **Upload a skill**: Upload a `.zip` or `.skill` package that contains a root-level `SKILL.md` file with a YAML frontmatter `name` and `description`.
- **Global library / Add from official**: Browse the global shared library or pre-built skills maintained by Archer.

Available options and actions depend on your account and workspace permissions. Before uploading a package, verify that its source is trustworthy and review its required tools.

## Enable, Disable, and Mount in Agent Profiles { #manage }

1. Find the skill in the Skills list and toggle **Workspace usage** on its card to enable or disable it.
2. Changing workspace usage requires workspace administrator permission. Changing global defaults for shared skills requires platform administrator permission.
3. To bind a fixed set of skills to a specific role, open **Settings → Profiles** and mount specific skills or workbench skill scopes under the **Skills** section. See [Agent Profiles](settings/agent-profiles.md#create).

## Use a Skill in a Session { #use }

1. Open a session and type `$` (or `¥` / `￥` with a Chinese IME; currency values such as `¥100` are ignored) to open the Skills-only list, or type `/` and choose from the **Skills** section.
2. Pick the Skill you need to bind it to your message.
3. Add your task goal and source details (for example, which chart type to generate), then send the message.

![Skills list displayed after typing the $ skill trigger](../assets/user-guide/chat/slash-command-menu.png)

If a skill does not appear, check your current workspace, skill enabled status, source diagnostic banners, and account permissions. Then click **Refresh Skills** on the **Plugins → Skills** page and try again.

## Next Steps { #next-steps }

- See how Skills evolve alongside long-term memory and Wiki: [RSI Self-Improvement](rsi-self-improvement.md)
- Combine Skills with prompts, models, and guardrails into role templates: [Agent Profiles](settings/agent-profiles.md)
