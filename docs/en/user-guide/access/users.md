# Users

Use **Users** to create platform accounts, update platform roles, assign workspaces, and manage account status. All workspaces share the same platform accounts. You assign workspace access through workspace membership.

## Find and manage accounts

Enter a name or username in the user list, or filter by platform role. Click **Manage** on a user's row to perform these actions:

![User list](../../assets/user-guide/access/users-list.png)

- Edit the display name and save. The username stays fixed.
- Change the platform role and click **Save role**.
- Open **Manage workspaces** to add or remove workspace memberships and change workspace roles.
- View account activity. As needed, click **Disable**, **Enable**, **Force password change**, **Reset password**, or **Delete**.

After you reset a password, the user must set a new password at next sign-in. Deleting a user revokes all access. Removing workspace membership keeps the user account. Archer requires at least one active `owner`. You cannot demote, disable, or delete the last active `owner`.

## Create a user

1. In the left menu, open **Access & permissions → Users** and click **Create user**.
2. Enter **Name** and **Display name**. **Name** is the fixed account identifier. **Display name** appears in the UI, and you can edit it later. Use lowercase letters, numbers, underscores, or hyphens for **Name**, starting and ending with a letter or number.
3. Select a platform role. Choose `basic` for regular users. See [Roles & Permissions](roles.md) for role details.
4. Set an **Initial password**, or click **Generate password**. The password must be at least 8 characters long. The user must change it after their first sign-in.
5. Optionally select an **Initial workspace**. The user joins that workspace as a member. You can also add memberships later under [Manage members](workspaces.md#members).
6. Click **Create**, then deliver the initial sign-in details to the user securely.

![Create user dialog](../../assets/user-guide/access/create-user.png)

!!! note
    If Archer reports that the user was created but initial workspace assignment failed, add the membership under workspace member management. Do not create the account again.
