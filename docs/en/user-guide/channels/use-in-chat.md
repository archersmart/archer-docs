# Use in Chat { #archer }

## Ask questions and follow up

1. Open a direct message with your bot on a connected platform, or mention the bot in a supported group chat.
2. Type your question and send it, such as "Summarize the key points of this document."
3. Wait for Archer to reply. Ask follow-up questions in the same chat or thread when needed.

Group chat triggers vary by platform. See [Channels Overview](index.md) for platform rules.

## Real Feishu direct message example

The screenshot below shows a real direct message with a connected bot. The user sends `hi`, Feishu displays the task status, and the bot sends the answer. Personal details and unrelated chats are hidden.

![Feishu bot direct message example](../../assets/channels/feishu-chat.png)

Find your connected bot in Feishu and send text to start. After you receive a reply, continue asking questions in the same chat. Bot names and replies depend on your configuration and questions.

### View the conversation in Archer

Open **Platform Messages** in the left sidebar of Archer, expand your IM project, and select the session with the Feishu icon. The platform icon shows where the session came from. For screenshots and steps, see [View Platform Sessions](view-platform-sessions.md).

## Send attachments

Send files supported by your messaging platform and tell Archer what to do with them. For example: "Summarize the action items in this document."

If you send only an attachment without text, Archer saves the file to the current session and does not start replying yet. Send a follow-up message later to ask Archer to work with that file. When you send text and an attachment together, Archer uses both in the same turn.

Each platform sets its own limits on file types, sizes, and upload methods. If an upload fails, first confirm that the file sent successfully in the messaging platform, then retry as prompted.

## Use common commands

Send these commands in chat to check status or manage the current session:

| Command | Purpose |
| --- | --- |
| `/help` | Show available help. |
| `/status` | Check your current task status. |
| `/new` | Start a new session. |
| `/sessionlist` | List sessions in the current project linked to this platform. |
| `/ls` | List numbered sessions used in this chat. |
| `/go 2` | Switch to session 2 from the `/ls` list. |
| `/stop` | Stop the currently running task. |

On platforms that require mentions, send the mention and command together, such as `@Bot /status` in a Slack channel. Use `/go number` after `/ls`, and use `/session number` after `/sessionlist`. For the full list, see [Chat Commands](chat-commands.md).

## Answer questions or approval prompts

During execution, Archer may ask for more details or request approval for an action. Reply using the card buttons or text prompt in chat. Before you approve an action, review the requested operation carefully, then approve or reject it.

## Send new messages while a task is running

In bot settings, **New messages during execution** offers two modes:

- **Queue for next turn**: Waits until the current task finishes, then processes the new message.
- **Add to current execution**: Applies the new message as an added instruction during the active run.

The connection owner or administrator configures this setting.
