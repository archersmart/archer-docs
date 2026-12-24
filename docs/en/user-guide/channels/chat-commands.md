# Chat Commands

Send commands to Archer from a messaging platform to manage sessions, projects, and tasks. Commands start with `/` and must be sent as **plain text**. In group chats or channels that require a bot mention, include `@Bot` with the command, such as `@Bot /help`.

Send `/help` to view available help, or send `/menu` to open the feature menu. Available commands depend on your platform and the prompts shown in chat.

## Quick lookup by goal

- Start a new topic: send `/new`.
- Return to an earlier session: send `/ls`, then send `/go number`.
- Choose a project: send `/conv` to view the list, then send `/conv number`.
- Check or stop a task: send `/status` or `/stop`.
- Change the model: send `/models`, then send `/model number`.

The tables below list the most common commands and the complete reference by category.

## Most common commands

| Goal | Send | Notes |
| --- | --- | --- |
| View help | `/help` | Show available commands. |
| Check task status | `/status` | Check the status of your tasks. |
| Start a new topic | `/new` | Create and switch to a new session. You can include a title, such as `/new Equipment inspection`. |
| List sessions used in this chat | `/ls` | List numbered sessions used in this chat or thread. |
| Switch session in this chat | `/go 2` | Switch to session 2 from the `/ls` list. |
| List project sessions | `/sessionlist` | List sessions in the current project linked to this platform. |
| Bind a project session | `/session 2` | Run `/sessionlist` first, then bind by its list number. |
| Stop the current task | `/stop` | Stop the active task. Queued inputs stay in the queue. |
| Add instructions to the active task | `/steer Focus on delivery dates` | Add instructions to the currently running task. |

**Keep the two numbering lists separate**: pair `/ls` with `/go`, and pair `/sessionlist` with `/session`. If a list changes, run its list command again before choosing a number.

## Sessions and context

| Command | Purpose and usage |
| --- | --- |
| `/new [title]` | Create and switch to a new session. Uses a default title if you omit the title. |
| `/fork [title]` | Fork a new session from the current session. |
| `/reset` | Create a new active session while keeping earlier session numbers in this chat. Previous sessions stay intact. |
| `/clear` | Clear the model context for the current session while keeping the session binding and readable history. |
| `/compact` | Compact the current session context. Short contexts do not need compaction. |
| `/ls` | List sessions used in this chat and their numbers. |
| `/go number` | Switch to the numbered session from `/ls`. |
| `/prev` / `/next` | Switch to the previous or next available session in this chat's session list. |
| `/sessionlist` | List sessions in the current project linked to this platform. Supports filtering by project and page. |
| `/session id-number-or-keyword` | Bind an existing session by session ID, list number, or title keyword. Run `/sessionlist` first to use a number. A title keyword must match a single session. |
| `/title` | Show the current session title. |
| `/title new-title` | Rename the current session. You can also run `/title 2 new-title` to rename session 2 from `/ls`. |
| `/drop number` | Remove that entry from this chat's session list while keeping the session and history in Archer. Switch away first if removing the active entry. |
| `/drop all` | Remove all entries from this chat's list except the current session. |
| `/archived on` / `/archived off` | Show or hide archived sessions in session lists. Restore an archived session in Archer before switching to it. |
| `/sessionarchive session-id` | Archive a session using its full session ID (view IDs with `/sessionlist`). Add `--stop` to stop an active run at the same time. |

Square brackets mark optional parameters. Do not type the brackets when you send a command. Use `/sessionlist --all` to list linked sessions across all projects for this platform. Use `/sessionlist --limit 50 --page 2` to view page 2 out of up to 50 results (up to 20 items per page).

### View or export history

| Command | Purpose and usage |
| --- | --- |
| `/history` | **Direct messages only**: view the last 3 messages in the current session. |
| `/history 5` | **Direct messages only**: view the last 5 messages (valid range: 1–5). |
| `/tail` | Preview the last 5 messages in the current session. |
| `/tail 2 10` | Preview the last 10 messages of session 2 from `/ls` (valid range: 1–50). |
| `/tail file` | Export the current session as a Markdown file. Delivery depends on the platform's file upload support. |
| `/tail 2 file` | Export session 2 from `/ls` as a Markdown file. |

Before viewing or exporting history in a group chat, confirm that all chat members are allowed to read that content.

## Select a project

