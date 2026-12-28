# Sign In & Connect to Server { #_1 }

To use a team-hosted Archer server, open the server URL in a web browser or connect from the Archer desktop app. The browser also supports external sign-in methods enabled by your administrator.

## Sign In to Your Account { #sign-in }

If you see Feishu or GitHub buttons, check [First sign-in and account linking](../user-guide/settings/account.md#external-sign-in). Existing users should expand **Sign in with password** first. Administrators can [configure sign-in methods](../user-guide/access/sign-in-methods.md).

1. Open the Archer URL from your administrator in a browser, or confirm the target server on the desktop app sign-in screen.
2. Enter the **Username** and **Password** assigned by your administrator. Select **Remember username** if you want the field pre-filled next time.
3. Click **Sign in**.

![Sign in to Archer](../assets/user-guide/login/login-page.png)

- Use the controls below the sign-in card to switch the interface language (`中文` / `English`). Use the control in the bottom-left corner to switch the theme (**System** / **Light** / **Dark**).
- Repeated incorrect passwords trigger rate limiting. Wait for the countdown shown on screen before trying again.
- If your administrator requires a password change on first sign-in, follow the prompt to set a new password before entering your workspace.

If the page fails to open or sign-in fails, see [Web Access and Sign-In Troubleshooting](../troubleshooting.md#web-access).

## Connect or Switch Servers { #connect-server }

- **First launch in the desktop app**: Choose **Continue locally**, or click **Connect to another server**, enter the address provided by your administrator (for example `https://archer.example.com`), and sign in. While the local service starts or connects to a remote server, Archer displays live progress and status details; if startup takes longer than usual, click **Retry** or open the startup diagnostics button in the bottom corner.
- **Switch servers from the sign-in screen**: Click **Connect to another server** below the sign-in button (shown as **Switch server** when the desktop app is already connected to a remote server). Enter a new address or pick one from **Recent servers**.

!!! note
    - Connecting to an unencrypted `http://` address shows a security warning. Keep built-in HTTPS enabled or configure an external reverse proxy before production use; see [HTTPS & Reverse Proxy](https-and-proxy.md).
    - If your team intranet server uses built-in internal HTTPS, install the root CA (`archer-ca.crt`) provided by your administrator into your operating system's trusted root store so both browsers and the desktop app verify the connection.

## First Sign-In (Administrator) { #first-login }

When a team server starts for the first time, Archer creates the built-in administrator account `admin` and prints its initial password in the startup logs. If initialization is not complete, the sign-in page shows a first-sign-in hint with the retrieval commands.

If you cannot view the startup logs, run the command for your deployment mode on the host:

- **Docker Compose deployment** (run in the directory containing `docker-compose.yml`):

```sh
docker compose exec archer docker-entrypoint.sh agentd bootstrap-password
```

- **Standalone deployment**:

```sh
archer bootstrap-password
```

On first sign-in as `admin`, Archer requires you to set a new password of at least 8 characters. Once changed, all active sessions on other devices are signed out automatically.

## Change Password and Sign Out { #password-and-logout }

- **Change password**: Open **Settings → Account**, click **Change password**, and enter your current and new passwords.
- **Sign out**: Open the account menu at the bottom of the sidebar and select **Sign out**.
- **Forgot password**: Ask your administrator to reset your password under **Users & auth → Users**.

## Select a Workspace { #select-workspace }

If your account belongs to multiple workspaces, click the workspace name in the top bar or sidebar and choose the target workspace from **Select workspace**. Visible projects, data sources, Wiki knowledge bases, and models switch with the workspace. If a workspace is missing, ask your administrator to check your membership under **Users & auth → Workspaces**.

Once inside your workspace, follow [Quickstart](../quickstart.md) to send your first message.
