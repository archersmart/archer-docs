# Web Capabilities { #web-capabilities }

Open **Settings → Web capabilities** to configure **browser actions** and **web retrieval** in Archer. When authorized, agents can open web pages, interact with browsers, search public information, and read page text.

The page has two tabs at the top: **Browser** and **Retrieval**. Changing browser or retrieval settings requires **platform administrator** permission. Both tabs **auto-save** changes (no Save button; click **Retry** if saving fails), and changes apply only to new runs.

## Browser { #browser }

The **Browser** tab controls browser actions and page reading across all workspaces.

![Web capabilities Browser settings page](../../assets/user-guide/settings/web-capabilities-browser.png)

### Enable and Configure Browser Providers

1. Open **Settings → Web capabilities → Browser**.
2. Turn on **Enable browser access**. When this master toggle is off, browser-dependent actions and page reading are unavailable.
3. Enable one or both browser providers for your scenario (each toggle saves automatically and applies to new runs):
    - **Agent Browser**: Runs a separate Chromium browser managed by Archer. Use it for automated browsing and scraping when you do not need signed-in sessions. Expand **Details** to toggle **Headed mode (show browser window)** (marked **Experimental**; headless mode is the only verified mode on Windows).
    - **Kimi WebBridge**: Connects to your local Chrome or Edge browser and reuses signed-in sessions.
4. Click **Refresh status** and confirm the provider shows `Available`. Expand **Details** to view the detected version, last checked time, and probe details. **Browser activity** at the bottom shows tasks currently using a browser.

### Connect Kimi WebBridge

Installing the browser extension alone is not enough. Complete these four steps to pair Kimi WebBridge:

1. Expand **Details** on the **Kimi WebBridge** row, open **Install and pairing guide**, and install the Kimi WebBridge browser extension in Chrome or Edge.
2. Run the command from the guide in your local terminal (macOS / Linux or Windows PowerShell) to start the local WebBridge service.
3. Open Chrome or Edge and follow the extension popup to complete pairing.
4. Return to Archer and click **Refresh status**. You can use Kimi WebBridge once its status becomes `Available`.

!!! warning
    The local WebBridge daemon runs without authentication by default. While it runs, any process on this machine can control your browser and use your signed-in sessions. Archer's per-run approval governs only Archer itself. It does not authenticate, start, stop, restart, or upgrade the daemon. Run it only on trusted personal devices when needed.

### Troubleshoot Browser Status

- **Agent Browser shows unavailable or startup failed**: Run `agent-browser --version` on the machine running Archer to confirm the binary works and Chromium can launch. Restart Archer, then click **Refresh status**.
- **Checks keep timing out**: Wait a moment and click **Refresh status**. If timeouts continue, restart Archer.

## Retrieval { #retrieval }

On the **Retrieval** tab, **Enable web search** at the top applies across the entire platform, while the **Workspace · `<name>`** section below configures web search and public page reading providers for the active workspace.

![Web capabilities Retrieval settings page](../../assets/user-guide/settings/web-capabilities-retrieval.png)

### Configure Web Search and Page Reading

1. Open **Settings → Web capabilities → Retrieval**.
2. Turn on **Enable web search** (applies across the platform).
3. Under the workspace card, choose a **Search provider**:
    - **Bing HTML**: Uses built-in Bing web search, including time-sensitive queries, with no extra API key.
    - **DeepSeek Search API**: Sends search queries to DeepSeek's official search API. Usage may incur charges.
4. Choose a **Public page reader**:
    - **Direct public fetch**: Reads public HTML directly through Archer's configured network policy, automatically retries transient fetch errors, validates redirects, and extracts article text from structured metadata. Use browser capabilities for pages that require sign-in or complex JavaScript rendering.
    - **DeepSeek Fetch API**: Sends public URLs to DeepSeek through Archer's network policy. Usage may incur charges.
5. Set **Max results per search** to a whole number from `1` to `50` (default `10`), or click **Use default**.
6. If you selected **DeepSeek Search API** or **DeepSeek Fetch API**, choose a provider under **DeepSeek API key from Models** with an official DeepSeek API key. Auto-save waits until a key is chosen ("Choose an API key to save automatically."). If none exists yet, click **Open Models** to add one; Archer preserves your Retrieval draft and refreshes key status when you return (see [Model Configuration](../models.md)).
7. Changes save automatically ("Changes save automatically and apply to new searches and page reads.").

!!! note
    Page reading requires Browser access. When **Enable browser access** is off on the **Browser** tab, new runs cannot read pages; click **Open Browser settings** in the notice to turn it on.
