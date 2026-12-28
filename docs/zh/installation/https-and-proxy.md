# HTTPS 与反向代理 { #https-and-proxy }

包含下列三份 Caddy 模板的 Docker 部署包默认启用 HTTPS。HTTPS 保护账号密码、对话内容、外部登录和 MCP OAuth 的传输安全。本页介绍如何切换内置 HTTPS 的 3 种证书模式、如何接入公司已有 Nginx，以及如何配合 WireGuard 远程访问。

!!! note "先检查部署文件"
    本文的内置 HTTPS 步骤适用于同时包含 `Caddyfile.internal`、`Caddyfile.acme` 和 `Caddyfile.custom` 的部署包。请确认 `.env.example` 也包含 `ARCHER_TLS_MODE`。如果只有 `Caddyfile.example`，请沿用该版本的配置，或先获取配套的新版部署文件。

## 先选一种访问方式 { #access-patterns }

| 你的使用场景 | 推荐做法 | 一句话说明 |
| --- | --- | --- |
| 内网团队或单机快速体验（默认） | 内置自签 HTTPS（`ARCHER_TLS_MODE=internal`） | Caddy 自动生成并维护私有根 CA 与证书，零手写配置；导出一次根证书给团队安装即可。 |
| 有公网域名 | 自动公信 HTTPS（`ARCHER_TLS_MODE=acme`） | 填好域名后 Caddy 自动申请并续期 Let's Encrypt / ZeroSSL 免费公信证书。 |
| 已有企业签发证书 | 自定义证书 HTTPS（`ARCHER_TLS_MODE=custom`） | 放入 `tls/server.crt` 与 `tls/server.key`，切换模式即生效。 |
| 已有公司 Nginx / 负载均衡 | 关闭内置 Caddy，接外置反向代理 | 在 `.env` 设为 `COMPOSE_FILE=docker-compose.yml`，由公司代理终结 TLS 并转给 `127.0.0.1:17888`。 |
| 仅自己临时维护 | 保持 `17888` 仅监听本机，用 SSH 端口转发 | 运行 `ssh -L 17888:127.0.0.1:17888 user@server`，在本机打开 `http://localhost:17888`。 |

## 方式一：使用内置 Caddy HTTPS（默认，最省心） { #caddy-tls }

`.env.example` 已默认通过 `COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml` 启用内置 Caddy 网关，并提供 3 份开箱即用的配置模板（`Caddyfile.internal`、`Caddyfile.acme`、`Caddyfile.custom`），无需手动复制 `Caddyfile` 或执行 `openssl` 命令。

### 模式 A：内网自签 HTTPS（默认，适合无公网域名）

1. 在 `.env` 中设置访问地址（可填内网 IP、内网域名或本机 `localhost`）：

```dotenv
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml
ARCHER_TLS_MODE=internal
ARCHER_TLS_HOST=192.168.10.20
```

2. 启动服务：

```sh
docker compose up -d
```

Caddy 会在持久化数据卷 `archer_caddy-data` 中自动创建私有根 CA，并为 `ARCHER_TLS_HOST` 自动签发和续期证书。

3. 导出根证书并分发给团队成员安装：

```sh
docker compose cp caddy:/data/caddy/pki/authorities/local/root.crt ./archer-ca.crt
```

只向团队分发公开的根证书 `archer-ca.crt`。不要分发私钥。成员应通过可信渠道向管理员核对证书，再按组织要求安装到系统的受信任根证书存储中。用浏览器和桌面版分别打开配置的 HTTPS 地址，确认没有证书警告。

### 模式 B：公网自动公信 HTTPS（Let's Encrypt / ZeroSSL）

前提：域名已解析到当前服务器公网 IP，且防火墙已放行 `80` 和 `443` 端口。

1. 在 `.env` 中设置以下值。

```dotenv
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml
ARCHER_TLS_MODE=acme
ARCHER_TLS_HOST=archer.example.com
```

2. 启动或应用配置：

```sh
docker compose up -d
```

Caddy 会自动申请公信证书、定期续期并将 `http://` 自动跳转至 `https://`，团队成员无需安装任何根证书。

