# Quickstart { #archer }

This guide walks you through installing and starting Archer, configuring an available model, creating your first project, and completing a business conversation. You can then connect enterprise data, Wiki knowledge bases, or messaging channels.

## Prerequisites { #prerequisites }

- **Runtime environment**:
    - **Personal quick start (Desktop app)**: A macOS, Windows, or Linux computer. No separate database is required.
    - **Team shared deployment (Docker)**: A Linux server with standard Docker and **Docker Compose v2** (minimum 4 CPU cores, 8 GB RAM, and 200 GB free disk space). See [Requirements](installation/requirements.md) for details.
- **Model credentials**: Prepare at least one model provider API Key (for example DeepSeek, OpenAI, Gemini, or an internal OpenAI-compatible model endpoint). If you connect to a team Archer server, ask your administrator whether the workspace already has configured models.

## Install and Start Archer { #install-and-start }

Choose one method below to start Archer:

=== "Desktop App (Personal Quick Start)"

    1. Open the [Archer Releases page](https://github.com/archersmart/release/releases){ target="_blank" rel="noopener noreferrer" } and download the latest installer for your operating system:
        - **macOS**: `.dmg` (choose `arm64` for Apple Silicon or `x64` for Intel)
        - **Windows**: `.exe`
        - **Linux**: `.AppImage` (make it executable with `chmod +x Archer-*.AppImage`, then launch it)
    2. Complete the installation and open Archer.
    3. On the welcome screen, click **Continue locally** to enter your local workspace. If your team runs an Archer server, click **Connect to another server**, enter the server address, and sign in.

    See [Desktop Installation](installation/desktop.md) for more installation and update details.

=== "Docker Deployment (Team Server)"

    1. On your Linux server, download the deployment files and generate a database password:

    ```sh
    git clone https://github.com/archersmart/release.git
    cd release/docker
    cp .env.example .env
    openssl rand -hex 24
    ```

    2. Open `.env`, paste the generated password after `ARCHER_DB_PASSWORD=`, and start the services:

    ```sh
    docker compose up -d
    ```

    3. Wait about 20 seconds and check service readiness (a response of `ok` means startup succeeded):

    ```sh
    curl -fsS http://127.0.0.1:17888/api/readyz
    ```

    4. Retrieve the initial password for the built-in `admin` account:

    ```sh
    docker compose exec archer docker-entrypoint.sh agentd bootstrap-password
    ```

    5. Open the Archer address you configured during deployment. With the bundled HTTPS gateway, the local address defaults to `https://localhost/`. Sign in with `admin` and the initial password. Set a new password of at least 8 characters when prompted.

    ![Sign in to Archer](assets/user-guide/login/login-page.png)

    Platform administrators can [set up Feishu or GitHub](user-guide/access/sign-in-methods.md). Members should [check whether to sign in directly or link an existing account](user-guide/settings/account.md#external-sign-in).

    !!! note
        Configure [HTTPS & Reverse Proxy](installation/https-and-proxy.md) before opening access to your team across machines. See [Docker Deployment](installation/docker.md) and [Sign In & Connect to Server](installation/web.md) for full setup options.

## Configure an Available Model { #check-model }

Archer does not bundle a language model. You need at least one model with status **Available** before starting a conversation. If you use a team workspace and the bottom-right corner of the message box already shows a model name (such as `k3 · Auto`), skip this section.

1. Open **Settings → Models** (shortcut `⌘ + ,`). Under **Model providers**, click **Add provider**.
2. Choose a provider type (such as DeepSeek, OpenAI, or **OpenAI-Compatible**). Enter a **Display name** and **API Key**. For an internal private model or proxy, also enter the **Base URL**.
3. Under **Choose Models**, click **Refresh model list** and select the models you need. You can also enter a model ID (such as `deepseek-chat`) manually and click **Add ID**.
4. Click **Save and verify**. Wait until the model status changes to **Available**, then select it in **Default chat model** at the top of the page.

![Model settings page](assets/user-guide/models/models-settings-main.png)

See [Model Configuration](user-guide/models.md) for more options, including private OpenAI-compatible models and multiple connections.

## Create a Project and Start a Session { #open-session }

1. Return to the main view and confirm that the target workspace is selected in the top-right corner.
2. In the left **Projects** section, open an existing project, or click **Add project** and select a local folder as the project directory.
3. Hover over the project name and click **+** to create a new session.
4. Confirm that an available model appears at the bottom of the message box. Check the permission preset. Keep the default **Workspace Write** or select **Read Only** for text editing tasks.

### Send Your First Message { #send-message }

Paste the following text into the message box and press `Enter`:

```{ .text .archer-example }
Organize this shift handover note into three items: Symptom, Temporary action, and Next shift follow-up.
Note: Line 2 packaging machine jammed at 14:20. Cleared the jam and resumed operation. Next shift should watch for recurring jams.
```

### Check the Reply { #check-reply }

Verify that Archer's reply accurately lists all three items:

- **Symptom**: Line 2 packaging machine jammed at 14:20.
- **Temporary action**: Cleared the jam and resumed operation.
- **Next shift follow-up**: Watch for recurring jams.

The bottom of the reply also displays token usage, duration, and tool call counts for that turn.

![First session reply example](assets/user-guide/chat/reply-done.png)

If you receive no reply or see a verification error, check [Model and Session Troubleshooting](troubleshooting.md#models-and-sessions).

## Connect Enterprise Data, Knowledge, and Channels { #connect-enterprise-context }

After your first conversation, connect your business data, documents, and messaging channels as needed to expand Archer into a shared industrial AI platform:

| Goal | Quick path | Documentation |
| --- | --- | --- |
| Query business data with unified metric definitions | Seamlessly connect a business database or API data source in **Data Management → Data Ingestion**, then define columns, measures, and joins in **Semantic models** | [Databases Overview](user-guide/data-sources/index.md) · [Semantic Modeling Overview](user-guide/semantic-modeling/index.md) |
| Cite equipment manuals and SOPs in chats | Open **Wiki** in the sidebar, create a knowledge base, import PDF, Office, or web sources, link it to a project, and query with `@Wiki` | [Wiki Overview](user-guide/wiki/index.md) |
| Collaborate in Feishu and schedule report delivery | Open **Settings → Messaging platforms** to connect a Feishu bot by QR code, then create an automation task to deliver shift or line briefings to groups or direct chats | [Connect Feishu](user-guide/channels/connect-feishu.md) · [Create Task](user-guide/automation/create.md) |

## Next Steps { #next-steps }

- **Walk through a full example with attachments**: Complete the [Shift Handover Walkthrough](tutorials/shift-handover.md) to practice uploading files and verifying outputs.
- **Set up team collaboration and security boundaries**: Read [Users & auth](user-guide/access/index.md), [Session Permissions & Approvals](user-guide/session-permissions.md), and [Data Security, Backup & Recovery](installation/backup-and-recovery.md).
- **Explore core capabilities**: Learn about [RSI Self-Improvement](user-guide/rsi-self-improvement.md), [Project Memory](user-guide/project-memory.md), [Skills](user-guide/skills.md), and [Settings](user-guide/settings/index.md).
