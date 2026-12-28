# Roles & Permissions

To manage members of one team, an employee needs only **Workspace admin** for that workspace. Managing platform users, model settings or sign-in policies requires platform administration rights.

Open **Users & auth → Roles & permissions** to compare capabilities. To change a role, open **Users** or **Workspaces**.

![Capability matrix showing the permissions of Owners, Admins, Basic users and workspace admins](../../assets/en/user-guide/access/roles.png)

## Choose a platform role { #platform-roles }

| Platform role | Access |
| --- | --- |
| Owner (`owner`) | Platform administration plus access to the private System namespace. Keep at least one active Owner. |
| Admin (`admin`) | Manage users, sign-in methods, model settings and tenant workspaces, and read platform audit logs. |
| Basic (`basic`) | Use permitted features in assigned workspaces. Linking an external account does not grant additional workspace access. |

To change a platform role, open **Users** and select **Manage** on the user’s row. Choose the role under [Profile](users.md#profile) and select **Save changes**.

If a Basic user has no local password, [set an initial password](users.md#security) before promoting them. Owners and Admins can still sign in with passwords to repair external sign-in settings.

## Assign different roles by workspace { #workspace-roles }

- **Workspace admin** can manage members and use terminals in that workspace. This role does not grant platform user, model or sign-in administration.
- **Member** can use authorized features and view their own membership. Grant access to industry workbench modules separately.

For example, Xiao Lin manages Quality and needs to view projects in Assembly. Keep the Basic platform role. Assign **Workspace admin** in Quality and **Member** in Assembly. See [Manage members](workspaces.md#members).

Archer provides fixed roles. Roles determine what users can do. The [platform sign-in policy](sign-in-methods.md#policy) determines how regular members can enter a workspace.
