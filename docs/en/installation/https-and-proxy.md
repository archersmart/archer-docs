# HTTPS & Reverse Proxy { #https-and-proxy }

By default, Archer accepts connections only from localhost so passwords and conversations never travel in plaintext. This page explains how to enable HTTPS for your team using the bundled Caddy template, an existing Nginx server, or WireGuard remote access.

## Choose an Access Pattern { #access-patterns }

| Use case | Recommended approach | Summary |
| --- | --- | --- |
| Temporary personal access | Keep localhost-only binding and use SSH port forwarding | Run `ssh -L 17888:127.0.0.1:17888 user@server`, then open `http://localhost:17888` locally. |
| Team access over LAN or internet | Use the bundled Caddy template or an existing Nginx reverse proxy with HTTPS | Browsers connect over encrypted `https://...`, and port `17888` stays closed externally. |
| Remote team access over WireGuard | Forward the gateway port to HTTPS, or terminate HTTPS on the gateway | Combines remote access with encrypted transport. |

## Step 1 (Required): Set Trusted HTTP Hosts { #trusted-hosts }

When Archer runs behind an HTTPS proxy, the browser verifies the request origin during sign-in and settings updates. **Add every hostname or IP address users type into the browser address bar to `ARCHERSMART_TRUSTED_HTTP_HOSTS` in `.env`**. Otherwise, the web page loads, but clicking **Sign in** fails with HTTP `403`.

```dotenv
# Separate multiple addresses with commas. Omit https:// and include non-443 ports.
ARCHERSMART_TRUSTED_HTTP_HOSTS=archer.example.com,192.168.10.20,10.20.0.1:17889
```

Apply the updated configuration to Archer:

```sh
docker compose up -d archer
```

## Option 1: Enable HTTPS with the Bundled Caddy Template (Simplest) { #caddy-tls }

The deployment directory includes `docker-compose.tls.yml` and `Caddyfile.example`. You can enable HTTPS in 3 steps without installing extra software on the host.

### 1. Prepare the config file and certificate

```sh
cd /path/to/release/docker
cp Caddyfile.example Caddyfile
mkdir -p tls
```

Place your certificate at `tls/server.crt` and your private key at `tls/server.key`:

- **Public domain**: Copy your existing certificate files into `tls/`. To let Caddy issue free certificates automatically, replace `:443` in `Caddyfile` with your domain name and remove the `auto_https off` and `tls` lines.
- **Internal IP or private domain only**: Expand the section below to generate an internal CA and server certificate.

??? tip "No public domain on your intranet? Issue a certificate with an internal root CA"
    1. Generate an internal root CA. Store `archer-internal-ca.key` offline after signing and do not leave it on the server:

    ```sh
    openssl genrsa -out archer-internal-ca.key 4096
    openssl req -x509 -new -nodes -key archer-internal-ca.key -sha256 -days 3650 \
      -subj "/CN=Archer Internal Root CA" -out tls/archer-internal-ca.crt
    ```

    2. Sign a server certificate using that root CA. Replace `192.168.10.20` and `archer.internal` with your actual addresses:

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

    3. Distribute `tls/archer-internal-ca.crt` to team members and trust it as a root certificate (for example, on macOS double-click to import into **Keychain Access** and set trust to **Always Trust**). Browsers will then accept the server certificate without warnings.

### 2. Verify `.env` and start the stack

Confirm that `.env` keeps port `17888` bound to localhost and lists your trusted access addresses:

```dotenv
ARCHER_PORT=127.0.0.1:17888
ARCHERSMART_TRUSTED_HTTP_HOSTS=192.168.10.20,archer.internal
```

Start the stack with `-f docker-compose.tls.yml`:

```sh
# Bundled database
docker compose -f docker-compose.yml -f docker-compose.tls.yml up -d

# External database
docker compose -f docker-compose.external-db.yml -f docker-compose.tls.yml up -d
```