### 模式 C：使用企业已有证书

1. 在部署目录创建 `tls/` 文件夹，放入证书链 `tls/server.crt` 和私钥 `tls/server.key`。
2. 在 `.env` 中切换模式并填好访问地址：

```dotenv
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml
ARCHER_TLS_MODE=custom
ARCHER_TLS_HOST=archer.internal
```

3. 启动或应用配置：

```sh
docker compose up -d
```

如需自定义复杂路由，可复制 `Caddyfile.example` 为 `Caddyfile`，并在 `.env` 中指定 `ARCHER_TLS_CADDYFILE=./Caddyfile`。

??? note "需要修改 443 / 80 端口或证书目录？"
    在 `.env` 里按需覆盖以下配置即可。**如果对外 HTTPS 不是 443 端口**（例如本地测试改用 `8443`），请同时设置 `ARCHER_TLS_REDIRECT_PORT`，让跳转地址和登录回调地址自动带上端口号：

    ```dotenv
    ARCHER_TLS_HTTPS_PORT=127.0.0.1:8443
    ARCHER_TLS_HTTP_PORT=127.0.0.1:8080
    ARCHER_TLS_REDIRECT_PORT=:8443
    ```

    | 配置项 | 默认值 | 说明 |
    | --- | --- | --- |
    | `ARCHER_TLS_MODE` | `internal` | 证书模式：`internal`、`acme` 或 `custom`。 |
    | `ARCHER_TLS_HOST` | `localhost` | 浏览器访问的域名或 IP（不含协议和路径）。 |
    | `ARCHER_TLS_HTTPS_PORT` | `0.0.0.0:443` | 对外 HTTPS 端口。 |
    | `ARCHER_TLS_HTTP_PORT` | `0.0.0.0:80` | 对外 HTTP 端口（自动跳转 HTTPS / ACME 校验）。 |
    | `ARCHER_TLS_REDIRECT_PORT` | 空 | 非 443 端口时填写 `:端口号`（如 `:8443`）。 |
    | `ARCHER_TLS_DIR` | `./tls` | `custom` 模式的证书目录。 |
    | `ARCHER_TLS_CADDYFILE` | `./Caddyfile.${ARCHER_TLS_MODE}` | 自定义 Caddyfile 路径。 |
    | `ARCHER_CADDY_IMAGE` | `caddy:2-alpine` | Caddy 镜像地址。 |

## 受信任的访问地址说明 { #trusted-hosts }

Archer 在登录和更新设置时检查请求来源。

- **使用内置 Caddy 时**：`docker-compose.tls.yml` 会自动根据 `ARCHER_TLS_HOST`（及 `ARCHER_TLS_REDIRECT_PORT`）设置 `ARCHERSMART_PUBLIC_URL` 和 `ARCHERSMART_TRUSTED_HTTP_HOSTS`，通常无需额外填写。
- **使用外置 Nginx / 负载均衡，或同时有多个访问域名 / IP 时**：请手动在 `.env` 中写全所有访问地址（用逗号隔开，不带 `https://`，非 443 端口带上端口号），再执行 `docker compose up -d archer`：

```dotenv
ARCHERSMART_PUBLIC_URL=https://archer.example.com
ARCHERSMART_TRUSTED_HTTP_HOSTS=archer.example.com,192.168.10.20,10.20.0.1:17889
```

`ARCHERSMART_PUBLIC_URL` 填写一个完整的 HTTPS 源地址。`ARCHERSMART_TRUSTED_HTTP_HOSTS` 只填写主机名或 IP，可用逗号分隔多个值。使用非 443 端口时，两处都要包含端口号。添加主机名不会自动为该地址配置证书。

## 方式二：接入公司已有的 Nginx { #nginx-proxy }

如果服务器已运行 Nginx 或负载均衡（占用 `80`/`443` 端口），先在 `.env` 中关闭内置 Caddy，并配置受信任地址：

```dotenv
COMPOSE_FILE=docker-compose.yml
ARCHER_PORT=127.0.0.1:17888
ARCHERSMART_PUBLIC_URL=https://archer.example.com
ARCHERSMART_TRUSTED_HTTP_HOSTS=archer.example.com
```