| Command | Purpose and usage |
| --- | --- |
| `/workspace` or `/ws` | List available projects and show the active selection. |
| `/workspace 2` or `/ws 2` | Set the bot's default project using the number from the latest project list. |
| `/conv` | List projects to pick a dedicated project for the current chat. |
| `/conv 2` | Set a dedicated project for the current chat or thread. |
| `/conv clear` | Clear the dedicated project override for the current chat. |

After switching projects, new messages enter a new session in the selected project. Earlier sessions and history remain intact. `/workspace` updates the connection's default project. If the current chat has a dedicated project set with `/conv`, it continues using that dedicated project.

**Example: Switch projects for this chat only**

1. Send `/conv` to view the project list.
2. Find the target project number, such as 2, and send `/conv 2`.
3. Send a new question to continue in a new session under the selected project.

## Models, reasoning effort, and permissions

| Command | Purpose and usage |
| --- | --- |
| `/models` | List available models and their numbers. |
| `/model` | Show the model and reasoning effort selected for the current session. |
| `/model 2` | Select model 2 from the latest `/models` list. |
| `/model model-id reasoning-level` | Specify a model ID and a reasoning effort supported by that model. |
| `/reasoninglist` | List reasoning effort levels supported by the current model. |
| `/reasoning` | Show the current reasoning effort level. |
| `/reasoning 2` | Select level 2 from the latest `/reasoninglist` output. |
| `/reasoning --default` | Restore the model's default reasoning effort. |
| `/presetlist` | List available agent presets and their numbers. |
| `/preset` | Show the preset used for new sessions. |
| `/preset 2` | Set the connection's preset for new sessions using the latest `/presetlist` output. Existing sessions keep their current preset. |
| `/preset --default` | Restore Archer's default preset for new sessions. |
| `/permissionlist` | List available session permission presets and their numbers. |
| `/permission` | Show the current session permission preset and tool approval mode. |
| `/permission 2` | Switch the current session to permission preset 2 from the list. |

Before changing permissions, check the chat participants and task requirements. Model and reasoning effort selections are temporary for the current chat and must be set again after a server restart.

**Example: Switch models**

1. Send `/models` to view the model list.
2. Send `/model 2` to select model 2 from the list.
3. Send `/reasoninglist`, then select a supported reasoning effort as prompted.

## Running tasks and batch input

| Command | Purpose and usage |
| --- | --- |
| `/status` | Check the status of your tasks. |
| `/stop` | Stop the current task. |
| `/steer instruction` | Add instructions to the currently running task. |
| `/batch` | **Direct messages only**: start collecting multiple text messages. |
| `/send` | **Direct messages only**: submit all collected messages in the current batch together. |
| `/cancel` | **Direct messages only**: cancel the current batch. |

**Example: Submit multiple instructions at once**

1. Send `/batch` in a direct message with the bot.
2. Send plain text messages one by one, such as "Check project progress", "List this week's risks", and "Sort by priority". You can collect up to 10 messages.
3. Send `/send` so Archer processes them together in order. Send `/cancel` to discard the batch.

Batch input collects plain text only. Submit or cancel the active batch before running other session or settings commands. Unsubmitted batches do not persist across a server restart.

## Watch sessions

| Command | Purpose and usage |
| --- | --- |
| `/watch` | Watch the currently bound session so future replies are forwarded to this chat. |
| `/watch session-id` | Watch a specific session by ID. |
| `/watchlist` | Show the sessions you are watching in this chat. |
| `/unwatch` | Stop watching the current session. |
| `/unwatch session-id` | Stop watching a specific session by ID. |
| `/unwatch all` | Stop watching all sessions in this chat. |

Watching applies to new replies created after you run `/watch`. Each user can watch up to 20 sessions per chat. Watch lists do not persist across a server restart.

## Other commands

| Command | Purpose and usage |
| --- | --- |
| `/menu [category]` | Open the feature menu, or jump to a specific category. |
| `/version` | Show the Archer version. |
| `/repair` | **Feishu direct messages only**: repair bot permissions and interactive settings by following the prompts. |
| `/repair status` | Check the current repair status. |
| `/repair qr` | Check the current repair status and display an authorization link when one is active. |
| `/repair verify` | Verify the repair after updating permissions and callbacks and publishing a new version in Feishu Open Platform. |
| `/repair cancel` | Cancel the current repair workflow. |

Follow the prompts in Feishu and Archer during repair. Other platforms such as Slack use their own connection and permission settings.
