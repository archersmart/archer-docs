# HTTPS & Reverse Proxy { #https-and-proxy }

Docker packages with the three Caddy templates below enable HTTPS by default. HTTPS protects passwords, conversations, external sign-in and MCP OAuth in transit. This page explains how to choose among the three built-in certificate modes, connect an existing Nginx reverse proxy, or enable HTTPS over WireGuard.

!!! note "Check your deployment files first"
    The built-in HTTPS steps require `Caddyfile.internal`, `Caddyfile.acme` and `Caddyfile.custom`. Check that `.env.example` also includes `ARCHER_TLS_MODE`. If you have only `Caddyfile.example`, follow the instructions for that release or obtain the matching updated deployment files.

## Choose an Access Pattern { #access-patterns }

| Use case | Recommended approach | Summary |
| --- | --- | --- |
| Intranet team or local evaluation (default) | Built-in internal HTTPS (`ARCHER_TLS_MODE=internal`) | Caddy maintains a persistent local root CA and auto-renews certificates with zero hand-editing; export and install the root CA once on team devices. |
| Public domain | Automatic ACME HTTPS (`ARCHER_TLS_MODE=acme`) | Set your domain and let Caddy obtain and renew free Let's Encrypt / ZeroSSL certificates automatically. |
| Pre-provisioned corporate certificate | Custom-certificate HTTPS (`ARCHER_TLS_MODE=custom`) | Place `tls/server.crt` and `tls/server.key`, switch the mode, and start. |
| Existing Nginx or load balancer | Disable bundled Caddy and use an external reverse proxy | Set `COMPOSE_FILE=docker-compose.yml` in `.env` and terminate TLS at your proxy, forwarding to `127.0.0.1:17888`. |
| Temporary personal maintenance | Keep port `17888` on localhost and use SSH port forwarding | Run `ssh -L 17888:127.0.0.1:17888 user@server`, then open `http://localhost:17888` locally. |

## Option 1: Built-In Caddy HTTPS (Default, Simplest) { #caddy-tls }

`.env.example` enables the bundled Caddy gateway by default via `COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml` and ships three ready-to-use templates (`Caddyfile.internal`, `Caddyfile.acme`, `Caddyfile.custom`). You do not need to copy a `Caddyfile` or run manual `openssl` commands.

### Mode A: Built-in internal HTTPS (default, for intranets without a public domain)

1. Set the access host in `.env` (LAN IP, internal DNS name, or `localhost`):

```dotenv
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml
ARCHER_TLS_MODE=internal
ARCHER_TLS_HOST=192.168.10.20
```

2. Start the stack:

```sh
docker compose up -d
```

Caddy creates a persistent local root CA inside the `archer_caddy-data` volume and automatically issues and renews a certificate for `ARCHER_TLS_HOST`.

3. Export the root CA and distribute it to team members:

```sh
docker compose cp caddy:/data/caddy/pki/authorities/local/root.crt ./archer-ca.crt
```

Distribute only the public root certificate `archer-ca.crt`. Keep the private key on the server. Verify the certificate with your administrator through a trusted channel before installing it. Follow your organization’s trust policy. Check the configured HTTPS address in both the browser and desktop app for certificate warnings.

### Mode B: Automatic public ACME HTTPS (Let's Encrypt / ZeroSSL)

Prerequisites: your public domain points to the server's public IP and ports `80` and `443` are reachable.

1. Set the following values in `.env`.

```dotenv
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml
ARCHER_TLS_MODE=acme
ARCHER_TLS_HOST=archer.example.com
```

2. Start or apply the configuration:

```sh
docker compose up -d
```

Caddy automatically obtains and renews a publicly trusted certificate and redirects `http://` to `https://`. Team members do not need to install any custom root CA.

### Mode C: Custom corporate certificate

1. Create `tls/` in the deployment directory and place your certificate chain at `tls/server.crt` and private key at `tls/server.key`.
2. Switch the mode and set your host in `.env`:

```dotenv
COMPOSE_FILE=docker-compose.yml:docker-compose.tls.yml
ARCHER_TLS_MODE=custom
ARCHER_TLS_HOST=archer.internal
```

3. Start or apply the configuration:

```sh
docker compose up -d
```

For advanced routing, copy `Caddyfile.example` to `Caddyfile` and set `ARCHER_TLS_CADDYFILE=./Caddyfile` in `.env`.

