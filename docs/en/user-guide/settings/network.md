# Network { #network-settings }

Open **Settings → Network** to configure proxy connections, bypass rules, and proxy authentication. You can also test connectivity with built-in diagnostics. Use this page when your corporate network routes model providers, messaging channels, or update feeds through an HTTP, HTTPS, or SOCKS proxy.

![Network settings page](../../assets/user-guide/settings/network.png)

## Scope and Permissions { #scope }

Only **platform administrators** (`admin`) and **owners** (`owner`) see and manage **Network** in the Settings sidebar. Standard members do not see this entry.

The form shown depends on how Archer runs:

- **Local desktop app (Desktop proxy)**: Displays **Proxy settings**, which apply to the desktop app and its embedded service on this computer without affecting remote server proxy settings.
- **Team web app or desktop connected to a remote server (Server proxy)**: Displays **Server proxy** only, which applies to outbound requests from the connected Archer server (the proxy URL must be reachable from that server's network). If a web browser connects to a local server managed by the desktop app, the page displays "This server is managed by the desktop. Configure it locally." with no form.
- **Local desktop app connected to a server-managed backend**: Displays **Server proxy** together with a collapsible **Desktop proxy** section.

!!! note
    Proxy and connection mode settings have fixed exceptions. Wiki web fetches and passwordless private models use restricted direct connections. Tool subprocess environments stay unchanged. PAC and WPAD automatic proxy scripts are unsupported.

## Configure Connection Mode { #proxy-mode }

1. Open **Settings → Network**.
2. Under **Connection mode**, select one of three modes:
    - **System** (default): Uses proxy settings from the operating system or environment variables. Click **Refresh system proxy** to reload the latest system settings.
    - **Direct**: Connects all managed requests directly without a proxy.
    - **Custom proxy**: Specifies a manual proxy URL and optional settings:
        - **Proxy URL**: Enter the full address with scheme and port (`http`, `https`, `socks5`, or `socks5h`; port `1–65535`, such as `http://127.0.0.1:7890`). Do not embed a username or password in the URL.
        - **Bypass rules (one per line)**: Enter `*`, domain suffixes, IPs, or CIDR blocks that skip the proxy, such as `.example.com` or `10.0.0.0/8`.
        - **Proxy authentication (optional)**: If your proxy requires authentication, enter both **Username** and **Password** (each up to 255 characters; leave both blank if unused). After saving, Archer notes "Credentials are saved; the password is never displayed." Check **Clear saved credentials** and save to remove them.
3. Adjust **Also use proxy for remote MCP** as needed (on by default; applies to **System** and **Custom proxy** modes and is disabled in **Direct** mode). When off, remote MCP requests connect directly while other requests remain unchanged.
4. Click **Save**. Archer shows "Settings saved. Check the connection status." and **automatically runs a connection test**.

## Test Connection and Advanced Diagnostics { #diagnostics }

- **Test unsaved drafts anytime**: Click **Test connection** to validate the current form draft even before saving (click **Cancel test** at any time to stop; editing any field cancels an active test).
- **Review the test result card**: Once the test completes, the result card displays pass/fail status, duration (`ms`), **Execution location** (`This device` or `Server`), **Route** (`Proxy connection`, `Direct`, or `Proxy bypass`), and **Source**, along with **Tested provider**, **HTTP status**, **Failure stage** (`Address resolution`, `Cancelled`, `Connection timeout`, `Proxy authentication`, `Proxy tunnel`, `TLS handshake`, `Proxy connection`, or `Target response`), and the error message when applicable.
- **Inspect policy status and Advanced diagnostics**: The policy status row below the form shows `Active`, `Pending`, or `Could not apply`. Expand **Advanced diagnostics** to inspect **Effective route sources**, **Saved version**, **Effective version**, **Pending components**, **Applied components** (`Desktop network`, `Embedded service`, `Embedded service policy`, `Backend services`, `Managed services`), and fixed exceptions.

## Common Issues and Recovery { #troubleshooting }

- **Local network settings file cannot be read**: Archer blocks network requests by default to prevent policy bypass. Click **Preserve file and use direct connection** to restore direct access without deleting the file.
- **Saved proxy credentials cannot be read**: Click **Clear credentials and use direct connection**, or enter the proxy username and password again and save.
- **Concurrent edit conflict**: If someone else updated settings while you edited, Archer keeps your local draft. Click **Reload** to fetch the latest settings before saving.
- **PAC/WPAD or unreadable system proxy warning**: When the system uses PAC/WPAD scripts or system proxy settings cannot be read, destinations without an environment proxy or bypass rule cannot connect. Switch to **Custom proxy** and enter an explicit proxy URL, or click **Use direct connection**.
