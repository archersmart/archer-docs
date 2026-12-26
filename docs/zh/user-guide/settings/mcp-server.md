# MCP 服务端 { #mcp-server }

打开「设置 → MCP 服务端」启停 Archer 的**内置 MCP 服务端**，将当前工作区已授权的受控操作与资源能力暴露给 **Claude Code**、**Codex**、**Claude Desktop** 等外部 Agent 客户端，让外部开发或办公智能体在复用 Archer 实时 RBAC 权限的前提下安全调用企业能力。

![MCP 服务端设置页](../../assets/user-guide/settings/mcp-server.png)

## 启用内置 MCP 服务端 { #enable }

1. 打开「设置 → MCP 服务端」。
2. 在「内置 MCP 服务端」卡片右上角（「管理凭据」旁）打开「启用内置 MCP 服务端」开关（仅**平台管理员**可启停，切换后立即生效，状态徽标会从「已关闭」切换为「已开启」）。
3. 开关打开后，内置 Streamable HTTP 端点（`<你的 Archer 地址>/mcp`，例如 `http://127.0.0.1:17888/mcp` 或 `https://archer.example.com/mcp`）与标准 MCP **OAuth 2.1 自动发现**会立即生效，可点击「复制」获取端点地址。

### 暴露的 4 个渐进发现元工具

为避免一次性向外部客户端灌入大量工具定义，内置 MCP 服务端统一暴露 4 个渐进发现元工具，所有调用均按登录用户和工作区的实时 RBAC 权限校验：

| 元工具 | 权限类型 | 作用 |
| --- | --- | --- |
| `archer_ops_list` | 只读 | 搜索当前工作区已授权的 CLI 操作目录。 |
| `archer_ops_describe` | 只读 | 查看单项操作的参数定义、示例与传输规则。 |
| `archer_ops_call` | 读 / 写 | 按实时权限预览或执行已登记的 CLI 操作。 |
| `archer_crd` | 读 / 写 | 发现 Schema、查询并管理受控 CRD 资源。 |

## 接入外部 MCP 客户端 { #connect-clients }

在页面下方的「接入 MCP 客户端」卡片中，可以按目标客户端切换 **Claude Code**、**Codex** 或 **CLI (stdio)** 标签页直接复制完整命令。优先推荐直接使用内置 Streamable HTTP 端点。

### 选择鉴权方式

在 **Claude Code** 与 **Codex** 标签页中可切换「鉴权方式」：

- **OAuth 2.1**：适用于 `https://` 地址或本机回环地址（`localhost` / `127.0.0.1` / `[::1]`），在这些地址下页面会自动默认选中并标注「推荐」。首次连接时，Claude Code、Codex 与 Claude Desktop 会自动拉起浏览器完成登录授权。
- **API Key (Bearer)**：当服务端通过非 HTTPS 的局域网 HTTP 地址访问时（Claude Code 与 Codex 会拦截非回环明文 HTTP 的 OAuth 2.1），页面会自动默认选中并标注「推荐」；也适用于无浏览器终端或脚本环境。
    - 可点击「一键生成 MCP 专用 API Key」创建绑定当前账号权限的 30 天密钥，并自动回填到下方命令中（未生成前命令使用 `<YOUR_ARCHER_API_KEY>` 占位符；生成后界面脱敏展示，提供「复制密钥」「清除」「重新生成」操作，明文仅留在页面内存中、关闭即销毁）。
    - 也可以点击卡片右上角「管理凭据」前往[凭据](credentials.md)手动创建或随时吊销密钥。

### 接入 Claude Code

=== "OAuth 2.1（推荐）"

    通过 Claude Code CLI 添加：

    ```sh
    claude mcp add --transport http archer https://archer.example.com/mcp
    ```

    或写入项目根目录的 `.mcp.json`：

    ```json
    {
      "mcpServers": {
        "archer": {
          "type": "http",
          "url": "https://archer.example.com/mcp"
        }
      }
    }
    ```

=== "API Key (Bearer)"

    通过 Claude Code CLI 添加（将 `<YOUR_ARCHER_API_KEY>` 替换为生成的完整密钥）：

    ```sh
    claude mcp add --transport http archer https://archer.example.com/mcp --header "Authorization: Bearer <YOUR_ARCHER_API_KEY>"
    ```

    或写入 `.mcp.json`：

    ```json
    {
      "mcpServers": {
        "archer": {
          "type": "http",
          "url": "https://archer.example.com/mcp",
          "headers": {
            "Authorization": "Bearer <YOUR_ARCHER_API_KEY>"
          }
        }
      }
    }
    ```

### 接入 Codex

=== "OAuth 2.1（推荐）"

    通过 Codex CLI 添加：

    ```sh
    codex mcp add archer --url https://archer.example.com/mcp
    ```

    或写入 `~/.codex/config.toml`：

    ```toml
    [mcp_servers.archer]
    url = "https://archer.example.com/mcp"
    ```

=== "API Key (Bearer)"

    通过环境变量注入并添加（建议将 `export ARCHER_MCP_TOKEN=...` 写入 `~/.zshrc` 或 `~/.bashrc` 持久生效，无需再执行 `codex mcp login`）：

    ```sh
    export ARCHER_MCP_TOKEN='<YOUR_ARCHER_API_KEY>' && codex mcp add archer --url https://archer.example.com/mcp --bearer-token-env-var ARCHER_MCP_TOKEN
    ```

    或写入 `~/.codex/config.toml`：

    ```toml
    [mcp_servers.archer]
    url = "https://archer.example.com/mcp"
    http_headers = { Authorization = "Bearer <YOUR_ARCHER_API_KEY>" }
    ```

### 通过 CLI（stdio）接入（无头 / SSH 环境）

仅在无头服务器、SSH 终端或需要自定义本地 CLI 参数时使用 stdio 模式。在 **CLI (stdio)** 标签页顶部，可先选择「目标工作区」并按需修改「CLI 命令或路径」（默认 `archer`），页面会自动生成以下四条可复制命令：

1. 登录目标 Archer 服务（如非 `default` 工作区，命令会自动追加 `--workspace <工作区名>`）：

```sh
archer auth login https://archer.example.com
```

2. 按需为 Claude Code / Codex 安装 Archer CLI 技能：

```sh
archer skills sync
```

3. 以 stdio 方式添加到客户端：

```sh
# 添加到 Claude Code
claude mcp add --transport stdio archer -- archer mcp serve

# 或添加到 Codex
codex mcp add archer -- archer mcp serve
```

!!! warning
    如果服务端使用内网明文 `http://` 非回环地址访问且希望启用 OAuth 2.1，请先配置 [HTTPS 与反向代理](../../installation/https-and-proxy.md) 或使用 SSH 端口转发，否则请改用「API Key (Bearer)」鉴权。