??? note "Need custom 443 / 80 ports or certificate paths?"
    Override any of these variables in `.env`:

    | Variable | Default | Description |
    | --- | --- | --- |
    | `ARCHER_TLS_HTTPS_PORT` | `0.0.0.0:443` | External HTTPS listen port. |
    | `ARCHER_TLS_HTTP_PORT` | `0.0.0.0:80` | External HTTP listen port (redirects to HTTPS). |
    | `ARCHER_TLS_CADDYFILE` | `./Caddyfile` | Path to the Caddyfile. |
    | `ARCHER_TLS_CERT_FILE` / `ARCHER_TLS_KEY_FILE` | `./tls/server.crt` / `./tls/server.key` | Paths to the TLS certificate and private key. |
    | `ARCHER_CADDY_IMAGE` | `caddy:2-alpine` | Caddy container image. |

## Option 2: Use an Existing Nginx Reverse Proxy { #nginx-proxy }

If you run your own Nginx instance, configure these 4 items carefully:

1. **Preserve both host and port**: Use `proxy_set_header Host $http_host;` rather than `$host`. Using `$host` causes `403` sign-in errors on non-443 ports.
2. **Pass the HTTPS scheme**: Add `proxy_set_header X-Forwarded-Proto https;`.
3. **Allow WebSocket upgrades**: Forward `Upgrade` and `Connection` headers so terminal features work.
4. **Disable buffering and raise timeouts**: Add `proxy_buffering off;` and `proxy_read_timeout 3600s;` so streaming AI replies appear smoothly without stalling.

Reference configuration:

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

## Enable HTTPS Over WireGuard Remote Access { #wireguard-https }

If remote traffic flows as `Browser → WireGuard gateway (for example 10.20.0.1:17889) → Internal Archer server (for example 192.168.10.20)`, choose the option that matches your gateway setup:

### Case 1: The gateway forwards ports directly (Simplest, recommended)

The gateway passes encrypted traffic straight through to Caddy port `443` on the Archer server:

1. **Add the gateway IP to the server certificate**: Re-sign `tls/server.crt` with the same internal root CA and include the gateway IP (such as `IP:10.20.0.1`) in `subjectAltName`. Replace the file and run `docker compose restart caddy`. Team members do not need to reinstall the root CA.
2. **Add the gateway address to trusted hosts**: Set `ARCHERSMART_TRUSTED_HTTP_HOSTS=192.168.10.20,10.20.0.1:17889` in `.env`, then run `docker compose up -d archer`.
3. **Update the gateway forwarding target**: Point `10.20.0.1:17889` to `192.168.10.20:443` instead of `192.168.10.20:17888`.
4. **Close the plaintext port**: After verifying sign-in at `https://10.20.0.1:17889/`, set `ARCHER_PORT` back to `127.0.0.1:17888` in `.env` and recreate `archer`.

### Case 2: The gateway runs Nginx or Caddy

1. Configure an HTTPS certificate on the WireGuard gateway for `10.20.0.1:17889` (or your domain). With a public domain, Let's Encrypt issues publicly trusted certificates so users do not need a custom root CA.
2. Forward traffic from the gateway to `https://192.168.10.20:443` for end-to-end encryption, or to `http://192.168.10.20:17888` (keeping `ARCHER_PORT=192.168.10.20:17888` in `.env`).
3. Apply the same 4 proxy rules from [Option 2: Nginx Reverse Proxy](#nginx-proxy), and add the external access address to `ARCHERSMART_TRUSTED_HTTP_HOSTS` in Archer's `.env`.

## Verify the Setup { #verify }

Open the new `https://` URL in a browser, **sign in, and send a test message**.

To enable Feishu or GitHub, open **Users & auth → Sign-in methods**. Follow the [sign-in guide](../user-guide/access/sign-in-methods.md) to configure and verify employee access.

- If sign-in succeeds and the reply streams smoothly word by word, the setup is complete.
- If the page loads but **Sign in** returns `403`, check that `ARCHERSMART_TRUSTED_HTTP_HOSTS` in `.env` includes the exact URL and port, and verify that your reverse proxy preserves the `Host` header with its port.
