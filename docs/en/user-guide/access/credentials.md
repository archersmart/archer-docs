# Sessions & API keys

Platform Owners and Admins can open **Users & auth → Sessions & API keys** to view or revoke other users’ credentials. To manage your own login sessions or API keys, open [Settings → Credentials](../settings/credentials.md).

## Find a device or program credential { #find }

1. Search by name, username or description, such as “Quality report”.
2. Select **All users** to choose whose credentials to view. Select **All types** to filter by **Login session** or **API Key**.
3. Check the owner, status, last use and expiration time. **Current session** marks the session you are using. Select **Refresh** to reload the list.

![The current session, Quality report API key and expiration times in the credentials list](../../assets/en/user-guide/access/credentials-list.png)

## Create an API key for your program { #create-key }

**A new API key always belongs to the signed-in account.** Filtering by another user does not change ownership. The key inherits its creator’s permissions. If a program needs an employee’s permissions, ask that employee to create the key.

1. Select **Create API Key** and enter a recognizable name and purpose, such as “Production report”.
2. Choose the shortest suitable lifetime from 1, 7, 30 or 90 days.

    ![Creating a Production report key with a description and a 30-day lifetime](../../assets/en/user-guide/access/create-key.png)

3. Select **Create API Key**. When Archer displays the key, select **Copy key**.
4. Save the key in a secure credential manager. Then select **Done**. **You cannot view the key again after closing the dialog.**
5. Configure the program with the key and send a test request. In Archer, select **Refresh**. Check the key name and last use time.

## Revoke or rotate credentials { #revoke }

If you lose a device or expose a key, check the owner and credential type. Select **Revoke** on that row and confirm. Archer blocks that credential immediately. Revoking **Current session** signs you out.

For a planned rotation, follow these steps.

1. Create a replacement key.
2. Update the program and verify that it can access Archer with the new key.
3. Revoke the old key.

If the new key fails, check the owner’s [workspace membership](workspaces.md#members) and the [platform sign-in policy](sign-in-methods.md#policy).
