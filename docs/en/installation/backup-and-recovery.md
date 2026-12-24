# Data Security, Backup & Recovery { #backup-and-recovery }

This guide explains where Docker deployments store data, how to prevent accidental volume deletion, and how to back up and restore your database, files, and encryption key together.

## Where Data Lives and Whether Deleting Containers Loses It { #storage-boundaries }

Think of Archer's persistent storage as two separate drawers:

| Storage | Default volume name | Contents |
| --- | --- | --- |
| Database volume | `archer_postgres-data` | Accounts, workspaces, permissions, configured models, encrypted API keys, data sources, Wiki catalogs, automation tasks, and audit logs. |
| File volume | `archer_archer-data` | Complete chat history, uploaded attachments, original Wiki files, project files, project memory, and the encryption key file (`storage_dek`). |

### Does removing containers delete my data?

- **Routine upgrades, restarts, and `docker compose down`**: These actions stop or replace only the application containers. **Both data volumes stay intact**, and running `docker compose up -d` resumes normal operation. For server upgrades, use [Upgrade with Docker](../upgrade/docker.md) for pre-upgrade snapshots and automatic rollback.
- **Running `docker compose down -v`**: The `-v` flag deletes unlocked volumes and **destroys your data**. Lock your volumes with the steps below so even an accidental `-v` leaves your data untouched.

!!! note
    If you upgraded from an earlier SQLite-based Docker deployment, current Docker deployments use PostgreSQL only. Any leftover `archer.db` inside the volume is ignored and never deleted automatically. Archer logs a reminder on startup.

## Protect Volumes from Accidental Deletion (Strongly Recommended) { #volume-protection }

In `.env.example`, `COMPOSE_PROJECT_NAME=archer` is enabled by default, while `ARCHER_DATA_VOLUME_EXTERNAL=true` and `ARCHER_POSTGRES_VOLUME_EXTERNAL=true` remain commented out.

If you enable those flags before the volumes exist, the first `docker compose up -d` fails because Docker cannot find the external volumes. Create the volumes first, then lock them.

### Existing servers: lock in 3 steps

1. List both volumes and note their exact names:

```sh
docker volume ls | grep -E 'archer-data|postgres-data'
```

2. Open `.env` and uncomment these lines (match the exact volume names from step 1):

```dotenv
COMPOSE_PROJECT_NAME=archer
ARCHER_DATA_VOLUME=archer_archer-data
ARCHER_DATA_VOLUME_EXTERNAL=true
ARCHER_POSTGRES_VOLUME=archer_postgres-data
ARCHER_POSTGRES_VOLUME_EXTERNAL=true
```

3. Validate the Compose config. No errors means volume protection is active:

```sh
docker compose config | grep -A3 -E 'archer-data:|postgres-data:'
```

### Fresh servers: lock before first startup

Create both empty volumes manually:

```sh
docker volume create archer_archer-data
docker volume create archer_postgres-data
```

Uncomment both `*_EXTERNAL=true` lines in `.env`, then run `docker compose up -d`. Once locked, even an accidental `docker compose down -v` keeps both volumes intact.

## Back Up the Encryption Key Separately { #key-escrow }

Sensitive credentials such as model API keys are encrypted with `storage_dek` before being saved to the database. **If you lose `storage_dek`, you cannot decrypt those credentials even with a complete database backup.**

Encrypt `storage_dek` and `.env` (plus any private root CA key used for internal HTTPS) with a strong passphrase, and **store the archive off the server** (for example in a password manager or offline backup drive). Keep it separate from regular data backups:

```sh
mkdir -p /tmp/archer-key-export && chmod 700 /tmp/archer-key-export
docker compose exec -T archer cat /home/archer/.archersmart/storage_dek > /tmp/archer-key-export/storage_dek
cp .env /tmp/archer-key-export/.env
tar -C /tmp/archer-key-export -czf - . \
  | openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -salt -out archer-secrets.tar.gz.enc
rm -rf /tmp/archer-key-export
chmod 600 archer-secrets.tar.gz.enc
```

Verify that your passphrase unlocks the archive (this lists contents only and writes no plaintext files):

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -in archer-secrets.tar.gz.enc | tar -tzf -
```

## Coordinated Full Backup and Recovery { #coordinated-backup }

Always treat the **database, file volume, and encryption key** as one coordinated set. Pause the `archer` container briefly during backup so both stores reflect the exact same point in time.

### Back up data (bundled database)

```sh
BACKUP_DIR="/var/backups/archer/$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$BACKUP_DIR"

# 1. Stop Archer writes (keep PostgreSQL running for export)
docker compose stop archer

# 2. Back up the database
docker compose exec -T postgres pg_dump -U "${ARCHER_DB_USER:-archer}" -Fc "${ARCHER_DB_NAME:-archer}" \
  > "$BACKUP_DIR/archer-pg.dump"

# 3. Back up the file volume (preserve permissions)
docker run --rm --user 0 \
  -v archer_archer-data:/src:ro \
  -v "$BACKUP_DIR":/out \
  alpine:latest sh -c 'tar -C /src -czf /out/archer-data.tar.gz .'

# 4. Resume Archer
docker compose start archer
```

If you use an external managed database, stop `archer`, take a cloud snapshot or run `pg_dump`, and archive the file volume using step 3.

!!! tip
    Automate daily backups and sync them to another host or object storage. Periodically run a restore drill on a test server to verify that your backups work.

### Restore to a new server

```sh
# 1. Place the deployment files and .env on the new server and create empty volumes
docker compose up -d --no-start

# 2. Restore the file volume
docker run --rm --user 0 \
  -v archer_archer-data:/dst \
  -v /path/to/backup:/in:ro \
  alpine:latest sh -c 'tar -C /dst -xzpf /in/archer-data.tar.gz'

# 3. Start PostgreSQL and restore the database dump
docker compose up -d postgres
docker compose exec -T postgres pg_restore --clean --if-exists --no-owner --no-privileges \
  -U "${ARCHER_DB_USER:-archer}" -d "${ARCHER_DB_NAME:-archer}" < /path/to/backup/archer-pg.dump

# 4. Start Archer and verify readiness
docker compose up -d archer
curl -fsS http://127.0.0.1:17888/api/readyz
```

After startup, sign in to the web app, open a past session, download an attachment, and test a model connection to confirm recovery succeeded.

## Recovery After Unexpected Power Loss { #crash-recovery }

After a sudden power loss or forced reboot, routine chat usually recovers on its own. However, if logs show `paused due to previous ownership` or proxy credential APIs return `503`, a stale ownership lock remains from the crash. Clear it in 3 steps:

1. Stop every Archer instance connected to that database:

```sh
docker compose stop archer
```

2. Remove the stale ownership record:

```sh
docker compose exec -T postgres psql -U "${ARCHER_DB_USER:-archer}" -d "${ARCHER_DB_NAME:-archer}" \
  -c "DELETE FROM archer_proxy_credential_owner;"
```

3. Start Archer and verify readiness:

```sh
docker compose start archer
curl -fsS http://127.0.0.1:17888/api/readyz
```
