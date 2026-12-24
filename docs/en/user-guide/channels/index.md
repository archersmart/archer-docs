# Channels Overview { #channel-overview }

Messaging channels let you interact with Archer from chat platforms such as Feishu and Slack. After you connect a bot, you can ask questions, send files, and read replies directly in chat. You can also deliver automation task results to supported platforms.

## Common use cases

- **Ask questions in chat**: Message the bot in Feishu or another connected platform and ask follow-up questions in the same chat.
- **Process files**: Send attachments supported by the platform and tell Archer what to do with them.
- **Review conversations in Archer**: Find platform sessions under **Platform Messages** in Archer to view past questions and replies.
- **Receive automation results**: Set a supported bot as an automation task delivery target and read results in direct messages.

## Before you start

Sign in to Archer, confirm that your current workspace is available, and configure a working model. Prepare an account on the target messaging platform with permission to create or configure a bot.

## Basic workflow

1. Open **Settings → Messaging platforms** in Archer, select a platform, and connect a bot.
2. Wait until the bot status shows **Connected**.
3. Find the bot in your messaging platform and send a test message.
4. After you receive a reply, continue asking questions or send files.

## Supported platforms and setup methods

| Platform | Connection method | Daily usage notes |
| --- | --- | --- |
| Feishu | Scan QR code, or enter App ID and App Secret | Ask directly in direct messages. Mention the bot in group chats. |
| Slack | Enter Bot Token and App Token | Ask directly in direct messages. Mention the bot in channels. Replies appear in the question thread. |
| QQ | Scan QR code, or enter App ID and App Secret | Use in supported direct messages, group chats, or channels. Mention the bot in group chats and channels. |
| WeChat | Scan QR code and enter the pairing code as prompted | Currently supports direct messages. |
| WeCom | Scan QR code, or enter Bot ID and Secret | Use in supported direct messages and group chats. |
| DingTalk | Scan QR code, or enter Client ID and Client Secret | Ask directly in direct messages. Mention the bot in group chats. |
| Telegram | Enter Bot Token | Ask directly in direct messages. Mention or reply to the bot in group chats. |
| Discord | Enter Bot Token | Ask directly in direct messages. Mention the bot in a channel to enter a thread. |
| WhatsApp | Scan QR code to link a device | Currently handles the linked account's self-chat. |

See [Connect Feishu](connect-feishu.md) and [Connect Slack](connect-slack.md) for detailed walkthroughs. For other platforms, follow the connection prompts on the settings page.

## How to use Feishu and Slack

| Action | Feishu | Slack |
| --- | --- | --- |
| Direct message | Send questions directly in your direct message with the bot. | Send questions directly in your direct message with the bot. |
| Group chat or channel | Mention `@Bot` in a group message. | Invite the bot to the channel and mention `@Bot` in a message. |
| View replies | Read replies in the same direct message, group chat, or thread. | Read replies in the thread of your question. |
| Send files | Send supported attachments. If you send only an attachment, follow up with your question. | Send supported attachments and include your instructions. |
| Automation delivery | Supports delivery to direct messages with the bot. | Supports delivery to direct messages with the bot. |

For other platforms, follow the table above, platform prompts, and your actual environment.

## Permissions and chat scope

A bot runs tasks using **the Archer permissions of the user who created the connection**. In group chats or threads, members sharing one session may share conversation context and attachments. Before you add a bot to a group chat, choose an account and permission scope that match the participants and data sensitivity.

For supported platforms and requirements for automation result delivery, see [Deliver to Channels](../automation/deliver-to-channel.md).
