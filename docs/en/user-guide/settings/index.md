# Settings Overview { #settings-overview }

Click the Settings icon at the bottom of the left sidebar to open Archer's **Settings** window. You can also press `⌘ + ,` on macOS or `Ctrl + ,` on Windows and Linux.

The Settings sidebar groups pages into **General**, **Account**, **Features**, and **About** at the bottom. These groups control interface preferences and backend logs, network proxies, account credentials, branding, models and Agent profiles, external capabilities, updates, and upgrade diagnostics. Only platform administrators see **Network** in the Settings sidebar; when any messaging bot connection is in an error state, **Messaging platforms** displays a red failure-count badge.

## Settings Directory { #directory }

### General

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [General](../preferences.md) | Configure default session permissions, UI language, light or dark appearance, font size, home title, conversation display mode, busy Enter key behavior, debug mode, and backend log level/format, or open the local config file. | Interface preferences: all signed-in users (local device). Backend logs: platform administrators only |
| [Network](network.md) | Configure desktop or server proxies, bypass rules, proxy authentication, and remote MCP proxy rules. Run connection tests and inspect policy diagnostics. | Platform administrator (`admin` / `owner`) only |
| [Keyboard Shortcuts](shortcuts.md) | View, record, enable, disable, or reset keyboard shortcuts across Navigation, Right panel, Message composer, and Terminal. | All signed-in users (local device only) |

### Account

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [Account](account.md) | Link an external account in the web app and view your identity and role. Change your password and sign out all other device sessions automatically. | Team web app or desktop remote server sign-in |
| [Credentials](credentials.md) | View, search, filter, and revoke your own login sessions. Create and revoke personal API keys. | All signed-in users (platform-wide management: [Users & auth → Sessions & API keys](../access/credentials.md)) |
| [Branding](branding.md) | Customize the product name and logo shown in the deployment. | Platform administrator (`admin` / `owner`) to edit |

### Features

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [Models](../models.md) | Manage multi-vendor provider connections, default chat and image models, price sync sources, provider quotas/balances, and forecast policy under **Chat models (LLM)**, **Decision models (JEV)**, and **Forecast models**. | Isolated per workspace; workspace or platform admin to edit |
| [Agent Profiles](agent-profiles.md) | Define and manage Agent profiles (`AgentProfile`) that combine system prompts, default models, tool allowlists, Skill mounts, and guardrail rules. | All users can create/duplicate and edit their own custom profiles; platform admins can edit all profiles and set public/workspace defaults |
| [Wiki Settings](../wiki/configure-models-and-parsing.md) | Configure workspace-level Wiki knowledge maintenance model, knowledge generation mode, document parsing engine (Built-in parsing / MinerU), and multimodal processing. | Platform admin for workspace settings; per-Wiki settings require Wiki management permission |
| [Messaging Platforms](../channels/index.md) | Connect bots across 9 messaging channels (including Feishu, Slack, WeCom, and DingTalk). Manage connection status (a red badge shows failed bots) and platform-wide receipt retention. | Signed-in users can add personal connections; platform admin to edit receipt retention |
| [Web Capabilities](web-capabilities.md) | Enable and configure browser access (Agent Browser / Kimi WebBridge), the platform-wide web search toggle, and workspace search/page-reading providers. | Platform administrator to edit |
| [Subagent](subagents.md) | Configure workspace recursion depth, parallelism limit, additional resource/cost limits, default model, allowed models, allowed Agent profiles, and cluster-wide platform hard ceilings. | Workspace/platform admin for workspace settings; platform admin for hard ceilings |
| [MCP Server](mcp-server.md) | Start or stop the built-in Streamable HTTP `/mcp` server. Expose authorized Archer operations and resources to external clients such as Claude Code and Codex. | Platform administrator to toggle server; members connect and issue personal API keys with their own permissions |
| [Agent Loop](agent-loop.md) | Configure HTTP 5xx retry limits for model servers and the parallel tool call limit per step. | Platform administrator to edit |
| [Runtime Environment](runtime-environment.md) | Check, install, and configure engineering software runtimes such as CAD Core, FEA, KiCad, Blender, and OrcaSlicer, plus concurrency limits. | Platform administrator to install and configure |

### About

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [About](about.md) | View desktop and server versions and architecture. Manage desktop update preferences, policy diagnostics, deployment telemetry, and Docker Compose server upgrade commands. | Version view: all users. Updates, telemetry, and server upgrades: platform administrator |

## Scope Rules { #scope-rules }

- **Local preferences** (**General** interface preferences, **Keyboard shortcuts**, **Desktop proxy**): Apply only to the client interface and behavior on this device.
- **Workspace (namespace) settings** (**Models**, **Profiles**, **Wiki**, **Web capabilities → Retrieval** providers/max results/DeepSeek API key, **Subagent** workspace settings): Apply independently to the active workspace. Switching workspaces preserves each workspace's separate settings.
- **Platform-level settings** (**General → Backend logs**, **Server network**, **Branding**, **Messaging platforms → Receipt retention**, **Web capabilities → Browser** and web search master toggle, **Subagent → Platform hard ceilings**, **Built-in MCP server**, **Agent loop**, **Runtime environment**, **Deployment Telemetry**, **Docker Compose Server Upgrade**): Apply to the entire server instance. Editing these settings usually requires platform administrator (`admin` / `owner`) permissions.
