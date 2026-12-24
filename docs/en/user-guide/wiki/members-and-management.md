# Members & Permissions { #_1 }

## 1. View members and permissions

Open a knowledge base and select **Members and permissions** in the left sidebar. The page shows current grants for that knowledge base. Available controls depend on your account permissions.

![Members and permissions](../../assets/wiki/members.png)

You can also click **More actions → Members and permissions** in the top-right corner of a knowledge base card in the Wiki list.

![Open members and permissions from the knowledge base list](../../assets/wiki/library-permissions-entry.png)

| Role | Capabilities |
| --- | --- |
| Reader | Read sources and knowledge pages, search knowledge, and view task details. |
| Contributor | Includes Reader access. Can also upload new sources, save chat answers to Wiki, and retry or cancel own tasks. |
| Editor | Includes Contributor access. Can also maintain existing sources, folders, and knowledge pages, rebuild indexes, and handle maintenance tasks from other members. |
| Administrator | Manages knowledge base details, member grants, project associations, and archiving. Can also delete sources, folders, and task records, and permanently delete archived knowledge bases. |

Platform administrators and workspace administrators have matching management access. Workspace members still need explicit permission grants to access a specific knowledge base.

## 2. Add members or change roles

As an administrator:

1. Open **Members and permissions → Manage permissions**.
2. Search for and select a workspace member.
3. Choose a **Wiki role** and click **Add member**.
4. Review the member list. After you adjust roles or remove members, click **Save changes**.
5. Ask the member to refresh the page and confirm that the content is visible.

![Authorize a member](../../assets/wiki/authorize-member.png)

If someone else updates permissions at the same time, follow the prompt to refresh and review the list before saving. Linking a project does not automatically grant access to project members.

## 3. Edit knowledge base information

Open **More actions** on a knowledge base in the Wiki list and select **Edit information**. Update the name and description and save so members can identify it easily. Renaming keeps all existing project associations intact.

## 4. Archive, restore, and delete permanently

- **Archive**: As an administrator, open **More actions** on a knowledge base in the list, select **Archive**, and review affected projects. Archiving stops new imports, answer capture, retrieval, and active jobs while keeping all content and project associations.
- **Restore**: Open the **Archived** list, choose the target knowledge base, and click **Restore**. Original project associations and retrieval switches are restored. Interrupted tasks require manual retry.
- **Delete permanently**: Archive the knowledge base first. Then open the **Archived** list, select **Delete permanently**, and confirm. This deletes the knowledge base, project associations, sources, knowledge pages, parsed results, images, and task records. The action cannot be undone. Original project files remain untouched.

Before permanent deletion, confirm that all needed sources are backed up and notify affected users.
