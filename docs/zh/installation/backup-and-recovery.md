# 数据安全与备份恢复 { #backup-and-recovery }

本页帮你搞清楚 Docker 部署的数据都存在哪里、怎样防止误删数据，以及怎么把数据库、文件和加密密钥完整备份和恢复。

## 数据存在哪里？删容器会丢吗？ { #storage-boundaries }

默认部署使用数据库卷和文件卷。如果启用了内置 Caddy，还要保护证书卷。

| 用途 | 默认数据卷名 | 里面放了什么 |
| --- | --- | --- |
| 数据库卷 | `archer_postgres-data` | 账号、工作区、权限、配置好的模型与加密后的 API Key、数据源、Wiki 目录、定时任务和审计日志。 |
| 文件卷 | `archer_archer-data` | 完整聊天记录、上传的附件、Wiki 原始文件、项目里的文件、项目记忆，以及用来加解密敏感信息的密钥文件（`storage_dek`）。 |
| 证书卷（内置 Caddy） | `archer_caddy-data` | 内部 CA 及其私钥（`internal`）或自动签发的证书和密钥（`acme`）。使用 `custom` 时，请单独备份挂载的证书和私钥。 |

### 删除容器后，数据还在吗？

- **日常升级、重启、执行 `docker compose down`**：只是把程序容器停掉或换新，**命名卷中的数据仍然保留**，重新 `up -d` 就一切如常。服务端升级推荐使用带升级前快照与自动回滚的[使用 Docker 升级](../upgrade/docker.md)流程。
- **不要运行 `docker compose down -v`**。该命令会删除 Compose 管理的命名卷。标记为外部的卷会保留。

!!! note
    如果你是从早期 SQLite 版 Docker 部署升级而来：新版 Docker 部署默认只使用 PostgreSQL。旧卷里残留的 `archer.db` 不会被读取，也不会被自动删除，启动时只会给一条提醒。

## 防止误删数据（强烈推荐） { #volume-protection }

以下示例使用默认项目名 `archer`。只为实际使用的卷设置 `*_EXTERNAL=true`。使用外部数据库时跳过 PostgreSQL 卷。未启用内置 Caddy 时跳过证书卷。

先创建卷，再将其标记为外部卷。否则 Compose 启动时找不到对应的卷。外部卷仍需备份。下方的数据库和文件备份命令不包含 `caddy-data`。要保留内部 CA，请另行安全备份并恢复该卷。

### 已经启动过的服务器：3 步上锁

1. 列出实际使用的卷，记下准确的卷名。

```sh
docker volume ls
```

2. 打开 `.env`，取消下面几行的注释（确保卷名和上面查到的一致）：

```dotenv
COMPOSE_PROJECT_NAME=archer
ARCHER_DATA_VOLUME=archer_archer-data
ARCHER_DATA_VOLUME_EXTERNAL=true
ARCHER_POSTGRES_VOLUME=archer_postgres-data
ARCHER_POSTGRES_VOLUME_EXTERNAL=true
# 如果启用了内置 Caddy HTTPS，建议同时锁定证书卷，避免重建后丢失私有根 CA
ARCHER_CADDY_DATA_VOLUME=archer_caddy-data
ARCHER_CADDY_DATA_VOLUME_EXTERNAL=true
```

3. 检查生成的配置。确认每个需保护的卷都显示正确的 `name` 和 `external: true`。

```sh
docker compose config | grep -A3 -E '^  (archer-data|postgres-data|caddy-data):'
```

### 全新服务器：启动前直接上锁

按部署方式创建所需的空卷。

```sh
docker volume create archer_archer-data
docker volume create archer_postgres-data
docker volume create archer_caddy-data
```

在 `.env` 中为已创建的卷设置对应的 `*_EXTERNAL=true`。按上面的步骤核对卷名和外部卷标记，再运行 `docker compose up -d`。

## 单独备份加密密钥（丢了就解不开） { #key-escrow }

你在设置里填过的大模型 API Key 等敏感凭据，都是用一把加密密钥（`storage_dek`）加密后再存进数据库的。**如果这把密钥丢了，就算数据库备份完好无损，这些凭据也解不开。**

