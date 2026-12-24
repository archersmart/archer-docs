# Roles & Permissions

Roles define which actions a user can perform. Open **Access & permissions → Roles & permissions** to review the platform role capability table and workspace role descriptions.

![Roles and permissions](../../assets/user-guide/access/roles.png)

## Platform roles

| Role | Purpose |
| --- | --- |
| `owner` (**Owner**) | Platform administrator role that manages platform users, model settings, and workspaces. Archer keeps at least one active Owner. |
| `admin` (**Admin**) | Manages platform users, model settings, and workspaces, and views platform audit logs. |
| `basic` (**Basic**) | Uses business features in assigned workspaces. When assigned **Workspace admin**, manages members and uses terminals in that workspace. |

Set platform roles in [Users](users.md). Platform Owners and Admins can manage all workspaces. Basic users must join a workspace to access its business data.

## Workspace roles

| Role | Purpose |
| --- | --- |
| **Workspace admin** | Manages members, uses terminals, and uses business features inside the assigned workspace. |
| **Member** | Uses business features in authorized workspaces. Administrators assign industry workbench access per module. |

Set workspace roles in [Manage members](workspaces.md#members). Archer uses fixed roles and does not support custom permission policies in the UI. Holding **Workspace admin** does not grant permission to manage platform users or model settings.
