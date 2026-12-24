# About { #about-settings }

Open **Settings → About** to view desktop and server version and architecture details. On desktop or as a platform administrator, you can also manage desktop update preferences and inspect policy diagnostics. Platform administrators can configure deployment telemetry and view Docker Compose server upgrade commands.

![About settings page](../../assets/user-guide/settings/about.png)

## Version & Environment { #environment }

This section shows the current runtime environment for all users. Use these details when collecting information for [Troubleshooting](../../troubleshooting.md#reporting):

- **Application**: Current product display name (default `Archer`).
- **Desktop version** (shown on desktop) and **Server version** (including build commit metadata).
- **Platform** (operating system or `Web browser`), **Architecture**, and **Build channel** (`Stable` or `Nightly`).

!!! note
    If an Apple Silicon (`arm64`) Mac runs an `x64` build under Rosetta, this page shows a notice. The next update migrates automatically to the native `arm64` build.

## Desktop Updates and Preferences { #desktop-updates }

On desktop, this card displays the update status (`Ready`, `Checking…`, `Up to date`, `Update available`, `Downloading`, `Ready to install`, `Update error`, or `Disabled`) and **Last checked** time. **Only platform administrators** can check, download, install, or edit these preferences:

- **Actions and release notes**: Click **Check for updates** to fetch the latest version and categorized release notes. When an update is available, click **Download update**. After download finishes, click **Restart & install**, **Open installer**, or **Reveal in Finder** (**Reveal in Explorer** on Windows). See [Upgrade Desktop App](../../upgrade/desktop.md) for full steps.
- **Update channel**: Switch between **Stable** and **Nightly**. If organization policy blocks Nightly builds, switch back to **Stable**. Switching from Nightly to Stable never downgrades local data. Archer moves to Stable automatically when a newer Stable release ships.
- **Check frequency**: Choose **Every 4 hours**, **Every 24 hours**, or **Manual only**.
- **Update server URL**: Leave blank to use the default update feed. For an intranet mirror, enter an `https://` URL and click **Save**, or click **Reset** to restore the default. Remote desktop connections inherit the connected server's update policy automatically.
- **Skipped version**: If you previously skipped a release, click **Restore reminder** to receive update notices again.
- **Managed Policy & Feed Diagnostics**: Shows read-only values for **Update feed**, **Policy source** (`OS policy`, `Server CRD`, or `Default`), **Effective mode** (`Automatic checks`, `Manual only`, or `Disabled`), and **Status detail** (including disabled reasons). Enterprise IT teams can use this section to verify active intranet policies.

## Deployment Telemetry (Platform Admins) { #telemetry }

Only **platform administrators** can view and edit this section. Anonymous telemetry is fully decoupled from update checks, so reporting failures never block updates.

| Telemetry level | Data sent |
| --- | --- |
| Off | Sends no telemetry requests. Archer forces telemetry off automatically when updates are disabled or a custom intranet feed is set. |
| Minimal (version & platform) | Sends only a random deployment ID (`deploymentUID`), server version, update channel, deploy mode, operating system, CPU architecture, storage backend, and coarse location. |
| Standard (anonymous counts) | Includes all Minimal fields plus coarse counts (workspaces, users, projects, sessions, data sources, Wikis, automation tasks, MCP servers, installed skills, host CPU cores, and memory) and non-sensitive enabled type names. |

Expand **Inspect exact anonymous fields sent** on this page to audit every field. Telemetry **never stores raw IP addresses, user identities, organization names, prompts, SQL queries, file paths, or credentials**.

## Docker Compose Server Upgrade (Platform Admins) { #server-upgrade }

Only **platform administrators** can view this section to inspect server releases and upgrade history:

- **Server update feed URL**: Sets the feed URL used to sync server release manifests. Leave blank to use the default feed. Changes apply to server release sync and connected remote desktops.
- **Available server release and preflight status**: Click **Refresh** to view **Available server release**, **Minimum upgradable version**, and the count of currently active runs. Active run counts indicate whether the upgrade script must drain runs before stopping containers.
- **Host upgrade command**: Click **Copy host upgrade command** to copy the generated command for the target release. For security isolation, the browser cannot control the Docker host directly. Run the copied command in a terminal on the Docker Compose host (see [Upgrade with Docker](../../upgrade/docker.md)).
- **Recent Upgrade History**: Lists past `ServerUpgrade` records and their states (`Pending`, `Running`, `Complete`, `RolledBack`, or `Failed`).
