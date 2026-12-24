# Credentials { #personal-credentials }

Open **Settings → Credentials** to manage the **login sessions** and **API keys** for your signed-in account. Use this page to check signed-in devices, issue keys for scripts or MCP clients, and revoke compromised credentials immediately.

![Credentials settings page](../../assets/user-guide/settings/credentials.png)

!!! tip
    If you are a platform administrator and need to filter, audit, or revoke credentials across all users, use [Access & Permissions → Credentials](../access/credentials.md).

## Login Sessions vs. API Keys { #types }

- **Login session**: Represents an active sign-in from a browser or remote desktop app. You can inspect its status, last used time, and expiration time.
- **API Key**: Authenticates scripts, CLIs, or external agent clients (such as Bearer authentication for the [MCP Server](mcp-server.md)) against Archer APIs. An API key inherits your account's live RBAC permissions.

## Create a Personal API Key { #create-key }

1. Open **Settings → Credentials** and click **Create API Key**.
2. Enter a name to identify the key (for example, `Claude Code MCP`). Add an optional description and select a lifetime (up to 90 days).
3. Confirm creation, then copy and store the full key immediately.

!!! warning
    Archer shows the plaintext API key only once at creation. You cannot view it again after closing the dialog. Never commit keys to source repositories, public documents, or screenshots.

## Revoke Credentials { #revoke }

Find the target login session or API key in the list, click **Revoke**, and confirm:

- **Revoke current login session**: Signs out the current browser or desktop app immediately.
- **Revoke another device's login session**: Ends access on that device until the user signs in again.
- **Revoke an API key**: Invalidates all script, CLI, and MCP client requests using that key immediately. Replace it with a newly created key.
