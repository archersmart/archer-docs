# Bots & Sessions { #_1 }

## Check bot status

Open **Settings → Messaging platforms**, select a platform, and check the connection status in the bot list.

| Status | Meaning | Recommended action |
| --- | --- | --- |
| Disabled | The connection is saved but currently turned off. | Enable it when you want to use it. |
| Connecting | Archer is connecting to the platform. | Wait a moment and check the status again. |
| Connected | The bot connection is ready. | Send a test message to confirm sending and receiving. |
| Connection failed | The platform connection or credentials failed. | Read the on-screen error, check configuration, or authorize again. |

## Change bot settings

![Bot settings button in the bot list](../../assets/channels/bot-list-settings.png)

*Click the settings button next to the bot name.*

![Bot settings dialog](../../assets/channels/bot-settings.png)

*Adjust task detail display and new message handling in bot settings.*

Open **Bot settings** for a bot in the list to configure **New messages during execution** and **Task details**:

- **Final answer**: Sends the result when finished. Approval prompts and questions still appear during execution.
- **Brief progress**: Shows status and active tools while running, then sends the result when finished.
- **Detailed process**: Shows available reasoning, steps, and tool results, then sends the result when finished.

You can also edit the bot display alias, or enable and disable the connection. Removing a connection stops incoming messages, while existing sessions and history stay in Archer.

## Manage sessions

You can also view **Platform Messages** in Archer and filter by project or session name. Names like `admin-IM` are default IM projects. See [View Platform Sessions](view-platform-sessions.md) for details and screenshots.

Each chat or thread links to an Archer session, and follow-up messages continue in that session's context. In chat, you can:

1. Send `/ls` to list sessions used in this chat, then send `/go 2` to switch to item 2.
2. Send `/sessionlist` to list sessions in the current project linked to this platform, then send `/session 2` to bind item 2 from that list.
3. Send `/new` to start a new session. For more commands, see [Chat Commands](chat-commands.md).

Messaging platforms split threads differently. Members in the same group chat or thread may share session history and files. Confirm who can see the chat before sending sensitive information.

## Who can manage bots

Standard members manage the bots they created. Workspace administrators and platform administrators can manage connections within their scope. A bot executes with the permissions of its connection creator. If that account or its workspace permissions change, the connection may stop working.
