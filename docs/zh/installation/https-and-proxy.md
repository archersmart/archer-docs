# HTTPS 与反向代理 { #https-and-proxy }

Archer 默认只允许从服务器本机访问，避免账号密码和对话内容在网络里明文传输。本页介绍怎样让团队通过 HTTPS 安全访问，包括用自带模板、接已有 Nginx，以及配合 WireGuard 远程访问。

## 先选一种访问方式 { #access-patterns }

| 你的使用场景 | 推荐做法 | 一句话说明 |
| --- | --- | --- |
| 仅自己临时访问 | 保持默认只监听本机，用 SSH 端口转发 | 运行 `ssh -L 17888:127.0.0.1:17888 user@server`，在自己电脑打开 `http://localhost:17888`。 |
| 团队通过内网或公网使用 | 用自带 Caddy 模板，或接公司已有 Nginx 开 HTTPS | 浏览器访问加密的 `https://...`，原来的 `17888` 端口不再对外开放。 |
| 团队通过 WireGuard 远程访问 | 网关直接把端口转给 HTTPS，或在网关配 HTTPS 代理 | 既能远程连进来，又保证传输加密。 |

## 第一步（必做）：填好受信任的访问地址 { #trusted-hosts }

只要你在 Archer 前面加了 HTTPS 代理，浏览器在登录和保存设置时会核对访问来源。**不管大家用的是域名还是 IP，都要把浏览器地址栏里实际输入的地址填到 `.env` 的 `ARCHERSMART_TRUSTED_HTTP_HOSTS` 里**，否则网页虽然能打开，但点「登录」时会报错被拒绝（`403`）。

```dotenv
# 多个地址用逗号隔开，不要写 https://；如果不是 443 端口，把端口号一起写上
ARCHERSMART_TRUSTED_HTTP_HOSTS=archer.example.com,192.168.10.20,10.20.0.1:17889
```

保存后让 Archer 重新加载配置：

```sh
docker compose up -d archer
```

## 方式一：用自带 Caddy 模板开启 HTTPS（最省心） { #caddy-tls }

部署目录里已经准备好了 `docker-compose.tls.yml` 和 `Caddyfile.example`，不用在服务器上另外装软件，3 步就能开启 HTTPS。

### 1. 准备配置文件和证书

```sh
cd /path/to/release/docker
cp Caddyfile.example Caddyfile
mkdir -p tls
```

把证书放到 `tls/server.crt`，私钥放到 `tls/server.key`：

- **有公网域名**：直接放入已有证书；如果想让 Caddy 自动免费申请证书，把 `Caddyfile` 里的 `:443` 改成你的域名，再删掉 `auto_https off` 和 `tls` 两行即可。
- **只有内网 IP 或内网域名**：点击下面展开步骤，自己生成一套内部证书。

??? tip "内网没有公网域名？用自建根证书签发"
    1. 先生成一把内部根证书（`archer-internal-ca.key` 是根私钥，用完请离线收好，不要留在服务器上）：

    ```sh
    openssl genrsa -out archer-internal-ca.key 4096
    openssl req -x509 -new -nodes -key archer-internal-ca.key -sha256 -days 3650 \
      -subj "/CN=Archer Internal Root CA" -out tls/archer-internal-ca.crt
    ```

    2. 用这把根证书给服务器签一张证书（把下面的 `192.168.10.20`、`archer.internal` 换成你实际的访问地址）：

    ```sh
    openssl genrsa -out tls/server.key 2048
    cat > san.ext <<'EOF'
    authorityKeyIdentifier=keyid,issuer
    basicConstraints=CA:FALSE
    keyUsage=digitalSignature,keyEncipherment
    extendedKeyUsage=serverAuth
    subjectAltName=IP:192.168.10.20,DNS:archer.internal
    EOF
    openssl req -new -key tls/server.key -subj "/CN=archer.internal" -out server.csr
    openssl x509 -req -in server.csr -CA tls/archer-internal-ca.crt -CAkey archer-internal-ca.key \
      -CAcreateserial -out tls/server.crt -days 825 -sha256 -extfile san.ext
    rm -f server.csr san.ext archer-internal-ca.key
    ```

    3. 把 `tls/archer-internal-ca.crt` 发给团队成员，安装并设为受信任根证书（例如 macOS 双击导入「钥匙串访问」后选择「始终信任」），浏览器就不会再提示证书不安全。

### 2. 确认 `.env` 并启动

确认 `.env` 里关闭了 `17888` 对外直连，并填好了访问地址：

```dotenv
ARCHER_PORT=127.0.0.1:17888
ARCHERSMART_TRUSTED_HTTP_HOSTS=192.168.10.20,archer.internal
```

