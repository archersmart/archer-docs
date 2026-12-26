# MCP Server { #mcp-server }

Open **Settings → MCP server** to start or stop Archer's **built-in MCP server**. It exposes authorized workspace operations and resources to external agent clients such as **Claude Code**, **Codex**, and **Claude Desktop**. External clients call enterprise capabilities while enforcing Archer's live RBAC permissions.

![MCP server settings page](../../assets/user-guide/settings/mcp-server.png)

## Enable the Built-in MCP Server { #enable }

1. Open **Settings → MCP server**.
2. Turn on **Enable built-in MCP server** in the top-right corner of the **Built-in MCP server** card (next to **Manage credentials**). Only **platform administrators** can toggle this switch; changes apply immediately and the status badge changes from `Disabled` to `Running`.
3. Once enabled, the built-in Streamable HTTP endpoint (`<your-archer-url>/mcp`, such as `http://127.0.0.1:17888/mcp` or `https://archer.example.com/mcp`) and standard MCP **OAuth 2.1 auto-discovery** activate immediately. Click **Copy** to copy the endpoint URL.

### Four Progressive-Discovery Meta-Tools

To avoid flooding external clients with large tool catalogs at once, the built-in MCP server exposes 4 progressive-discovery meta-tools. Every call checks the signed-in user's live RBAC permissions in the target workspace:

| Meta-tool | Permission type | Purpose |
| --- | --- | --- |
| `archer_ops_list` | Read-only | Search authorized CLI operations in the current workspace. |
| `archer_ops_describe` | Read-only | Inspect parameters, examples, and transport rules for one operation. |
| `archer_ops_call` | Read / Write | Preview or run a registered CLI operation under live RBAC. |
| `archer_crd` | Read / Write | Discover schemas, query, and manage controlled CRD resources. |

## Connect an MCP Client { #connect-clients }

In the **Connect an MCP client** card below, switch between the **Claude Code**, **Codex**, and **CLI (stdio)** tabs to copy ready-to-run commands. Prefer the built-in Streamable HTTP endpoint whenever possible.

### Choose an Authentication Mode

On the **Claude Code** and **Codex** tabs, switch **Authentication** between:

- **OAuth 2.1**: Works with `https://` URLs and local loopback addresses (`localhost`, `127.0.0.1`, or `[::1]`), where Archer selects it automatically with a `Recommended` badge. On first connect, Claude Code, Codex, and Claude Desktop open a browser window automatically for sign-in approval.
- **API Key (Bearer)**: Automatically selected with a `Recommended` badge on plain non-loopback LAN HTTP (where Claude Code and Codex block OAuth 2.1), and ideal for headless terminal or script environments.
    - Click **Generate MCP API Key** to create a 30-day key bound to your current account permissions and prefill the commands below (before generating, snippets use `<YOUR_ARCHER_API_KEY>`). Once generated, Archer displays a masked badge with **Copy key**, **Clear**, and **Regenerate** actions; plaintext stays in memory only and clears when you close the dialog.
    - You can also click **Manage credentials** in the card header to open [Credentials](credentials.md) and create or revoke keys manually.

### Connect Claude Code

=== "OAuth 2.1 (Recommended)"

    Add via the Claude Code CLI:

    ```sh
    claude mcp add --transport http archer https://archer.example.com/mcp
    ```

    Or add to `.mcp.json` in your project root:

    ```json
    {
      "mcpServers": {
        "archer": {
          "type": "http",
          "url": "https://archer.example.com/mcp"
        }
      }
    }
    ```

=== "API Key (Bearer)"

    Add via the Claude Code CLI (replace `<YOUR_ARCHER_API_KEY>` with your full key):

    ```sh
    claude mcp add --transport http archer https://archer.example.com/mcp --header "Authorization: Bearer <YOUR_ARCHER_API_KEY>"
    ```

    Or add to `.mcp.json`:

    ```json
    {
      "mcpServers": {
        "archer": {
          "type": "http",
          "url": "https://archer.example.com/mcp",
          "headers": {
            "Authorization": "Bearer <YOUR_ARCHER_API_KEY>"
          }
        }
      }
    }
    ```

### Connect Codex

=== "OAuth 2.1 (Recommended)"

    Add via the Codex CLI:

    ```sh
    codex mcp add archer --url https://archer.example.com/mcp
    ```

    Or add to `~/.codex/config.toml`:

    ```toml
    [mcp_servers.archer]
    url = "https://archer.example.com/mcp"
    ```

=== "API Key (Bearer)"

    Pass the token via an environment variable. Add `export ARCHER_MCP_TOKEN=...` to `~/.zshrc` or `~/.bashrc` so new terminals keep working without running `codex mcp login`:

    ```sh
    export ARCHER_MCP_TOKEN='<YOUR_ARCHER_API_KEY>' && codex mcp add archer --url https://archer.example.com/mcp --bearer-token-env-var ARCHER_MCP_TOKEN
    ```

    Or add to `~/.codex/config.toml`:

    ```toml
    [mcp_servers.archer]
    url = "https://archer.example.com/mcp"
    http_headers = { Authorization = "Bearer <YOUR_ARCHER_API_KEY>" }
    ```

### Connect via CLI (stdio) for Headless or SSH Environments

Use stdio mode only in headless servers, SSH terminals, or setups that need custom local CLI flags. At the top of the **CLI (stdio)** tab, choose **Target workspace** and customize **CLI command / path** (default `archer`) to generate ready-to-copy commands:

1. Sign in to the target Archer server (when using a workspace other than `default`, the command adds `--workspace <workspace-name>`):

```sh
archer auth login https://archer.example.com
```

2. Optionally install the Archer CLI skill for Claude Code and Codex:

```sh
archer skills sync
```

3. Add the stdio server to your client:

```sh
# Add to Claude Code
claude mcp add --transport stdio archer -- archer mcp serve

# Or add to Codex
codex mcp add archer -- archer mcp serve
```

!!! warning
    If your server runs on a non-loopback plain `http://` intranet address and you want OAuth 2.1, set up [HTTPS & Reverse Proxy](../../installation/https-and-proxy.md) or use an SSH port-forwarding tunnel. Otherwise, use **API Key (Bearer)** authentication.
