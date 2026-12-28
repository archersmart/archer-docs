# Account { #account-settings }

Use Feishu or GitHub to sign in to the team web app or link an existing Archer account. To set up sign-in for your team, see the [administrator guide](../access/sign-in-methods.md).

!!! note
    In the desktop app, **Continue locally** skips sign-in by default. After you sign in to a team server, **Settings → Account** shows the **Security** section. Use a browser to link an external account.

## First sign-in with Feishu or GitHub { #external-sign-in }

Open your team’s HTTPS address in a browser. When an administrator enables external sign-in, Archer collapses the password form. Select **Sign in with password** to expand it.

![Team sign-in page with Feishu, GitHub and the collapsed password form](../../assets/en/user-guide/login/external-sign-in.png){ width="390" }

- **Already have an Archer account or an initial password?** Sign in with your Archer password first. Then [link your external account](#link-account). If you use an unlinked Feishu account first, Archer may create a separate account without your existing projects.
- **Does your team use Feishu for new accounts?** Select **Sign in with Feishu**. Check your organization and account before you authorize the app. Archer creates a Basic account and adds you to the default workspace. Ask an administrator for access to other workspaces.
- **New to Archer and want to use GitHub?** Ask an administrator to create an Archer account. Then [link GitHub](#link-account). Archer does not create accounts automatically for GitHub users.

For other methods, see the [first sign-in rules](../access/sign-in-methods.md#choose).

## Link an existing account { #link-account }

1. Sign in with your Archer username and password. Change your initial password if prompted.
2. If you already see **Account security**, go to the next step. Otherwise, select your account at the bottom of the sidebar. Open **Settings → Account** and select **Link my account**.

    ![Link my account button in Account settings](../../assets/en/user-guide/settings/account.png)

3. On **Account security**, check your Archer username. Select **Link** next to the sign-in method you want.

    ![Account security showing unlinked Feishu and GitHub accounts with separate Link buttons](../../assets/en/user-guide/settings/link-account.png)

4. Enter your current Archer password and select **Continue**.
5. On the provider’s page, choose your own account and authorize the app.
6. Back in Archer, check the username and the masked external account details. Select **Confirm link** only if both accounts belong to you. Archer never links accounts automatically by email.
7. Sign out and sign back in with the linked method. Check your username and workspace. Verify that you can open your original projects. Linking grants no additional permissions.

## Troubleshoot external sign-in { #sign-in-help }

| Symptom | What to do |
| --- | --- |
| A provider button is missing | Open the team’s HTTPS address in a browser. The desktop app does not offer external sign-in for remote servers. If the button is still missing, ask an administrator to check the method. |
| Archer reports an unlinked account after GitHub authorization | Select **Sign in with password**. Sign in to your existing account and [link GitHub](#link-account). Sign out, then sign in with GitHub. |
| Only the default workspace appears after Feishu sign-in | Check your Archer username and Feishu organization. If the username is correct, ask an administrator to check your workspace membership. If Archer created another account, sign out and use your original account. If the new account already uses your Feishu identity, ask an administrator to check both accounts. Keep your original account and projects. |
| Password sign-in stops at Account security | The [platform sign-in policy](../access/sign-in-methods.md#policy) may require a specific method. Link an allowed account, sign out and sign back in with that method. |
| Sign-in still fails | Give the administrator the time of failure, sign-in method and reference number. Keep passwords, tokens and callback authorization codes private. |

## View Current Identity { #profile }

Open **Settings → Account**. Under **Security**, check your display name or username and your platform role (Owner, Admin or Basic).

## Change Password { #change-password }

If you have no local Archer password, manage your password with your sign-in provider. To change a local Archer password, follow these steps.

1. Open **Settings → Account**.
2. Click **Change password** in the **Security** section.
3. Enter your **Current password**. Enter at least 8 characters in **New password**.
4. Type the new password again in **Confirm new password**. Select **Change password**.

Archer signs you out of other browsers and devices. Use your new password to sign in again on those devices.

If you forget your current password, ask a platform administrator to [reset it](../access/users.md#security).

## Sign Out and Manage Sessions { #logout }

- To sign out on this device, select your account at the bottom of the sidebar. Select **Sign out**.
- To revoke other login sessions or API keys, open [Settings → Credentials](credentials.md).
- To switch servers or sign in again, see [Sign In & Connect to Server](../../installation/web.md).
