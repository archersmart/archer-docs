# 使用 Docker 安装 { #docker-install }

按本页步骤，几分钟就能在 Linux 服务器上搭好团队版 Archer。默认配置自带数据库，不需要提前装其他软件。

## 开始之前 { #prerequisites }

1. 确认服务器满足[Docker 安装要求](requirements.md#docker-requirements)（Linux + Docker + Docker Compose v2）。
2. 从 [Archer 发布仓库](https://github.com/archersmart/release){ target="_blank" rel="noopener noreferrer" } 获取 `docker/` 部署配置。如果服务器能直接用 Git，拉取仓库后进入该目录（离线服务器可先在有网环境克隆并打包拷贝到服务器，例如 `/srv/archer/release/`）：

```sh
git clone https://github.com/archersmart/release.git
cd release/docker
```

!!! note "先检查部署文件"
    本文的内置 HTTPS 步骤适用于同时包含 `Caddyfile.internal`、`Caddyfile.acme` 和 `Caddyfile.custom` 的部署包。请确认 `.env.example` 也包含 `ARCHER_TLS_MODE`。如果只有 `Caddyfile.example`，请沿用该版本的配置，或先获取配套的新版部署文件。

## 方式一：默认一键部署（自带数据库，推荐） { #bundled-postgres }

这套方式会自动启动 Archer 和配套的 PostgreSQL 数据库，只需 4 步。

### 第 1 步：设置一个数据库密码

复制配置模板，然后生成一串随机密码：

```sh
cp .env.example .env
openssl rand -hex 24
```

打开 `.env` 文件，把刚才生成的密码填到 `ARCHER_DB_PASSWORD=` 后面：

```dotenv
# 固定项目名，以后移动部署文件夹也不会丢数据
COMPOSE_PROJECT_NAME=archer

# 默认启用内置 Caddy HTTPS（如果服务器已有 Nginx 占用 80/443，改为 docker-compose.yml）
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml

# 必填：把上面生成的随机密码粘贴到这里（留空无法启动）
ARCHER_DB_PASSWORD=YOUR_GENERATED_PASSWORD

# 对外访问的域名或服务器 IP（仅本机体验保持 localhost；团队访问填实际 IP 或域名）
ARCHER_TLS_MODE=internal
ARCHER_TLS_HOST=localhost
```

密码里可以包含任意字母、数字或特殊符号，系统会自动处理。

### 第 2 步：启动服务

```sh
docker compose up -d
```

### 第 3 步：确认已经启动成功

等大约 20 秒，检查状态：

```sh
docker compose ps
curl -fsS http://127.0.0.1:17888/api/readyz
```

看到 `postgres` 和 `archer` 为 `healthy`、`caddy` 为 `running`，且第二条命令返回 `ok`，就说明服务已准备就绪。

### 第 4 步：拿初始密码并登录

首次启动会自动创建一个管理员账号 `admin`，初始密码可以在启动日志里看到。如果没看到日志，在 `docker-compose.yml` 所在目录运行：

```sh
docker compose exec archer docker-entrypoint.sh agentd bootstrap-password
```

拿到初始密码后，打开 `https://<你的 ARCHER_TLS_HOST>/`（例如本机 `https://localhost/`），按[登录与连接服务器](web.md)登录 `admin` 并立刻改成自己的新密码。

!!! note
    默认使用内置自签 HTTPS（`ARCHER_TLS_MODE=internal`），首次在浏览器打开会有自签证书提示。导出一次根证书安装到设备即可消除警告（也可切换为公网自动证书或企业已有证书），详见[HTTPS 与反向代理](https-and-proxy.md#caddy-tls)。

## 方式二：接入公司已有的 PostgreSQL { #external-postgres }

如果公司已有云数据库（RDS 等）或独立 PostgreSQL 16+，可以不启本地数据库，直接连已有库：

1. 在已有数据库里建好专用库和账号（需要建表和读写权限）。
2. 复制配置模板并填入数据库连接地址：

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

3. 启动并确认返回 `ok`：

```sh
docker compose up -d
curl -fsS http://127.0.0.1:17888/api/readyz
```

??? note "需要校验企业私有数据库证书？"
    如果数据库要求 `sslmode=verify-full` 并使用内部 CA 证书，在同目录新建一个 `docker-compose.pg-tls.yml` 把证书挂进容器：

    ```yaml
    services:
      archer:
        volumes:
          - ./ca.crt:/etc/archer/ca.crt:ro
    ```

    将连接地址中的 `?sslmode=require` 替换为 `?sslmode=verify-full&sslrootcert=/etc/archer/ca.crt`。在 `.env` 中更新 `COMPOSE_FILE`，保留内置 HTTPS 和数据库证书挂载。

    ```dotenv
    COMPOSE_FILE=docker-compose.external-db.yml:docker-compose.tls.yml:docker-compose.pg-tls.yml
    ```

    ```sh
    docker compose up -d
    ```

## 常用配置项说明 { #env-reference }

日常部署通常只需要关注下面几个常用项（完整说明见 `.env.example`）：

| 配置项 | 什么时候要改 | 说明 |
| --- | --- | --- |
| `ARCHER_DB_PASSWORD` | 默认部署必填 | 自带数据库的密码，留空时无法启动。 |
| `ARCHERSMART_DATABASE_URL` | 外接数据库必填 | 已有 PostgreSQL 16+ 的连接地址。 |
| `COMPOSE_PROJECT_NAME` | 多套部署时修改 | 默认固定为 `archer`，防止以后移动部署目录时找不到旧数据。 |
| `COMPOSE_FILE` | 切换数据库或关闭内置 Caddy 时 | 默认 `docker-compose.yml:docker-compose.tls.yml`（开箱带 HTTPS）；已有公司 Nginx 时改为 `docker-compose.yml`。 |
| `ARCHER_TLS_MODE` / `ARCHER_TLS_HOST` | 开启内置 HTTPS 时 | 默认 `internal` 与 `localhost`；支持 `internal`（内网自签）、`acme`（公网自动证书）、`custom`（自有证书）。详见[HTTPS 与反向代理](https-and-proxy.md#caddy-tls)。 |
| `ARCHER_PORT` | 更换内部端口或开放内网时 | 默认 `127.0.0.1:17888`（只允许本机连）。改端口时建议把前面的地址一起写上。 |
| `ARCHERSMART_TRUSTED_HTTP_HOSTS` | 使用外置代理或多域名时 | 内置 Caddy 模式自动按 `ARCHER_TLS_HOST` 推导；外置反代时填浏览器访问的域名或 IP。详见[HTTPS 与反向代理](https-and-proxy.md#trusted-hosts)。 |
| `ARCHER_VERSION` | 指定或升级版本时 | 默认 `latest`，可改为具体版本号。 |
| `ARCHER_DATA_VOLUME_EXTERNAL` / `ARCHER_POSTGRES_VOLUME_EXTERNAL` | 生产环境防误删时 | 首次建好卷后再打开为 `true`，可防止误删数据，见[防止误删数据](backup-and-recovery.md#volume-protection)。 |

??? note "更多高级配置（通常保持默认即可）"
    | 配置项 | 默认值 | 说明 |
    | --- | --- | --- |
    | `ARCHER_DB_USER` / `ARCHER_DB_NAME` | `archer` / `archer` | 自带数据库的用户名和库名。 |
    | `ARCHER_POSTGRES_IMAGE` | `postgres:16` | 自带数据库镜像地址。 |
    | `ARCHER_IMAGE` | `archersmart/archer:latest` | 完整镜像地址，适合私有镜像仓库。 |
    | `ARCHERSMART_STORAGE_DEK` | 首次启动自动生成 | 用于加密 API Key 等敏感信息的 32 字节 Base64 密钥；留空会自动生成并保存。 |
    | `ARCHERSMART_DB_MAX_OPEN_CONNS` / `ARCHERSMART_DB_MAX_IDLE_CONNS` | `25` / `10` | 数据库连接池上限与空闲连接数。 |
    | `ARCHERSMART_DB_CONN_MAX_LIFETIME` / `ARCHERSMART_DB_CONNECT_TIMEOUT` | `5m` / `30s` | 数据库连接存活时间与启动重试超时。 |
    | `LLM_PROVIDER` / `LLM_API_KEY` / `LLM_BASE_URL` / `LLM_MODEL` | 空 | 启动默认模型配置；不填也可以登录后在「设置 → 模型服务商」界面配置。 |

## 服务器连不上外网（离线导入镜像） { #offline-images }

如果服务器无法直接拉取 Docker Hub 镜像，可以在一台能联网的电脑上打包好再传过去：

1. 在有网的电脑上拉取对应架构的镜像并打包（以常见 `linux/amd64` 服务器为例）：

```sh
docker pull --platform linux/amd64 archersmart/archer:latest
docker pull --platform linux/amd64 postgres:16
# 默认启用内置 Caddy HTTPS，请一并带上 caddy 镜像
docker pull --platform linux/amd64 caddy:2-alpine

docker save archersmart/archer:latest postgres:16 caddy:2-alpine | gzip > archer-images.tar.gz
```

2. 把 `archer-images.tar.gz` 传到服务器并导入：

```sh
gunzip -c archer-images.tar.gz | docker load
```

3. 回到部署目录正常执行 `docker compose up -d` 即可。

## 挂接只读 SQLite 业务数据文件 { #sqlite-datasource }

如果你的业务数据本身是设备导出的 SQLite 文件，可以单独挂载给工作区只读查询，不会影响 Archer 自己的数据库。步骤见[SQLite 数据源（团队网页版）](../user-guide/data-sources/sqlite.md#web)。

## 常用日常命令 { #day2-operations }

都在 `docker-compose.yml` 所在目录执行：

| 想做什么 | 执行命令 |
| --- | --- |
| 看运行日志 | `docker compose logs -f` |
| 检查是否正常 | `curl -fsS http://127.0.0.1:17888/api/readyz` |
| 重启服务 | `docker compose restart` |
| 升级到新版本 | 推荐使用带自动备份与回滚的宿主机升级命令 `archer server upgrade`，详见[使用 Docker 升级](../upgrade/docker.md) |
| 停止服务（保留数据） | `docker compose down`（**千万不要加 `-v`**） |

## 下一步 { #next-steps }

- 让团队安全访问：[HTTPS 与反向代理](https-and-proxy.md)
- 给数据上锁并做好备份：[数据安全与备份恢复](backup-and-recovery.md)
- 后续版本升级与自动回滚：[使用 Docker 升级](../upgrade/docker.md)
- 管理员登录与开账号：[登录与连接服务器](web.md)
