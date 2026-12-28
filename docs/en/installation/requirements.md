# Requirements { #requirements }

Before installing Archer, choose the deployment mode that fits your use case, then verify the hardware, software, and network requirements.

## Choosing a Deployment Mode { #deployment-modes }

| Comparison | Desktop Installation (Desktop App) | Docker Deployment (Team Web App) |
| --- | --- | --- |
| Best for | Individual use on your own computer, or connecting to a hosted team server | Shared team access, 24/7 availability, centralized accounts and permissions |
| How it runs | Download the installer on macOS, Windows, or Linux and launch directly | Deploy on a Linux server and access through a web browser |
| Database | No separate installation needed. Data is stored locally on your machine. | Includes a bundled PostgreSQL 16 database, or connects to an existing database |
| Sign-in | Use locally right away, or switch to a team server | Password or [external sign-in](../user-guide/settings/account.md#external-sign-in), subject to platform policy |
| Setup guide | [Desktop Installation](desktop.md) | [Docker Deployment](docker.md) |

## Desktop Requirements { #desktop-requirements }

- **Operating system**:
  - macOS (`arm64` for Apple Silicon, `x64` for Intel)
  - Windows (`x64`)
  - Linux (`AppImage`, `x64` or `arm64`)
- **Database**: No extra software is needed. Open the app and start working.
- **Network**: Access to your chosen model provider (such as DeepSeek or OpenAI), or network access to your team's Archer server.

## Docker Requirements { #docker-requirements }

### Server and Docker { #os-and-runtime }

- **Operating system**: Standard Linux server (`x86_64` or `arm64`).
- **Docker**: Standard Docker Engine and **Docker Compose v2** (`docker compose version` returns a version number). Rootless Docker is not supported.

### Hardware Recommendations { #hardware }

| Resource | Minimum | Notes |
| --- | --- | --- |
| CPU | 4 cores or more | Reserve more cores if multiple users run document parsing, web operations, or drawing analysis concurrently. |
| Memory | 8 GB or more | Supports daily team collaboration, Wiki parsing, and the bundled database. Add memory for high concurrency or local source builds. |
| Disk | 200 GB or more free space | Stores container images, chat history, uploaded attachments, Wiki sources, and scheduled backups. |

### Database { #database-requirements }

Docker deployments use **PostgreSQL 16 or later** for core data and support two setups:

- **Bundled database (recommended)**: No pre-installation needed. The default Compose setup starts and configures a PostgreSQL 16 instance automatically.
- **External company database**: If you already operate a managed cloud database (such as RDS) or self-hosted PostgreSQL 16+, prepare a dedicated database and an account with read, write, and schema creation permissions.

!!! note
    When connecting to an existing PostgreSQL instance, connect directly to the database. If you must use a connection pooler, use session mode rather than transaction mode. Transaction pooling can cause sign-in or credential management errors.

### Disk Storage { #storage-requirements }

- Besides the database, Archer stores chat history, uploaded files, original Wiki files, and project data in a persistent server volume.
- Use **local server disks or block storage (cloud disks)**. Do not mount the data volume on network file shares such as NFS, which can cause chat history read/write failures.

### Ports and Network { #network-requirements }

| Port | Default scope | Purpose |
| --- | --- | --- |
| `17888` | Localhost only (`127.0.0.1`) | Archer web and API port. Place an HTTPS reverse proxy in front for team access instead of exposing this port directly. |
| `443` / `80` | Enabled as needed | Web access ports when HTTPS is enabled (port 80 redirects to 443). |
| `5432` | Internal only (not exposed) | Bundled database port. Only Archer connects to it inside the Docker network. |

- **Outbound network**: The server must reach your configured model APIs. If the server cannot reach Docker Hub directly, pull and export the images on a connected machine and import them offline. See [Import Images Offline](docker.md#offline-images).

## Next Steps { #next-steps }

- For personal computer use: go to [Desktop Installation](desktop.md).
- For team server deployment: go to [Docker Deployment](docker.md).
