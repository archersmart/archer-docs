# Network { #network-settings }

Open **Settings → Network** to configure proxy connections, bypass rules, and proxy authentication. You can also test connectivity with built-in diagnostics. Use this page when your corporate network routes model providers, messaging channels, or update feeds through an HTTP, HTTPS, or SOCKS proxy.

![Network settings page](../../assets/user-guide/settings/network.png)

## Scope and Permissions { #scope }

Network settings use two scopes depending on how Archer runs:

- **Desktop proxy (Local network)**: Applies to the desktop app and its embedded service on this computer. It does not change remote server proxy settings. You can edit it directly in local mode.
- **Server proxy (Server network)**: Applies to outbound requests from the connected Archer server. The proxy URL must be reachable from that server's network. Only **platform administrators** and **owners** can edit, test, or refresh server network settings.

!!! note
    Proxy and connection mode settings have fixed exceptions. Wiki web fetches and passwordless private models use restricted direct connections. Tool subprocess environments stay unchanged. PAC and WPAD automatic proxy scripts are unsupported.

## Configure Connection Mode { #proxy-mode }

1. Open **Settings → Network**.
2. Under **Connection mode**, select one of three modes:
    - **System**: Uses proxy settings from the operating system or environment variables. Click **Refresh system proxy** to reload the latest system settings.
    - **Direct**: Connects all managed requests directly without a proxy.
    - **Custom proxy**: Specifies a manual proxy URL and optional settings:
        - **Proxy URL**: Enter the full address with scheme and port, such as `http://proxy.example.internal:8080`.
        - **Bypass rules (one per line)**: Enter domain suffixes or CIDR blocks that skip the proxy, such as `.example.com` or `10.0.0.0/8`.
        - **Also use proxy for remote MCP**: Toggle as needed. When off, remote MCP requests connect directly and other requests stay unchanged.
        - **Proxy authentication (optional)**: If your proxy requires authentication, enter **Username** and **Password** (up to 255 characters each). Archer never shows the saved password again. Click **Clear saved credentials** to remove saved credentials.
3. Click **Save**.

After you save, the page shows **Saved version**, **Effective version**, and **Apply status** (`Active`, `Pending`, or `Could not apply`). It also shows the status for each managed component (`Desktop network`, `Embedded service`, and `Backend services`).

## Test Connection and Advanced Diagnostics { #diagnostics }

1. Click **Test connection** after saving your settings. Click **Cancel test** at any time to stop the check.
2. Check the **Test result** card to confirm whether the test passed. Review **Execution location** (`This device` or `Server`), **Route** (`Proxy connection`, `Direct`, or `Proxy bypass`), **Source**, and **Duration (ms)**.
3. If the test fails, expand **Advanced diagnostics** to inspect **Failure stage** (`Address resolution`, `Proxy authentication`, `Proxy tunnel`, `TLS handshake`, `Proxy connection`, `Target response`, or `Connection timeout`), **HTTP status**, and **Message**.

## Common Issues and Recovery { #troubleshooting }

- **Local network settings file cannot be read**: Archer blocks network requests by default to prevent policy bypass. Click **Preserve file and use direct connection** to restore direct access without deleting the file.
- **Saved proxy credentials cannot be read**: Click **Clear credentials and use direct connection**, or enter the proxy username and password again and save.
- **Concurrent edit conflict**: If someone else updated settings while you edited, Archer keeps your local draft. Click **Reload** to fetch the latest settings before saving.
- **PAC or WPAD warning**: When the system uses PAC or WPAD scripts, destinations without an environment proxy or bypass rule cannot connect. Switch to **Custom proxy** and enter an explicit proxy URL, or click **Use direct connection**.
