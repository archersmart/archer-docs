# Agent Loop { #agent-loop }

Open **Settings → Agent loop** to configure execution stability and tool concurrency limits for agent runs. Use this page to control automatic retries during temporary model server errors and cap parallel tool calls per step.

![Agent loop settings page](../../assets/user-guide/settings/agent-loop.png)

## Permissions and When Changes Apply { #scope }

- **Edit permission**: Only **platform administrators** can edit these parameters. Standard members can view the current values only.
- **Auto-save and timing**: Changes save automatically (no Save button) and apply **only to new runs**. They do not interrupt or change sessions that are already running.

## Parameters { #options }

| Setting | Range and default | Description |
| --- | --- | --- |
| Model server error retries | `0`–`10`, default `6` | Automatic retry count when a model provider returns an HTTP `5xx` server error. Set to `0` to turn off retries. Wait time doubles with exponential backoff starting at 1 second and caps at 8 seconds. Individual models can set a lower limit in [Model Configuration](../models.md). |
| Parallel tool calls | `1`–`20`, default `10` | Maximum number of parallel tool calls allowed in a single reasoning step. Built-in tools currently run sequentially, so this limit applies to tools that support parallel execution. |

## Edit Settings { #edit }

1. Open **Settings → Agent loop**.
2. Enter whole numbers within the allowed ranges for **Model server error retries** or **Parallel tool calls**. Changes auto-save after a short pause, on blur, or when you press `Enter`.
3. Configuration is complete when "Saved. Applies to new runs." appears. Click **Retry** if saving fails.
