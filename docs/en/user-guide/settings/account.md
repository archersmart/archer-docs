# Account { #account-settings }

Open **Settings → Account** to view your signed-in identity and change your login password.

![Account settings page](../../assets/user-guide/settings/account.png)

!!! note
    Packaged desktop releases running in **Continue locally** mode use local single-user mode without sign-in or password changes. The **Security** section appears when you sign in to the team web app or connect the desktop app to a remote server.

## View Current Identity { #profile }

Check the **Security** section to view your display name (or username) and platform role (`Owner`, `Admin`, or `Basic`).

## Change Password { #change-password }

1. Open **Settings → Account**.
2. Click **Change password** in the **Security** section.
3. In the dialog, fill in **Current password**, **New password** (at least 8 characters), and **Confirm new password**, then click **Change password**.

After the update succeeds, Archer displays "Password changed. All other sessions were signed out." Your login sessions on other browsers and devices end immediately. Sign in again with the new password.

If you forget your current password, you cannot reset it on this page. Ask a platform administrator to reset it under **Access & permissions → Users**.

## Sign Out and Manage Sessions { #logout }

- **Sign out on this device**: Click the account menu at the bottom of the left sidebar and select **Sign out**.
- **Manage other sessions and API keys**: Open [Credentials](credentials.md) to view and revoke active login sessions.
- **Switch servers or sign in again**: See [Sign In & Connect to Server](../../installation/web.md).
