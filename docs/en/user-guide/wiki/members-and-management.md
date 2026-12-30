# Members & Permissions { #_1 }

Inside a knowledge base, open **… → Knowledge base settings → Members and permissions** in the upper-right corner to see your access. Platform and workspace administrators can also review member permissions, manage the knowledge base and link projects.

![Member permissions and the Manage permissions button for administrators](../../assets/wiki/members.png)

## Choose a role

After you [link a project](use-in-projects.md), project members still need individual access to the knowledge base. Each role includes the permissions of the roles above it in the table.

| Wiki role | What members can do |
| --- | --- |
| Reader | Read and search sources and knowledge pages, view version history and track task progress. |
| Contributor | Also import sources and save answers to Wiki. They can retry or cancel their own tasks for both actions. |
| Editor | Also organize sources and knowledge categories, edit entity and concept pages, restore previous versions, resolve conflicts and rebuild the index. |

Administrator access comes from the platform or workspace role. Only administrators can delete sources, folders and knowledge pages, archive a knowledge base or permanently delete it.

## Add members or change permissions

1. In **Wiki**, open **… → Members and permissions** on the knowledge base card. If you already have **Members and permissions** open inside the knowledge base, click **Manage permissions**.

    ![Members and permissions on a knowledge base card](../../assets/wiki/library-permissions-entry.png){ width="420" }

2. Search by name or username and select the member from the **Workspace username** list.
3. Choose a **Wiki role** and click **Add member**.

    ![Select a workspace member and assign a Wiki role](../../assets/wiki/authorize-member.png){ width="680" }

4. Review **Authorized members**. To change an existing member's access, select a different role or click **Revoke**.
5. Click **Save changes** to apply the permissions. Reopen **Members and permissions** to confirm the result.

If another administrator changed permissions while you were editing, click **Refresh and review permissions**. Check the members and roles again before saving.

## Edit the name and description

On the knowledge base card, select **… → Edit information**. Update **Knowledge library name** or **Description** and click **Save changes**. Existing project links stay in place.

## Archive or restore a knowledge base

1. On the knowledge base card, select **… → Archive**.
2. Review the affected projects and click **Archive library**.

Members can still read content they have access to. Archiving stops imports, saving answers, project retrieval and active processing.

To use the knowledge base again, find it under **Wiki → Archived**, click **Restore** and confirm. Archer retains the project links and retrieval settings. [Retry interrupted tasks](tasks-and-troubleshooting.md) manually.

## Permanently delete a knowledge base

Permanent deletion cannot be undone. Back up the content you need and notify the affected project members first.

1. Archive the knowledge base, then open **Wiki → Archived**.
2. On the knowledge base card, select **… → Delete permanently**.
3. Review the affected projects and click **Delete permanently** again.

Archer deletes the knowledge base, project links, sources, knowledge pages, parsing results, images and task records. Historical citations will no longer open. Original project files remain available.
