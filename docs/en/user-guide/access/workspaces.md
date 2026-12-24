# Workspaces & Members

On this page, **Workspace** means a tenant workspace that isolates members and data access. Users gain access to a workspace through membership. For projects and project folders, see [Projects & Sessions](../projects-and-sessions.md).

## View and create workspaces

![Workspace list](../../assets/user-guide/access/workspaces.png)

1. Open **Access & permissions → Workspaces** to view tenant workspaces and platform namespaces.
2. Click **Create workspace**, then enter **Name**, **Display name**, and **Description**.
3. Click **Create**. You cannot change **Name** after creation. Click **Edit** to update **Display name** and **Description**.

![Create workspace dialog](../../assets/user-guide/access/create-workspace.png)

Each workspace card shows its name, status, and available actions. With the required permissions, you can edit, disable, enable, or delete regular workspaces. The default workspace and platform namespaces have built-in action restrictions. Disabling a workspace pauses access until you enable it again. You cannot delete a workspace that still has members. You cannot undo deletion.

`System` is the private platform namespace. `Shared` is the shared platform namespace. Check each card's description for its purpose and allowed actions.

## Manage members { #members }

1. Click **Manage members** on the target workspace card.
2. Click **Add member**, then search for and select an existing user.
3. Choose **Member** or **Workspace admin**. If a regular member needs industry workbenches, turn on the needed modules in the dialog.
4. Click **Add**.

![Add member dialog](../../assets/user-guide/access/add-member.png)

In the member list, you can change a member's role, edit industry workbench access for regular members, or click **Remove** to revoke membership. Removing a member keeps their user account. Platform **Owner** and **Admin** accounts keep platform administration permissions without workspace member records.

![Workspace member list](../../assets/user-guide/access/members-list.png)

A **Workspace admin** can manage members and use terminals inside that workspace. Platform administrators still manage platform users and model settings. See [Roles & Permissions](roles.md) for role differences.
