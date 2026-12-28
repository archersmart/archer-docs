# Docker Deployment { #docker-install }

Follow this guide to deploy the team edition of Archer on a Linux server in minutes. The default configuration includes a bundled database, so you do not need to install extra database software first.

## Prerequisites { #prerequisites }

1. Verify that your server meets the [Docker requirements](requirements.md#docker-requirements) (Linux, Docker, and Docker Compose v2).
2. Download the `docker/` deployment files from the [Archer release repository](https://github.com/archersmart/release){ target="_blank" rel="noopener noreferrer" }. If your server has Git access, clone the repository and enter the `docker` directory. For offline servers, clone the repository on a connected machine and copy the files to the server (for example, `/srv/archer/release/`):

```sh
git clone https://github.com/archersmart/release.git
cd release/docker
```

!!! note "Check your deployment files first"
    The built-in HTTPS steps require `Caddyfile.internal`, `Caddyfile.acme` and `Caddyfile.custom`. Check that `.env.example` also includes `ARCHER_TLS_MODE`. If you have only `Caddyfile.example`, follow the instructions for that release or obtain the matching updated deployment files.

## Option 1: Default One-Command Deployment (Bundled Database, Recommended) { #bundled-postgres }

This option starts Archer and its bundled PostgreSQL database automatically in 4 steps.

### Step 1: Set a database password

Copy the environment template and generate a random password:

```sh
cp .env.example .env
openssl rand -hex 24
```

Open `.env` and paste the generated password after `ARCHER_DB_PASSWORD=`:

```dotenv
# Pin the project name so moving the deployment folder never loses data
COMPOSE_PROJECT_NAME=archer

# Enable built-in Caddy HTTPS by default (set to docker-compose.yml if Nginx already uses 80/443)
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml

# Required: paste the generated random password here (startup fails if left blank)
ARCHER_DB_PASSWORD=YOUR_GENERATED_PASSWORD

# Public/LAN hostname or IP (keep localhost for local evaluation)
ARCHER_TLS_MODE=internal
ARCHER_TLS_HOST=localhost
```

The password can contain any letters, numbers, or special characters. Archer handles encoding automatically.

### Step 2: Start the services

```sh
docker compose up -d
```

### Step 3: Verify startup

Wait about 20 seconds, then check the service status:

```sh
docker compose ps
curl -fsS http://127.0.0.1:17888/api/readyz
```

When `postgres` and `archer` show `healthy`, `caddy` is running, and the second command returns `ok`, the stack is ready.

### Step 4: Get the initial password and sign in

On first startup, Archer creates a built-in `admin` account and prints its initial password in the startup logs. If you cannot see those logs, run this command in the directory containing `docker-compose.yml`:

```sh
docker compose exec archer docker-entrypoint.sh agentd bootstrap-password
```

Open `https://<your ARCHER_TLS_HOST>/` (for example `https://localhost/` locally) and follow [Sign In & Connect to Server](web.md) to sign in as `admin` and change the password right away.

!!! note
    Built-in internal HTTPS (`ARCHER_TLS_MODE=internal`) is enabled by default, so browsers show a self-signed warning on first visit. Export the root CA once to trust it on team devices, or switch to automatic public ACME or corporate certificates in [HTTPS & Reverse Proxy](https-and-proxy.md#caddy-tls).

## Option 2: Connect to an Existing PostgreSQL Database { #external-postgres }

If your organization already runs a managed cloud database (such as RDS) or a standalone PostgreSQL 16+ server, skip the bundled database and connect directly:

1. Create a dedicated database and user account with read, write, and schema creation permissions.
2. Copy the environment template and enter the database connection URL:

```sh
cp .env.example .env
```

```dotenv
COMPOSE_PROJECT_NAME=archer
COMPOSE_FILE=docker-compose.external-db.yml:docker-compose.tls.yml
ARCHERSMART_DATABASE_URL=postgres://archer:YOUR_DB_PASSWORD@pg.example.internal:5432/archer?sslmode=require
ARCHER_TLS_MODE=internal
ARCHER_TLS_HOST=archer.internal
```

3. Start Archer and confirm that the readiness check returns `ok`:

```sh
docker compose up -d
curl -fsS http://127.0.0.1:17888/api/readyz
```

??? note "Need to verify a private enterprise database certificate?"
    If your database requires `sslmode=verify-full` with an internal CA certificate, create `docker-compose.pg-tls.yml` in the same directory to mount the certificate into the container:

    ```yaml
    services:
      archer:
        volumes:
          - ./ca.crt:/etc/archer/ca.crt:ro
    ```

    Replace `?sslmode=require` in the database URL with `?sslmode=verify-full&sslrootcert=/etc/archer/ca.crt`. Update `COMPOSE_FILE` in `.env` to keep both HTTPS and the database CA mount.

    ```dotenv
    COMPOSE_FILE=docker-compose.external-db.yml:docker-compose.tls.yml:docker-compose.pg-tls.yml
    ```

    ```sh
    docker compose up -d
    ```

## Common Configuration Options { #env-reference }

Most deployments only need to adjust the settings below (see `.env.example` for the full list):

| Variable | When to change | Description |
| --- | --- | --- |
| `ARCHER_DB_PASSWORD` | Required for bundled database | Password for the bundled database. Startup fails if blank. |
| `ARCHERSMART_DATABASE_URL` | Required for external database | Connection URL for an existing PostgreSQL 16+ database. |
| `COMPOSE_PROJECT_NAME` | Running multiple stacks | Defaults to `archer` so moving the deployment directory never disconnects existing volumes. |
| `COMPOSE_FILE` | Switching DB or disabling Caddy | Defaults to `docker-compose.yml:docker-compose.tls.yml` (built-in HTTPS). Set to `docker-compose.yml` when using an external Nginx/load balancer. |
| `ARCHER_TLS_MODE` / `ARCHER_TLS_HOST` | Built-in HTTPS setup | Defaults to `internal` and `localhost`; supports `internal` (local CA), `acme` (public automatic cert), and `custom` (corporate cert). See [HTTPS & Reverse Proxy](https-and-proxy.md#caddy-tls). |
| `ARCHER_PORT` | Changing internal port or LAN bind | Defaults to `127.0.0.1:17888` (localhost only). Include the bind address when changing the port. |
| `ARCHERSMART_TRUSTED_HTTP_HOSTS` | External proxy or multiple hosts | Derived automatically from `ARCHER_TLS_HOST` with bundled Caddy; list browser hostnames/IPs when using an external proxy. See [HTTPS & Reverse Proxy](https-and-proxy.md#trusted-hosts). |
| `ARCHER_VERSION` | Pinning or upgrading versions | Defaults to `latest`. Set a specific version tag to pin. |
| `ARCHER_DATA_VOLUME_EXTERNAL` / `ARCHER_POSTGRES_VOLUME_EXTERNAL` | Production data protection | Set to `true` after initial volume creation to block accidental deletion. See [Protect Volumes from Accidental Deletion](backup-and-recovery.md#volume-protection). |

??? note "More advanced settings (defaults work for most deployments)"
    | Variable | Default | Description |
    | --- | --- | --- |
    | `ARCHER_DB_USER` / `ARCHER_DB_NAME` | `archer` / `archer` | Username and database name for the bundled database. |
    | `ARCHER_POSTGRES_IMAGE` | `postgres:16` | Image reference for the bundled database. |
    | `ARCHER_IMAGE` | `archersmart/archer:latest` | Full Archer image reference, useful for private registries. |
    | `ARCHERSMART_STORAGE_DEK` | Auto-generated on first boot | 32-byte Base64 key used to encrypt API keys and secrets. Generated and saved automatically if left blank. |
    | `ARCHERSMART_DB_MAX_OPEN_CONNS` / `ARCHERSMART_DB_MAX_IDLE_CONNS` | `25` / `10` | Maximum open and idle connections in the database pool. |
    | `ARCHERSMART_DB_CONN_MAX_LIFETIME` / `ARCHERSMART_DB_CONNECT_TIMEOUT` | `5m` / `30s` | Maximum database connection lifetime and startup retry timeout. |
    | `LLM_PROVIDER` / `LLM_API_KEY` / `LLM_BASE_URL` / `LLM_MODEL` | Empty | Startup default model settings. You can also configure models after sign-in under **Settings → Models** (**Model providers**). |

## Import Images Offline (Air-Gapped Servers) { #offline-images }

If the server cannot pull directly from Docker Hub, package the images on a connected machine and transfer them:

1. On a connected machine, pull the images for your server architecture (for example, `linux/amd64`) and archive them:

```sh
docker pull --platform linux/amd64 archersmart/archer:latest
docker pull --platform linux/amd64 postgres:16
# Built-in Caddy HTTPS is enabled by default, so include the Caddy image
docker pull --platform linux/amd64 caddy:2-alpine

docker save archersmart/archer:latest postgres:16 caddy:2-alpine | gzip > archer-images.tar.gz
```

2. Transfer `archer-images.tar.gz` to the server and load it:

```sh
gunzip -c archer-images.tar.gz | docker load
```

3. Return to the deployment directory and run `docker compose up -d`.

## Mount Read-Only SQLite Business Files { #sqlite-datasource }

If your equipment or business system exports SQLite files, you can mount them for read-only workspace queries without affecting Archer's own database. See [SQLite Data Source (Team Web App)](../user-guide/data-sources/sqlite.md#web).

## Common Day-2 Commands { #day2-operations }

Run all commands below in the directory containing `docker-compose.yml`:

| Task | Command |
| --- | --- |
| View live logs | `docker compose logs -f` |
| Check health | `curl -fsS http://127.0.0.1:17888/api/readyz` |
| Restart services | `docker compose restart` |
| Upgrade to a new version | Use the host upgrade command `archer server upgrade` with automatic backup and rollback. See [Upgrade with Docker](../upgrade/docker.md). |
| Stop services (keep data) | `docker compose down` (**Never add `-v`**) |

## Next Steps { #next-steps }

- Enable secure team access: [HTTPS & Reverse Proxy](https-and-proxy.md)
- Lock volumes and configure backups: [Data Security, Backup & Recovery](backup-and-recovery.md)
- Upgrade safely with automatic rollback: [Upgrade with Docker](../upgrade/docker.md)
- Sign in as admin and create accounts: [Sign In & Connect to Server](web.md)
