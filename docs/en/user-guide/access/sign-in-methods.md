# Sign-in methods

Platform Owners and Admins can set up external sign-in for all workspaces. To link your own Feishu or GitHub account, see [First sign-in and account linking](../settings/account.md#external-sign-in).

## Before you start { #prepare }

1. Open your team’s [HTTPS address](../../installation/https-and-proxy.md) in a browser. Sign in as a platform Owner or Admin. The workspace admin role alone does not grant this permission.
2. Ask the operator to check that the server uses authentication. The server must keep the same encryption key across restarts. Its public URL must match the address you use in your browser.
3. Check that you can manage the provider’s app. Invite one employee to test the new method.
4. Select **Users & auth** at the bottom of the main sidebar. Under **Sign-in & security**, select **Sign-in methods**. For initial setup, you can also use the home page prompt.

![Sign-in methods with eight providers, search and protocol filters](../../assets/en/user-guide/access/sign-in-methods.png)

## Choose a method { #choose }

**If you already have an Archer account, sign in with your password first. Then [link your external account](../settings/account.md#link-account).** Archer never merges accounts by name or email.

The table shows what Archer does when someone signs in with an unlinked external account.

| Method | Eligible identity | First sign-in |
| --- | --- | --- |
| [Feishu](#feishu) | Member of the verified organization with access to the app | Creates an account |
| WeCom | Internal member of the specified company, excluding external contacts | Creates an account |
| DingTalk | User of the internal app in the specified organization | Creates an account |
| Microsoft Entra ID | User in the specified tenant | Creates an account |
| [GitHub](#github) | GitHub.com user | Link first |
| Google | If you specify a Google Workspace domain, the account must belong to it | Archer creates an account if you specify a domain. Otherwise, link first |
| Keycloak | User with app access in the configured realm | Creates an account |
| Generic OIDC | Users who can access the app through the trusted identity provider | Creates an account |

- When **Archer creates an account**, it assigns the Basic platform role. The user joins the default workspace as a member. Before enabling sign-in, review app access and the shared content in the default workspace.
- For methods marked **Link first**, employees need an Archer account. If necessary, [create a local user](users.md#create-user). Ask the employee to link their own external account.

## Set up Feishu { #feishu }

1. In Archer, select **Set up Feishu** and open the [Feishu developer console](https://open.feishu.cn/app).
2. We recommend a dedicated custom enterprise app for sign-in. Include the pilot employee in the app’s availability scope.
3. Copy the callback URL from Archer. In Feishu, add it under **Development → Security Settings → Redirect URLs**. Save it and check the scheme, host, port and path.
4. Open **Credentials & Basic Info** in the same app. Copy the **App ID** and **App Secret** into Archer. Do not send the secret in chat.
5. For a new connection, leave `tenant_key` blank to let Archer detect the organization during testing. If you know the tenant key, enter it. Archer then checks for an exact match.

    ![Feishu setup with the callback URL, app credentials and optional tenant key](../../assets/en/user-guide/access/feishu-setup.png)

6. Switch to the intended organization in Feishu. In Archer, select **Test connection** and authorize the app. You can skip the API explorer.
7. Back in Archer, check the test account and tenant key. If the organization is wrong, select **Cancel**, switch organizations in Feishu and test again.
8. If Archer detected the organization automatically, select the confirmation checkbox. After you verify the details, select **Confirm and enable**.

![Successful test awaiting verification of the detected Feishu organization](../../assets/en/user-guide/access/feishu-confirm.png)

!!! warning "Asked for spreadsheet permissions or ongoing access?"
    Archer uses only the organization and user identifiers for sign-in. It needs no additional Feishu business API permissions. An existing app may request other permissions. If so, cancel and review the app’s permissions.

    If you used the API explorer, remove temporary redirects and keep the Archer callback. Removing a redirect does not revoke access. Review existing grants and revoke any you no longer need.

## Set up GitHub { #github }

1. Select **Set up GitHub**. In GitHub, go to **Settings → Developer settings → OAuth Apps → New OAuth App**.
2. Paste the Archer homepage address into **Homepage URL**. Omit `/#/login`.
3. Copy the full GitHub callback URL from Archer into **Redirect URIs** (formerly **Authorization callback URL**). Do not reuse the Feishu callback. Leave Device Flow off.
4. Register the app and copy the **Client ID**. Select **Generate a new client secret**. Enter both values in Archer.

    ![GitHub setup showing the separate homepage and callback URLs and client credentials](../../assets/en/user-guide/access/github-setup.png)

5. Select **Test connection** and authorize the app on GitHub. Archer needs only the public user ID. If the app requests repository or organization access, cancel and check the app.
6. Return to Archer and select **Confirm and enable**. GitHub sign-in does not verify employment. Ask the pilot employee to link their existing Archer account before signing in with GitHub.

## Verify employee sign-in { #verify }

1. **Check the test result.** A successful test means Archer received a valid authorization result. It does not link your administrator account or change your current login session.
2. **Check the sign-in page.** Look for **Enabled** in the list. Open the team sign-in page in a private window and check for the new button. Setting a default only makes that button more prominent.
3. **Verify an existing account.** Ask the pilot employee to [link their account and sign in again](../settings/account.md#link-account). Verify that the username, workspace and permissions stay the same.
4. **Verify automatic account creation.** If the method supports it, ask an employee without an Archer account to sign in. Check that the new user has the Basic role and belongs only to the default workspace.

## Require selected methods for regular members { #policy }

The **Platform sign-in policy** determines how regular members can enter **all workspaces**.

1. Find **Platform sign-in policy** at the bottom of **Sign-in methods**. **Standard sign-in** accepts passwords or any enabled external method.
2. Select **External sign-in only**. Choose at least one enabled connection that an employee has tested. If you select only Feishu, regular members who used GitHub must sign in again through that Feishu connection.

    ![Platform policy allowing only Feishu for workspace access, with GitHub unchecked](../../assets/en/user-guide/access/sign-in-policy.png)

3. Select **Preview impact and enable**. Check which members still need to link accounts. Review affected login sessions, API keys and OAuth grants.
4. If anyone needs time to prepare, select **Cancel**. Ask members to link their accounts. Update affected clients to use allowed credentials, then preview again.
5. Select **Confirm and apply now**. Archer immediately blocks workspace access for member sessions and credentials that do not meet the policy. This includes remote password sign-in from the desktop app.

![Impact preview listing members who need to link, affected sessions and credentials](../../assets/en/user-guide/access/sign-in-impact.png)

**Regular members** can use a password to open **Account security** and link an account. They must then sign out and sign in with an allowed external method.

**Platform Owners and Admins** can always sign in with a password. If a provider fails, sign in with your administrator password to repair the connection. To restore password access for members, select **Standard sign-in**, preview the change and confirm. Suspending the last allowed connection leaves the restriction in place.
