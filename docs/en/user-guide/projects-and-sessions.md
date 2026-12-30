# Projects & Sessions

A Project organizes a unit of work and its files. A Session is a conversation inside a Project. For example, inside a "Packaging Shop" project, you can create separate sessions for "Weekly report" and "Downtime analysis".

## Understand Projects and Workspaces

| Term | Meaning |
| --- | --- |
| Project (Workspace) | A folder and its sessions organized around a unit of work, such as "Packaging Shop". **Workspace files** refers to the files inside the project folder. |
| Session | One continuous conversation inside a Project. Different sessions handle different pieces of work. |
| Tenant (Namespace) | An isolation boundary for members and resources. The tenant selector in the UI also uses the label **Workspace**. |

Use the workspace selector in the top-right or bottom-left corner to switch tenants. **Workspace files** on the right side of a session shows the files in the current project.

## Switch Tenants

1. Click the workspace icon at the bottom of the left sidebar, or click the current workspace name in the top-right corner.
2. Select the tenant from the list. If the list is long, search by name or ID.
3. After switching, review the projects and resources in that tenant, then open the project or session you need.

![Switch tenants](../assets/user-guide/basics/workspace-switch.jpg)

If the tenant you need is missing from the list, contact your administrator to confirm your membership.

![Home interface](../assets/user-guide/sessions/home-interface.png)

## Start Working

1. Select a project in the left **Projects** list. To add one, click **Add project** and choose a folder. On the desktop app, choose a local folder. On the team web app, choose a folder listed on the page.
2. Click **New chat** at the top of the sidebar (shortcut `⌘ + K`), or hover over a project name and click `+` to create a session under that project.
3. In your message, state your goal, the source materials to use, and the output you expect. To attach files, see [Upload attachments](attachments-and-results.md#upload).

!!! note
    Parts of the interface refer to a **Project** as a **Workspace** (for example, the **Workspaces & tasks** tab in search results). Both labels refer to the same concept.

## Manage Projects

Hover over a project name, click `...`, and select an action:

![Project menu](../assets/user-guide/projects/project-menu.png){ width="236" }

| Action | Description |
| --- | --- |
| Project Wiki | View linked Wiki knowledge bases and control automatic retrieval. See [Projects & Chat](wiki/use-in-projects.md). |
| Project memory | View or edit facts accumulated in the project. See [Project Memory](project-memory.md). |
| Pin Project, Rename | Pin frequently used projects to the top, or change the project display name. |
| Default agent profile | Choose a default [Agent profile](settings/agent-profiles.md) for new sessions in this project, or follow the global default. |
| Folder color | Choose the color of the project folder in the sidebar. |
| Archive project | Remove the project from the active sidebar list while keeping its files and session history. Restore it later from [Recovery](archive-and-recovery.md). |

Next to the **Projects** heading, use the search button to filter projects and sessions by name. Click **View options** to change sorting and grouping. Even when projects are sorted by name, sessions inside each project remain ordered by most recent activity, and up to `5` pinned projects stay visible before collapsing. On the home screen, the project and Agent profile pickers also support keyword search.

!!! note "Messaging channel failure alerts"
    If a messaging channel bot in the current workspace fails to connect, a red alert icon appears at the bottom of the left sidebar. Click it to jump straight to that channel's settings.

## Manage Sessions

Hover over a session and click `...`:

![Session menu](../assets/user-guide/sessions/session-menu.png)

| Action | Description |
| --- | --- |
| **Rename** | Edit the session title. New sessions are named automatically after the first message. |
| **Copy Session ID** | Copy the session identifier for troubleshooting or issue reports. |
| **Fork session** | Copy the full history of the current session into a separate new session. |
| **Pin Session** | Pin the session to the top of the list. Click again to unpin. |
| **Archive session** | Hide the session from the sidebar list while keeping its history for later recovery. |

## Find or Restore Sessions { #find-and-restore }

- To resume prior work, expand the project and open the original session. You can also press `⌘ + I` to open search. Results are grouped into **Workspaces & tasks** (name matches) and **Content matches** (full-text conversation search, including compacted history).

    ![Search sessions](../assets/user-guide/sessions/search-dialog.png)

- Archive finished sessions by selecting **Archive session** from the session menu. To reopen an archived session, click `...` (**More**) in the left icon bar, select **Recovery**, choose the record under **Archived Sessions**, and restore it. You can also inspect archived session history in read-only mode before restoring.
- If the parent project was also archived, restore the project under **Archived projects** first, then restore the session.

    For full steps, see [Archive & Recovery](archive-and-recovery.md).

    ![Recovery center](../assets/user-guide/sessions/recovery-center.png)

!!! note
    If a project's local folder is moved or deleted, Archer keeps the session history and flags the folder as unavailable in the sidebar. Restore the folder to continue working.