请把 `storage_dek` 和 `.env`（如果用了自建 HTTPS 证书，也把根证书私钥一起放进去）用强口令加密打包，**单独存到服务器以外的地方**（比如密码管理器或离线备份盘），不要和普通数据备份混放在同一台机器上：

```sh
mkdir -p /tmp/archer-key-export && chmod 700 /tmp/archer-key-export
docker compose exec -T archer cat /home/archer/.archersmart/storage_dek > /tmp/archer-key-export/storage_dek
cp .env /tmp/archer-key-export/.env
tar -C /tmp/archer-key-export -czf - . \
  | openssl enc -aes-256-cbc -pbkdf2 -iter 600000 -salt -out archer-secrets.tar.gz.enc
rm -rf /tmp/archer-key-export
chmod 600 archer-secrets.tar.gz.enc
```

打包完顺手试一下能否用口令正常解开（只看清单，不把明文解压出来）：

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 600000 -in archer-secrets.tar.gz.enc | tar -tzf -
```

## 完整备份与恢复 { #coordinated-backup }

记住一个原则：**数据库 + 文件卷 + 加密密钥**要作为一套完整数据一起备份。备份前先暂停 Archer 几秒钟，保证两边的数据停在同一个时间点，恢复时才不会对不上。

### 备份数据（默认自带数据库）

```sh
BACKUP_DIR="/var/backups/archer/$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "$BACKUP_DIR"

# 1. 暂停 Archer 写入（数据库保持运行以便导出）
docker compose stop archer

# 2. 备份数据库
docker compose exec -T postgres pg_dump -U "${ARCHER_DB_USER:-archer}" -Fc "${ARCHER_DB_NAME:-archer}" \
  > "$BACKUP_DIR/archer-pg.dump"

# 3. 备份文件卷（保留原有权限）
docker run --rm --user 0 \
  -v archer_archer-data:/src:ro \
  -v "$BACKUP_DIR":/out \
  alpine:latest sh -c 'tar -C /src -czf /out/archer-data.tar.gz .'

# 4. 恢复运行
docker compose start archer
```

如果你接的是外部云数据库，暂停 `archer` 后直接用云平台快照或 `pg_dump` 备份数据库，再按第 3 步打包文件卷即可。

!!! tip
    建议用定时任务每天自动备份并同步到另一台机器或对象存储，每隔一段时间在测试机上跑一次恢复演练，确认备份真的能用。

### 恢复到新服务器

```sh
# 1. 在新服务器放好部署文件和对应的 .env，先初始化空数据卷
docker compose up -d --no-start

# 2. 恢复文件卷
docker run --rm --user 0 \
  -v archer_archer-data:/dst \
  -v /path/to/backup:/in:ro \
  alpine:latest sh -c 'tar -C /dst -xzpf /in/archer-data.tar.gz'

# 3. 启动数据库并导入备份
docker compose up -d postgres
docker compose exec -T postgres pg_restore --clean --if-exists --no-owner --no-privileges \
  -U "${ARCHER_DB_USER:-archer}" -d "${ARCHER_DB_NAME:-archer}" < /path/to/backup/archer-pg.dump

# 4. 启动 Archer 并检查是否就绪
docker compose up -d archer
curl -fsS http://127.0.0.1:17888/api/readyz
```

启动后登录网页版，随便点开一条以前的聊天记录、下载一个附件、测试一次模型连接，确认全部正常就说明恢复成功。

## 服务器意外断电后的恢复 { #crash-recovery }

如果服务器突然断电或被强行重启，Archer 再次启动后日常聊天通常不受影响，但如果你在日志里看到 `paused due to previous ownership`，或遇到代理凭据相关接口返回 `503`，说明上次异常关机留下了旧的占用记录。按下面 3 步清掉即可恢复：

1. 先停掉所有连着这个数据库的 Archer：

```sh
docker compose stop archer
```

2. 清理残留的占用记录：

```sh
docker compose exec -T postgres psql -U "${ARCHER_DB_USER:-archer}" -d "${ARCHER_DB_NAME:-archer}" \
  -c "DELETE FROM archer_proxy_credential_owner;"
```

3. 重新启动并确认恢复正常：

```sh
docker compose start archer
curl -fsS http://127.0.0.1:17888/api/readyz
```
