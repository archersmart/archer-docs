# Settings Overview { #settings-overview }

Click the Settings icon at the bottom of the left sidebar to open Archer's **Settings** window. You can also press `⌘ + ,` on macOS or `Ctrl + ,` on Windows and Linux.

Archer groups settings into **General**, **Account**, **Features**, and **About**. These groups control interface preferences, network proxies, account credentials, branding, external capabilities, models, agent profiles, updates, and upgrade diagnostics.

## Settings Directory { #directory }

### General

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [General](../preferences.md) | Configure default session permissions, UI language, light or dark appearance, font size, home title, conversation display mode, busy Enter key behavior, and debug mode. | All signed-in users (local device only) |
| [Network](network.md) | Configure desktop or server proxies, bypass rules, proxy authentication, and remote MCP proxy rules. Run connection tests for diagnostics. | Desktop proxy: local user. Server proxy: platform administrator |
| [Keyboard Shortcuts](shortcuts.md) | View, record, enable, disable, or reset keyboard shortcuts across Navigation, Right panel, Message composer, and Terminal. | All signed-in users (local device only) |

### Account

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [Account](account.md) | View your signed-in account and platform role. Change your password and sign out all other device sessions automatically. | Team web app or desktop remote server sign-in |
| [Credentials](credentials.md) | View and revoke your own login sessions. Create and revoke personal API keys. | All signed-in users (platform-wide management: [Access & Permissions → Credentials](../access/credentials.md)) |
| [Branding](branding.md) | Customize the product name and logo shown in the deployment. | Platform administrator (`admin` / `owner`) |

### Features

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [Web Capabilities](web-capabilities.md) | Enable and configure browser access (Agent Browser / Kimi WebBridge) and platform-wide web search and public page reading providers. | Platform administrator to edit |
| [Runtime Environment](runtime-environment.md) | Check, install, and configure engineering software runtimes such as CAD Core, FEA, KiCad, Blender, and OrcaSlicer, plus concurrency limits. | Platform administrator to install and configure |
| [Agent Loop](agent-loop.md) | Configure HTTP 5xx retry limits for model servers and the parallel tool call limit per step. | Platform administrator to edit |
| [Models](../models.md) | Manage multi-vendor provider connections, default models, and price sync sources under **Chat models (LLM)**, **Decision models (JEV)**, and **Forecast models**. | Isolated per workspace |
| [Wiki Settings](../wiki/configure-models-and-parsing.md) | Configure the Wiki knowledge maintenance model, knowledge generation mode, document parsing engine (Built-in parsing / MinerU), and multimodal processing. | Knowledge base management permission |
| [Agent Profiles](agent-profiles.md) | Define and manage Agent profiles (`AgentProfile`) that combine system prompts, default models, tool allowlists, Skill mounts, and guardrail rules. | Administrators can set public or workspace defaults |
| [MCP Server](mcp-server.md) | Start or stop the built-in Streamable HTTP `/mcp` server. Expose Archer operations and controlled CRDs to external clients such as Claude Code and Codex. | Platform administrator to toggle server. Members connect with their own permissions |
| [Messaging Platforms](../channels/index.md) | Connect bots across 9 messaging channels (including Feishu, Slack, WeCom, and DingTalk). Manage connection status and receipt retention. | Signed-in users can add personal connections |

### About

| Settings page | Purpose | Required permission |
| --- | --- | --- |
| [About](about.md) | View desktop and server versions and architecture. Manage desktop update preferences, policy diagnostics, deployment telemetry, and Docker Compose server upgrade commands. | Version view: all users. Updates, telemetry, and server upgrades: platform administrator |

## Scope Rules { #scope-rules }

- **Local preferences** (**General**, **Keyboard shortcuts**, **Desktop proxy**): Apply only to the client interface and behavior on this device.
- **Workspace (namespace) settings** (**Models**, **Wiki**, **Profiles**): Apply independently to the active workspace. Switching workspaces preserves each workspace's separate settings.
- **Platform-level settings** (**Server network**, **Branding**, **Web capabilities**, **Runtime environment**, **Agent loop**, **Built-in MCP server**, **Deployment Telemetry**): Apply to the entire server instance. Editing these settings usually requires platform administrator (`admin` / `owner`) permissions.