如果使用外部 PostgreSQL，请保留 `docker-compose.external-db.yml`，只移除 TLS 配置文件。若内置 Caddy 已运行，请在切换配置前先停止该服务。更新 `.env` 后执行 `docker compose up -d archer`。

配置 Nginx 时注意这 4 件事：

1. **保留完整的访问地址和端口**：用 `proxy_set_header Host $http_host;`（不要写成 `$host`，否则非 443 端口登录会报 `403`）。
2. **告诉后端这是 HTTPS**：加上 `proxy_set_header X-Forwarded-Proto https;`。
3. **允许长连接升级**：终端功能需要转发 `Upgrade` 和 `Connection`。
4. **关闭缓存并拉长超时**：加上 `proxy_buffering off;` 和 `proxy_read_timeout 3600s;`，否则 AI 回复无法逐字流式输出。

可直接套用的参考配置：

```nginx
map $http_upgrade $connection_upgrade {
    default upgrade;
    ''      close;
}

server {
    listen 443 ssl http2;
    server_name archer.example.com;

    ssl_certificate     /etc/nginx/tls/server.crt;
    ssl_certificate_key /etc/nginx/tls/server.key;

    location / {
        proxy_pass http://127.0.0.1:17888;
        proxy_http_version 1.1;
        proxy_set_header Host $http_host;
        proxy_set_header X-Forwarded-Proto https;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_buffering off;
        proxy_read_timeout 3600s;
    }
}
```

## 通过 WireGuard 远程开启 HTTPS { #wireguard-https }

如果远程访问路径是 `浏览器 → WireGuard 网关（如 10.20.0.1:17889）→ 内网 Archer 服务器（如 192.168.10.20）`，按网关方式选下面一种：

### 情况一：网关只做端口转发（最简单，推荐）

网关不终结 TLS，直接把流量转发到 Archer 服务器上的 Caddy `443` 端口：

1. **配置证书地址**：在 `.env` 中将 `ARCHER_TLS_HOST` 设为网关地址（如 `10.20.0.1`），并设置 `ARCHER_TLS_REDIRECT_PORT=:17889`（若使用 `custom` 模式，请在证书 `subjectAltName` 中包含 `IP:10.20.0.1` 并重启 Caddy）。
2. **补充受信任列表**：如果内网和网关都要同时访问，显式设置 `ARCHERSMART_TRUSTED_HTTP_HOSTS=192.168.10.20,10.20.0.1:17889` 并执行 `docker compose up -d`。
3. **修改网关转发目标**：把 `10.20.0.1:17889` 指向的目标设为 `192.168.10.20:443`。
4. **保持明文端口关闭**：确认 `ARCHER_PORT=127.0.0.1:17888`。

### 情况二：网关上装了 Nginx / Caddy 代理

1. 在 WireGuard 网关上为 `10.20.0.1:17889`（或域名）配置 HTTPS 证书；若有公网域名，可用 Let's Encrypt 自动签发公信证书。
2. 网关向内网转发时，可转发至 `https://192.168.10.20:443`，或在 Archer `.env` 中设置 `COMPOSE_FILE=docker-compose.yml` 与 `ARCHER_PORT=192.168.10.20:17888` 后由网关直转内网 HTTP。
3. 网关规则按[方式二：接入公司已有的 Nginx](#nginx-proxy) 的 4 条要点配置，并在 Archer `.env` 填好 `ARCHERSMART_PUBLIC_URL` 与 `ARCHERSMART_TRUSTED_HTTP_HOSTS`。

## 确认配置成功 { #verify }

打开浏览器访问新的 `https://` 地址，**亲自点一次登录并发送一条消息**。

如需启用飞书或 GitHub 登录，请打开「用户与认证 → 登录方式」。按[登录方式指南](../user-guide/access/sign-in-methods.md)配置并验证员工登录。

- 能正常登录且回复逐字流畅出现，说明配置全部生效。
- 如果网页能打开但登录返回 `403`，请检查[对外地址和受信任的主机](#trusted-hosts)。确认代理保留了浏览器请求中的主机名和端口号。
