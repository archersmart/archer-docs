# Users

As a platform Owner or Admin, open **Users & auth → Users**. Search by name or username. You can also filter by sign-in platform and platform role.

Check **Sign-in platforms** for a local password or linked external accounts. Check **Workspaces** to see which workspaces the user can access.

![Xiao Lin has linked Feishu, Yue Wang uses Feishu only, and Jo Park has no assigned workspace](../../assets/en/user-guide/access/users-list.png)

For example, search for Yue Wang to find `feishu-k8p2m`. If users share a name, check the username and workspaces before selecting **Manage**.

## Create a local user { #create-user }

Check the [first sign-in rules](sign-in-methods.md#choose) before you create an account. Ask existing users to [link their external accounts](../settings/account.md#link-account). If Archer supports automatic account creation for this method, ask new employees to sign in directly.

1. Select **Create user**. Enter a **Username** and a **Display name**. Colleagues see the display name. You cannot change the username later. Use 1–63 lowercase letters, digits, hyphens or underscores for the username. Start and end with a letter or digit.
2. Enter an initial password of at least 8 characters or select **Generate password**. Select **Copy** and store the password securely before you create the account. You cannot retrieve the initial password later.
3. Select **Basic** for regular employees. Archer selects the default workspace under **Initial workspace** when available. You can choose another workspace. To assign access later, select **Not assigned**.

    ![Create user form with a username, display name, masked initial password and the default workspace selected](../../assets/en/user-guide/access/create-user.png)

4. Select **Create**. Search for the new username and check the platform role and workspace assignment.
5. Send the initial password to the employee through a secure channel. Ask the employee to change it at first sign-in.

If account creation succeeds but workspace assignment fails, [add the user to the workspace](workspaces.md#members). Keep the existing account. If the platform requires external sign-in, the employee must link an allowed account and sign in again.

## Verify identity and sign-in platforms { #profile }

Select **Manage** on the user's row. Under **Profile**, check the account source, sign-in platforms and last successful sign-in. After editing the display name or platform role, select **Save changes**. The username stays fixed.

![Xiao Lin's local account, linked Feishu identity and recent account activity](../../assets/en/user-guide/access/user-details.png)

**Account source** shows how the user first joined Archer. For example, Xiao Lin started with a local account and later linked Feishu.

!!! warning "Before you unlink an account"
    Unlinking invalidates login sessions and program credentials issued through that identity. Check that the user can sign in with another allowed method. Verify the identity before you select **Unlink**.

## Assign workspaces from the user profile { #workspaces }

**Workspace changes take effect immediately.** Open **Workspaces** in the user’s details.

- To add a membership, select a workspace and role. Then select **Add**.
- To change an existing membership, choose a new role in its row or select **Remove**.

Reopen **Workspaces** to verify the list and roles.

![Workspaces tab with existing memberships, role selectors and an option to add another workspace](../../assets/en/user-guide/access/user-workspaces.png)

If the user manages one team, grant the workspace admin role for that workspace. To add several members or change workbench access, open [Member management](workspaces.md#members).

## Manage passwords and account access { #security }

Open **Security** and check the username before you act.

![Security tab with separate controls for passwords, account access and account deletion](../../assets/en/user-guide/access/user-security.png)

| Situation | Action |
| --- | --- |
| The user knows the password but needs to change it | Select **Force password change**. Archer ends the user’s login sessions. The user must change the password at the next sign-in. |
| The user forgot the local password | Select **Reset password**. Send the temporary password through a secure channel. |
| The user has no local password | To enable a local password, select **Set initial password**. |
| The user leaves one team | Remove that membership under **Workspaces**. The user keeps access to other assigned workspaces. |
| The user leaves the organization or needs access suspended | Select **Disable** and confirm. Archer ends the user’s login sessions but keeps the account, memberships and external links. The same identity cannot create another account automatically. |

!!! warning "Before deleting an account"
    To prevent automatic registration with the same identity, select **Disable**. Deleting the account removes memberships, login sessions and external links. You cannot undo deletion. Archer can create another account if the external identity still qualifies.

    Keep at least one active Owner. You cannot demote, disable or delete the last active Owner.