加上 `-f docker-compose.tls.yml` 启动：

```sh
# 默认自带数据库
docker compose -f docker-compose.yml -f docker-compose.tls.yml up -d

# 外接已有数据库
docker compose -f docker-compose.external-db.yml -f docker-compose.tls.yml up -d
```

??? note "需要改 443 / 80 端口或证书路径？"
    在 `.env` 里按需覆盖下面几项即可：

    | 配置项 | 默认值 | 说明 |
    | --- | --- | --- |
    | `ARCHER_TLS_HTTPS_PORT` | `0.0.0.0:443` | 对外 HTTPS 端口。 |
    | `ARCHER_TLS_HTTP_PORT` | `0.0.0.0:80` | 对外 HTTP 端口（自动跳转到 HTTPS）。 |
    | `ARCHER_TLS_CADDYFILE` | `./Caddyfile` | Caddy 配置文件路径。 |
    | `ARCHER_TLS_CERT_FILE` / `ARCHER_TLS_KEY_FILE` | `./tls/server.crt` / `./tls/server.key` | 证书与私钥路径。 |
    | `ARCHER_CADDY_IMAGE` | `caddy:2-alpine` | Caddy 镜像地址。 |

## 方式二：接入公司已有的 Nginx { #nginx-proxy }

如果你习惯用自己的 Nginx，只要注意这 4 件事就不会踩坑：

1. **保留完整的访问地址和端口**：用 `proxy_set_header Host $http_host;`（不要写成 `$host`，否则用非 443 端口时登录会报 `403`）。
2. **告诉后端这是 HTTPS**：加上 `proxy_set_header X-Forwarded-Proto https;`。
3. **允许长连接升级**：终端功能需要转发 `Upgrade` 和 `Connection`。
4. **关闭缓存并拉长超时**：加上 `proxy_buffering off;` 和 `proxy_read_timeout 3600s;`，否则 AI 回复会卡住、不能逐字流出。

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

如果你的远程访问路径是 `浏览器 → WireGuard 网关（如 10.20.0.1:17889）→ 内网 Archer 服务器（如 192.168.10.20）`，按网关的转发方式选下面一种做法：

### 情况一：网关只做端口转发（最简单，推荐）

网关不管证书，只负责把流量直接转到 Archer 服务器上的 Caddy `443` 端口：

1. **给证书加上网关 IP**：用同一把内部根证书重新签一张 `tls/server.crt`，在 `subjectAltName` 里把网关 IP（例如 `IP:10.20.0.1`）加进去，覆盖后执行 `docker compose restart caddy`（大家电脑上装过的根证书不用重装）。
2. **把网关地址加进受信任列表**：在 `.env` 里设置 `ARCHERSMART_TRUSTED_HTTP_HOSTS=192.168.10.20,10.20.0.1:17889`，然后执行 `docker compose up -d archer`。
3. **修改网关转发目标**：把 WireGuard 网关 `10.20.0.1:17889` 指向的目标从 `192.168.10.20:17888` 改成 `192.168.10.20:443`。
4. **关掉明文端口**：浏览器用 `https://10.20.0.1:17889/` 成功登录后，把 `.env` 里的 `ARCHER_PORT` 改回 `127.0.0.1:17888` 并重建 `archer`。

### 情况二：网关上装了 Nginx / Caddy 代理

1. 在 WireGuard 网关上给 `10.20.0.1:17889`（或内网域名）配好 HTTPS 证书。如果有域名，可以用 Let's Encrypt 自动签发公信证书，团队成员连根证书都不用装。
2. 网关向内网转发时，可以转给 `https://192.168.10.20:443`（全程加密），也可以继续转给 `http://192.168.10.20:17888`（此时 `.env` 保持 `ARCHER_PORT=192.168.10.20:17888`）。
3. 网关的代理规则同样按上文[Nginx 4 条要点](#nginx-proxy)配置，并记得在 Archer 的 `.env` 里把对外访问地址写进 `ARCHERSMART_TRUSTED_HTTP_HOSTS`。

## 确认配置成功 { #verify }

打开浏览器访问新的 `https://` 地址，**亲自点一次登录并发送一条消息**。

如需启用飞书或 GitHub 登录，请打开「用户与认证 → 登录方式」。按[登录方式指南](../user-guide/access/sign-in-methods.md)配置并验证员工登录。

- 能正常登录且回复逐字流畅出现，说明配置全部生效。
- 如果页面能打开但点登录报 `403`，回头检查 `.env` 里的 `ARCHERSMART_TRUSTED_HTTP_HOSTS` 是否漏写了当前网址或端口号，以及代理是否保留了带端口的 `Host`。