??? note "Need custom 443 / 80 ports or certificate directories?"
    Override any of these variables in `.env`. **When publishing HTTPS on a non-443 host port** (for example `8443` for local testing), also set `ARCHER_TLS_REDIRECT_PORT` so HTTP redirects and sign-in callback URLs include the port automatically:

    ```dotenv
    ARCHER_TLS_HTTPS_PORT=127.0.0.1:8443
    ARCHER_TLS_HTTP_PORT=127.0.0.1:8080
    ARCHER_TLS_REDIRECT_PORT=:8443
    ```

    | Variable | Default | Description |
    | --- | --- | --- |
    | `ARCHER_TLS_MODE` | `internal` | Certificate mode: `internal`, `acme`, or `custom`. |
    | `ARCHER_TLS_HOST` | `localhost` | Hostname or IP entered in the browser (no scheme or path). |
    | `ARCHER_TLS_HTTPS_PORT` | `0.0.0.0:443` | External HTTPS listen port. |
    | `ARCHER_TLS_HTTP_PORT` | `0.0.0.0:80` | External HTTP listen port (HTTPS redirect / ACME HTTP-01). |
    | `ARCHER_TLS_REDIRECT_PORT` | Empty | Set `:port` (such as `:8443`) when using a non-443 host port. |
    | `ARCHER_TLS_DIR` | `./tls` | Certificate directory for `custom` mode. |
    | `ARCHER_TLS_CADDYFILE` | `./Caddyfile.${ARCHER_TLS_MODE}` | Path to a custom Caddyfile. |
    | `ARCHER_CADDY_IMAGE` | `caddy:2-alpine` | Caddy container image. |

## Trusted HTTP Hosts { #trusted-hosts }

Archer checks the request origin during sign-in and settings updates.

- **With bundled Caddy**: `docker-compose.tls.yml` derives `ARCHERSMART_PUBLIC_URL` and `ARCHERSMART_TRUSTED_HTTP_HOSTS` automatically from `ARCHER_TLS_HOST` (and `ARCHER_TLS_REDIRECT_PORT`), so no extra edits are usually required.
- **With an external Nginx / load balancer, or multiple hostnames / IPs**: list every address users open in the browser (comma-separated, without `https://`, including non-443 ports) in `.env`, then run `docker compose up -d archer`:

```dotenv
ARCHERSMART_PUBLIC_URL=https://archer.example.com
ARCHERSMART_TRUSTED_HTTP_HOSTS=archer.example.com,192.168.10.20,10.20.0.1:17889
```

Set `ARCHERSMART_PUBLIC_URL` to one HTTPS origin. List the allowed hostnames or IP addresses without the scheme in `ARCHERSMART_TRUSTED_HTTP_HOSTS`. Include nonstandard ports in both settings. Adding a trusted host does not configure a certificate for that address.

## Option 2: Use an Existing Nginx Reverse Proxy { #nginx-proxy }

If your server already runs Nginx or a load balancer on ports `80`/`443`, disable the bundled Caddy gateway in `.env` first and set your trusted host:

```dotenv
COMPOSE_FILE=docker-compose.yml
ARCHER_PORT=127.0.0.1:17888
ARCHERSMART_PUBLIC_URL=https://archer.example.com
ARCHERSMART_TRUSTED_HTTP_HOSTS=archer.example.com
```

If you use external PostgreSQL, keep `docker-compose.external-db.yml` as the base file. Remove only the TLS overlay. If bundled Caddy already runs, stop that service before switching files. Run `docker compose up -d archer` after changing `.env`.

Configure these 4 items in Nginx:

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

1. **Set the gateway address for the certificate**: Set `ARCHER_TLS_HOST=10.20.0.1` and `ARCHER_TLS_REDIRECT_PORT=:17889` in `.env` (in `custom` mode, ensure `IP:10.20.0.1` is included in your certificate's `subjectAltName` and restart Caddy).
2. **Allow both LAN and gateway hosts if needed**: Explicitly set `ARCHERSMART_TRUSTED_HTTP_HOSTS=192.168.10.20,10.20.0.1:17889` and run `docker compose up -d`.
3. **Update the gateway forwarding target**: Point `10.20.0.1:17889` to `192.168.10.20:443`.
4. **Keep the plaintext port closed**: Confirm `ARCHER_PORT=127.0.0.1:17888`.

### Case 2: The gateway runs Nginx or Caddy

1. Configure an HTTPS certificate on the WireGuard gateway for `10.20.0.1:17889` (or your domain). With a public domain, Let's Encrypt issues publicly trusted certificates so users do not need a custom root CA.
2. Forward traffic from the gateway to `https://192.168.10.20:443`, or set `COMPOSE_FILE=docker-compose.yml` and `ARCHER_PORT=192.168.10.20:17888` in Archer's `.env` to forward over the private LAN.
3. Apply the 4 proxy rules from [Option 2: Nginx Reverse Proxy](#nginx-proxy) and set `ARCHERSMART_PUBLIC_URL` and `ARCHERSMART_TRUSTED_HTTP_HOSTS` in Archer's `.env`.

## Verify the Setup { #verify }

Open the new `https://` URL in a browser, **sign in, and send a test message**.

To enable Feishu or GitHub, open **Users & auth → Sign-in methods**. Follow the [sign-in guide](../user-guide/access/sign-in-methods.md) to configure and verify employee access.

- If sign-in succeeds and the reply streams smoothly word by word, the setup is complete.
- If the page loads but sign-in returns `403`, check the [public URL and trusted hosts](#trusted-hosts). Verify that the proxy preserves the browser’s host and port.
