# Upgrade with Docker { #docker-upgrade }

For team servers deployed with Docker Compose, administrators run `archer server upgrade` on the **Docker host** (which invokes `scripts/container/upgrade.sh`). This workflow runs a 7-step atomic upgrade with preflight checks, live image pull and digest verification, graceful task draining, pre-upgrade database and key snapshots, health verification, and automatic rollback on failure.

To upgrade the desktop client on your personal computer, see [Upgrade Desktop App](desktop.md).

!!! note
    For container isolation, the default `docker-compose.yml` does not mount `/var/run/docker.sock` into the `archer` container. Administrators must trigger all server container upgrades manually on the Docker host.

!!! warning
    The upgrade script blocks downgrades and same-version re-runs. If the target release sets a minimum upgradable version (`--min-upgradable-version`), upgrade to the required intermediate version first. Automatic snapshots back up only the database, `storage_dek`, and `.env`. They do not cover large project files or session attachments in workspace directories. Before major version upgrades, complete a [Coordinated Full Backup](../installation/backup-and-recovery.md#coordinated-backup).

## Supported Scope and Current Limitations { #scope }

### Supported (Host Execution)

- `ProductRelease` / `ServerUpgrade` server upgrade resources with Platform Admin permission checks
- Running upgrades via the `archer server upgrade` CLI or directly via `scripts/container/upgrade.sh`
- Pulling the target image and verifying its `sha256` digest while the current service stays online
- Blocking new Agent runs and draining active runs gracefully before shutdown
- Backing up SQLite or PostgreSQL automatically before upgrade, together with `storage_dek` and `.env`
- Atomically updating `.env`, recreating the `archer` container, and verifying `/health` and `/api/version`
- Automatically restoring the previous image, database snapshot, and configuration if recreation or health checks fail

### Not Yet Supported

- One-click `docker compose --profile upgrader` sidecar
- Triggering Docker host upgrades directly from the web UI
- Unattended automatic upgrades

## Prerequisites { #prerequisites }

- **Host tools**: Work on the Docker host running Archer. Confirm that `docker` (with Docker Compose v2) and `curl` are installed, and that you have either the `archer` CLI or `scripts/container/upgrade.sh` from the [Archer release repository](https://github.com/archersmart/release){ target="_blank" rel="noopener noreferrer" }.
- **Target release metadata**: Get the target SemVer version (for example `0.3.0`), container image reference, image `sha256` digest, and any minimum upgradable version from the [Archer Releases page](https://github.com/archersmart/release/releases){ target="_blank" rel="noopener noreferrer" } or [Release Notes](../release-notes.md).
- **Deployment files and disk space**: Confirm `docker-compose.yml` and `.env` exist in the deployment directory (default `release/docker/`). Ensure sufficient free space on the backup disk (default at least 512 MiB, and at least twice the database size in SQLite mode).
- **Database and encryption key checks**:
    - For external PostgreSQL, make sure `pg_dump` and `pg_restore` are installed on the host.
    - If `ARCHERSMART_STORAGE_DEK` is not set in `.env` and runtime data lives in a Docker volume named `archer_archer-data` (the default when `COMPOSE_PROJECT_NAME=archer`), run `export ARCHER_DATA_VOLUME=archer_archer-data` first (or pass `--data-dir` for bind-mounted host directories) so preflight can read `storage_dek`.
- **Status reporting credentials (optional)**: To report upgrade progress to a `ServerUpgrade` resource or call an authenticated drain endpoint, prepare a Platform Admin Bearer Token (passed via `--token` or `ARCHER_TOKEN`).

## Step 1: Run Upgrade Preflight (Dry Run) { #dry-run }

Before upgrading, run `--dry-run` in the deployment directory. Preflight checks the version, upgrade path, `storage_dek`, and free backup disk space without stopping containers or changing files:

```sh
cd release/docker

archer server upgrade \
  --target-version 0.3.0 \
  --dry-run
```

Confirm the output shows `Step 1/7 Preflight passed` and `Dry run complete; no changes made.` before starting the actual upgrade.

## Step 2: Run the Server Upgrade { #run-upgrade }

After preflight passes, run the upgrade with the target version, image reference, and verification digest:

```sh
cd release/docker

archer server upgrade \
  --target-version 0.3.0 \
  --image docker.io/archersmart/archer:0.3.0 \
  --digest sha256:YOUR_IMAGE_DIGEST \
  --compose-file ./docker-compose.yml \
  --env-file ./.env
```

- **Report `ServerUpgrade` status (optional)**: If you created a `ServerUpgrade` record, add `--upgrade-name <resource-name>`, `--api-url http://127.0.0.1:17888`, and `--token "$ARCHER_TOKEN"`.
- **Without the `archer` CLI**: Run the upgrade script directly from the [Archer release repository](https://github.com/archersmart/release){ target="_blank" rel="noopener noreferrer" } with identical flags:

```sh
cd release/docker

bash ../scripts/container/upgrade.sh \
  --target-version 0.3.0 \
  --image docker.io/archersmart/archer:0.3.0 \
  --digest sha256:YOUR_IMAGE_DIGEST \
  --compose-file ./docker-compose.yml \
  --env-file ./.env
```

!!! tip
    `archer server upgrade` searches the current directory, parent directories, and `/usr/local/share/archer/scripts/container/upgrade.sh` automatically for `scripts/container/upgrade.sh`. If the script sits elsewhere, specify it with `--script /path/to/upgrade.sh` or the `ARCHER_UPGRADE_SCRIPT` environment variable.

## 7-Step Upgrade Flow and Automatic Rollback { #upgrade-flow }

The upgrade command runs these 7 steps in order:

1. **Preflight**: Validates `--target-version` as valid SemVer, rejects downgrades and same-version upgrades, checks `--min-upgradable-version`, verifies `storage_dek`, detects the database backend (PostgreSQL or SQLite), and checks free backup disk space.
2. **Online pull and digest check**: Pulls the target image while the current `archer` container stays online and verifies its digest against `--digest`. Any pull or digest mismatch aborts immediately without affecting service.
3. **Graceful drain and stop**: Calls `/api/server/drain` to block new Agent runs, waits for active runs to finish (default 120 seconds), and stops the `archer` container cleanly. If runs are still active at timeout and `--force` is not set, the script cancels the drain and exits while keeping the current version online.
4. **Pre-upgrade snapshot**: Saves `.env.bak`, `storage_dek`, a database snapshot (`archer.pgdump` via `pg_dump -Fc` for PostgreSQL, or `archer.db` plus `-wal` and `-shm` for SQLite), and `snapshot.meta` under `<backup-root>/pre-<target-version>-<upgrade-id>/`. Retrying with the same upgrade ID keeps the original snapshot and never overwrites it.
5. **Atomic config update and recreate**: Atomically updates `ARCHER_VERSION` and `ARCHER_IMAGE` in `.env`, then runs `docker compose up -d archer` to launch the new container.
6. **Health and version check**: Polls `/health` and `/api/version` within the timeout window (default 90 seconds) to confirm the container is healthy and running `--target-version`.
7. **Commit or automatic rollback**:
    - **Verification passed**: Prints the completion message and marks `ServerUpgrade` as `Complete`.
    - **Recreate failed, health check timed out, or version mismatch**: Stops the new container, restores the database and `storage_dek` from the snapshot, restores `.env.bak`, restarts the previous container, waits for `/health`, marks the upgrade `RolledBack`, and exits with a non-zero code.

## Common Options Reference { #options }

| Flag | Default | Description |
| --- | --- | --- |
| `--target-version` | None (required) | Target SemVer version, such as `0.3.0`. |
| `--image` | `docker.io/archersmart/archer:<target-version>` | Target container image reference. |
| `--digest` | Empty | Expected image digest (`sha256:...`). Strongly recommended to verify image integrity. |
| `--min-upgradable-version` | Empty | Minimum current version allowed to upgrade directly. Preflight rejects older versions. |
| `--compose-file` | `./docker-compose.yml` | Path to the Docker Compose file. |
| `--env-file` | `./.env` | Path to the `.env` file. Updated atomically with `ARCHER_VERSION` and `ARCHER_IMAGE`. |
| `--data-dir` | Empty (reads Docker volume by default) | Host path to the Archer data directory (use only for bind-mounted host directories). |
| `--backup-root` | `./backups` | Root directory for pre-upgrade snapshots. |
| `--drain-timeout` | `120` | Seconds to wait for running Agent tasks to finish. |
| `--health-timeout` | `90` | Seconds to wait for `/health` and `/api/version` after recreating the container. |
| `--min-free-kb` | `524288` (512 MiB) | Minimum required free space in KiB on the backup disk. |
| `--force` | `false` | Force container stop and upgrade even if tasks remain active after `--drain-timeout`. |
| `--dry-run` | `false` | Run Step 1 preflight only without pulling images, stopping services, or modifying files. |
| `--upgrade-name` | Empty | Associated `ServerUpgrade` resource name for stage status reporting. |
| `--api-url` | `http://127.0.0.1:17888` (or `ARCHER_API_URL`) | Base URL of the Archer server API. |
| `--token` | Empty (or `ARCHER_TOKEN`) | Platform Admin Bearer Token. |
| `--script` | Auto-detected (or `ARCHER_UPGRADE_SCRIPT`) | Explicit path to `upgrade.sh` (`archer server upgrade` CLI only). |

## Verify the Upgrade { #verify }

The upgrade succeeds when the CLI prints `Step 7/7 Upgrade verified healthy on version <target-version>; committing Complete` and exits with code `0`. You can double-check the deployment status:

```sh
docker compose ps
curl -fsS http://127.0.0.1:17888/api/readyz
curl -fsS http://127.0.0.1:17888/api/version
```

Sign in to the team web app and verify that historical sessions, project attachments, connected data sources, and model connections all work normally.

## Common Errors and Fixes { #troubleshooting }

| Symptom or error | Cause and resolution |
| --- | --- |
| `could not locate scripts/container/upgrade.sh` | The upgrade script was not found in default paths. Pass `--script /path/to/scripts/container/upgrade.sh` or set `ARCHER_UPGRADE_SCRIPT`. |
| `Missing storage_dek` | Preflight could not find `storage_dek` in `.env` or the default `archer-data` volume. If your volume is `archer_archer-data`, run `export ARCHER_DATA_VOLUME=archer_archer-data` first, or pass `--data-dir` for a host bind mount. |
| `Refusing downgrade or same-version upgrade` | The target version is older than or equal to the running version. Downgrades are unsupported. Check `--target-version`. |
| `Current version ... is below minUpgradableVersion` | The running version is too old for a direct jump. Check [Release Notes](../release-notes.md) and upgrade to the required intermediate version first. |
| `Drain timed out with N active runs remaining` | Agent tasks are still running. Wait for them to finish and retry, or increase `--drain-timeout`. Pass `--force` only if interrupting active tasks is acceptable. |
| Upgrade failed and rolled back (`RolledBack`) | The previous version and data were restored automatically. Run `docker compose logs --tail=200 archer` to inspect startup logs, and keep `./backups/pre-<target-version>-<id>/` for investigation. |

## Next Steps { #next-steps }

- View available server releases, copy host upgrade commands, and review upgrade history in the UI: [Settings → About](../user-guide/settings/about.md#server-upgrade)
- Lock data volumes and automate backups: [Data Security, Backup & Recovery](../installation/backup-and-recovery.md)
- Update the desktop app on personal computers: [Upgrade Desktop App](desktop.md)
- Review release history: [Release Notes](../release-notes.md)
