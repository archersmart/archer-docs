# 使用 Docker 升级 { #docker-upgrade }

对于使用 Docker Compose 部署的 Archer 团队服务端，管理员需要在 **Docker 宿主机** 上通过 `archer server upgrade`（底层调用 `scripts/container/upgrade.sh`）执行升级。该流程采用 7 步原子升级机制，包含预检、在线拉取与摘要校验、优雅排空运行中任务、升级前数据库与密钥快照、健康检查以及失败自动回滚。

如果你要升级个人电脑上的桌面客户端，见[升级桌面端](desktop.md)。

!!! note
    出于容器安全隔离考虑，默认 `docker-compose.yml` 不会向 `archer` 容器挂载 `/var/run/docker.sock`。所有服务端容器升级均需由管理员在 Docker 宿主机上手动触发。

!!! warning
    升级脚本会拒绝降级或同版本重复升级；若目标版本声明了最低可升级版本（`--min-upgradable-version`），需先升级到要求的中间版本。升级自动快照仅覆盖数据库、`storage_dek` 与 `.env`，不包含工作区目录中的大型项目文件或会话附件；大版本升级前建议先按[完整备份与恢复](../installation/backup-and-recovery.md#coordinated-backup)做一次全量备份。

## 支持范围与当前限制 { #scope }

### 已支持（宿主机执行）

- `ProductRelease` / `ServerUpgrade` 服务端升级资源与平台管理员（Platform Admin）权限校验
- 通过 `archer server upgrade` CLI 或直接运行 `scripts/container/upgrade.sh` 执行升级
- 线上服务不中断的前提下提前拉取目标镜像并校验 `sha256` digest
- 停止接收新 Agent 任务并等待运行中的任务自然结束（Drain）
- 升级前自动备份 SQLite 或 PostgreSQL 数据库，同时保存加密密钥 `storage_dek` 与 `.env`
- 原子更新 `.env`、重建 `archer` 容器并校验 `/health` 与 `/api/version`
- 重建或健康检查失败时自动恢复原镜像、数据库快照与配置

### 暂未支持

- `docker compose --profile upgrader` 一键升级 sidecar
- 在浏览器界面点击后自动操作 Docker 宿主机执行升级
- 无人值守自动升级

## 准备工作 { #prerequisites }

- **宿主机工具**：在运行 Archer 的 Docker 宿主机上操作，确认已安装 `docker`（含 Docker Compose v2）与 `curl`，并具备 `archer` CLI 或 [Archer 发布仓库](https://github.com/archersmart/release){ target="_blank" rel="noopener noreferrer" }中的 `scripts/container/upgrade.sh`。
- **目标版本信息**：从 [Archer 发布页](https://github.com/archersmart/release/releases){ target="_blank" rel="noopener noreferrer" }或[版本说明](../release-notes.md)获取目标 SemVer 版本号（例如 `0.3.0`）、镜像地址、镜像 `sha256` digest，以及是否存在最低可升级版本要求。
- **部署文件与磁盘空间**：确认部署目录（默认 `release/docker/`）下存在 `docker-compose.yml` 与 `.env`，且备份目录所在磁盘可用空间充足（默认要求至少 512 MiB；SQLite 模式下额外要求不小于数据库文件大小的两倍）。
- **数据库与密钥检查**：
    - 使用外部 PostgreSQL 时，确认宿主机已安装 `pg_dump` 与 `pg_restore`。
    - 未在 `.env` 中显式设置 `ARCHERSMART_STORAGE_DEK`、且使用 Docker 数据卷保存运行时数据时，若实际数据卷名为 `archer_archer-data`（默认 `COMPOSE_PROJECT_NAME=archer` 时的卷名），请先执行 `export ARCHER_DATA_VOLUME=archer_archer-data`（或通过 `--data-dir` 指定宿主机挂载目录），确保预检能读取到 `storage_dek`。
- **状态上报凭据（可选）**：如需同步上报升级进度到服务端 `ServerUpgrade` 资源或访问受鉴权的 Drain 接口，请准备平台管理员的 Bearer Token（通过 `--token` 或环境变量 `ARCHER_TOKEN` 传入）。

## 第 1 步：运行升级预检（Dry Run） { #dry-run }

正式升级前，先在部署目录运行 `--dry-run`。预检只核对版本号、升级路径、`storage_dek` 与备份目录剩余空间，不会停止容器或改动任何配置：

```sh
cd release/docker

archer server upgrade \
  --target-version 0.3.0 \
  --dry-run
```

看到 `Step 1/7 Preflight passed` 以及 `Dry run complete; no changes made.` 后，再继续执行正式升级。

## 第 2 步：执行服务端升级 { #run-upgrade }

确认预检通过后，传入目标版本号、镜像地址和校验 digest 执行升级：

```sh
cd release/docker

archer server upgrade \
  --target-version 0.3.0 \
  --image docker.io/archersmart/archer:0.3.0 \
  --digest sha256:YOUR_IMAGE_DIGEST \
  --compose-file ./docker-compose.yml \
  --env-file ./.env
```

- **同步上报 `ServerUpgrade` 状态（可选）**：如果已创建对应的 `ServerUpgrade` 记录，可追加 `--upgrade-name <资源名>`、`--api-url http://127.0.0.1:17888` 和 `--token "$ARCHER_TOKEN"`。
- **未安装 `archer` CLI 时**：可直接调用 [Archer 发布仓库](https://github.com/archersmart/release){ target="_blank" rel="noopener noreferrer" }同级的升级脚本，参数与 `archer server upgrade` 完全一致：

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
    `archer server upgrade` 会自动在当前目录及上级目录中查找 `scripts/container/upgrade.sh`（也支持 `/usr/local/share/archer/scripts/container/upgrade.sh`）。如果脚本放在其他位置，可通过 `--script /path/to/upgrade.sh` 或环境变量 `ARCHER_UPGRADE_SCRIPT` 指定。

## 升级的 7 个步骤与自动回滚 { #upgrade-flow }

升级命令按以下 7 步顺序执行：

1. **升级预检**：校验 `--target-version` 为合法 SemVer、拒绝降级或同版本升级、检查 `--min-upgradable-version`、确认 `storage_dek` 存在、识别数据库后端（PostgreSQL 或 SQLite）并检查备份目录剩余磁盘空间。
2. **在线拉取与摘要校验**：在现有 `archer` 容器继续提供服务的情况下拉取目标镜像，并校验镜像摘要与 `--digest` 一致。拉取或校验失败时直接中止，不影响现有服务。
3. **优雅排空并停止容器**：向 `/api/server/drain` 发起排空请求以阻止新 Agent 任务进入，等待运行中的任务完成（默认超时 120 秒），随后优雅停止 `archer` 容器。若超时仍有任务运行且未传 `--force`，脚本会取消排空并退出，保持原服务继续运行。
4. **生成升级前快照**：在 `<backup-root>/pre-<target-version>-<upgrade-id>/` 目录中保存 `.env.bak`、`storage_dek`、数据库快照（PostgreSQL 通过 `pg_dump -Fc` 导出 `archer.pgdump`；SQLite 复制 `archer.db` 及 `-wal` / `-shm`）以及 `snapshot.meta`。同一升级 ID 重试时会保留首次快照，不会覆盖。
5. **原子更新配置并重建容器**：原子更新 `.env` 中的 `ARCHER_VERSION` 与 `ARCHER_IMAGE`，然后执行 `docker compose up -d archer` 启动新版本容器。
6. **健康与版本校验**：在超时窗口（默认 90 秒）内轮询 `/health` 与 `/api/version`，验证新容器健康就绪且运行版本号等于 `--target-version`。
7. **提交完成或自动回滚**：
    - **校验通过**：输出完成日志并将 `ServerUpgrade` 状态标记为 `Complete`。
    - **重建失败、健康检查超时或版本不匹配**：自动停止新容器、从快照恢复数据库与 `storage_dek`、还原 `.env.bak`、重新启动旧版本容器并等待 `/health` 恢复，随后标记状态为 `RolledBack` 并以非零退出码结束。

## 常用参数参考 { #options }

| 参数 | 默认值 | 说明 |
| --- | --- | --- |
| `--target-version` | 无（必填） | 目标 SemVer 版本号，例如 `0.3.0`。 |
| `--image` | `docker.io/archersmart/archer:<target-version>` | 目标容器镜像地址。 |
| `--digest` | 空 | 期望的镜像摘要（`sha256:...`），强烈建议传入以校验镜像完整性。 |
| `--min-upgradable-version` | 空 | 最低允许直接升级的当前版本号；低于该版本时预检拒绝执行。 |
| `--compose-file` | `./docker-compose.yml` | Docker Compose 配置文件路径。 |
| `--env-file` | `./.env` | 环境变量文件路径，升级时会原子更新其中的 `ARCHER_VERSION` 和 `ARCHER_IMAGE`。 |
| `--data-dir` | 空（默认读取 Docker 数据卷） | 宿主机上的 Archer 数据目录路径（仅在宿主机目录挂载模式下使用）。 |
| `--backup-root` | `./backups` | 升级前快照的存放根目录。 |
| `--drain-timeout` | `120` | 等待运行中 Agent 任务结束的超时时间（秒）。 |
| `--health-timeout` | `90` | 新容器重建后等待 `/health` 和 `/api/version` 就绪的超时时间（秒）。 |
| `--min-free-kb` | `524288`（512 MiB） | 备份目录最小剩余磁盘空间要求（KiB）。 |
| `--force` | `false` | 超过 `--drain-timeout` 后仍有运行中任务时，强制继续停止容器并升级。 |
| `--dry-run` | `false` | 仅执行第 1 步预检，不做拉取、停服或文件修改。 |
| `--upgrade-name` | 空 | 关联的 `ServerUpgrade` 资源名称，用于回写各阶段状态。 |
| `--api-url` | `http://127.0.0.1:17888`（或 `ARCHER_API_URL`） | Archer 服务端 API 基地址。 |
| `--token` | 空（或 `ARCHER_TOKEN`） | 平台管理员 Bearer Token。 |
| `--script` | 自动查找（或 `ARCHER_UPGRADE_SCRIPT`） | 显式指定 `upgrade.sh` 脚本路径（仅 `archer server upgrade` CLI 参数）。 |

## 确认升级结果 { #verify }

命令行输出 `Step 7/7 Upgrade verified healthy on version <目标版本>; committing Complete` 且返回退出码 `0` 即表示升级成功。你可以再执行以下命令复核状态：

```sh
docker compose ps
curl -fsS http://127.0.0.1:17888/api/readyz
curl -fsS http://127.0.0.1:17888/api/version
```

随后登录团队网页版，确认历史会话、项目附件、已接入的数据源与模型连接均可正常使用。

## 常见异常与处理 { #troubleshooting }

| 现象或报错 | 原因与处理方法 |
| --- | --- |
| `could not locate scripts/container/upgrade.sh` | 未在默认目录找到升级脚本。传入 `--script /path/to/scripts/container/upgrade.sh` 或设置环境变量 `ARCHER_UPGRADE_SCRIPT`。 |
| `Missing storage_dek` | 预检未在环境变量或默认数据卷 `archer-data` 中找到 `storage_dek`。如果实际数据卷名为 `archer_archer-data`，请先执行 `export ARCHER_DATA_VOLUME=archer_archer-data`，或使用 `--data-dir` 指定宿主机目录。 |
| `Refusing downgrade or same-version upgrade` | 目标版本小于或等于当前运行版本。升级脚本不支持降级，请核对 `--target-version`。 |
| `Current version ... is below minUpgradableVersion` | 当前版本过低，不支持跨版本直升。请按[版本说明](../release-notes.md)先升级到要求的中间版本。 |
| `Drain timed out with N active runs remaining` | 仍有正在执行的 Agent 任务未结束。可等待任务完成后重试，或适当调大 `--drain-timeout`；仅在确认允许中断当前任务时再加 `--force`。 |
| 升级失败并自动回滚（`RolledBack`） | 原版本服务与数据已自动恢复。请运行 `docker compose logs --tail=200 archer` 排查新版本启动日志，并保留 `./backups/pre-<target-version>-<id>/` 目录便于后续分析。 |

## 下一步 { #next-steps }

- 在界面查看可用服务端版本、复制宿主机升级命令与历史升级记录：[设置 → 关于](../user-guide/settings/about.md#server-upgrade)
- 加固数据卷防误删锁与定时备份：[数据安全与备份恢复](../installation/backup-and-recovery.md)
- 更新个人电脑上的桌面客户端：[升级桌面端](desktop.md)
- 查看各版本变更记录：[版本说明](../release-notes.md)
