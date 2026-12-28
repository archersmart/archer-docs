# Workspaces & Members

Workspaces separate team data. Platform Owners and Admins can open **Users & auth → Workspaces**. Search by name, ID or description. You can also filter by status.

The member count includes only members and workspace admins explicitly assigned to that workspace.

![Tenant workspaces and platform namespaces with member counts, status and available actions](../../assets/en/user-guide/access/workspaces.png)

If you are a workspace admin, switch to the workspace you manage. Then open member management from **Users & auth**.

## Create a workspace { #create-workspace }

1. Select **Create workspace**. Enter a unique **Workspace ID**, such as `assembly-b`. Use 1–63 lowercase letters, digits, hyphens or underscores. Start and end with a letter or digit. You cannot change the ID later.
2. Enter a recognizable display name and description. If you leave the display name blank, Archer uses the ID.

    ![Creating Assembly B with the workspace ID assembly-b and a description of the production line](../../assets/en/user-guide/access/create-workspace.png)

3. Select **Create**. Search for `assembly-b` and verify that the workspace is active.

To change the display name or description, select **Edit** on the workspace row.

## Manage members { #members }

Select **Manage members** on the target workspace row. Check the workspace ID at the top of the page. Search by name or username. Use the username to distinguish members with the same name.

![Default workspace members with Yue Wang's name, generated Feishu username and workspace role](../../assets/en/user-guide/access/members-list.png)

1. Select **Add member**.

    - Platform admins can search for a user. The list includes only active users who have not joined this workspace.
    - Workspace admins enter the exact Archer username, such as `jo`.

2. Select **Member** or **Workspace admin**. Members initially have no industry workbench access. Enable only the modules they need. For example, Jo Park needs only **Smart R&D**.

    ![Adding Jo Park as a member with only Smart R&D enabled](../../assets/en/user-guide/access/add-member.png)

3. Select **Add**. Search for the member and verify their role. Ask them to switch to this workspace and check their projects and workbenches.

### Change an existing membership { #change-membership }

- **Change a role.** Select the new workspace role on the member’s row.
- **Change workbench access.** Select **Edit workbench access** on a regular member’s row. Adjust the switches and select **Save access**.
- **Remove a member.** Select **Remove** and confirm. Archer removes only this membership and keeps the account. [Platform administrators](roles.md) retain access through their platform roles.

## Disable, restore or delete a workspace { #lifecycle }

- To pause access, open **…** on the workspace row. Select **Disable** and confirm.
- To restore access, select **Enable** in the same menu.

**You cannot undo workspace deletion.** Deletion does not automatically erase all underlying data. Back up or move the data you need. Remove all members. Finally, open **…**, select **Delete** and confirm.

You cannot disable or delete the default workspace, Shared or System.

- **Shared** is a shared namespace for platform admins and assigned members. Admins can manage its members.
- **System** is a private namespace. Only platform Owners can access it. You cannot add members here.
