# Connect Feishu

After you connect a Feishu bot to Archer, you can interact with Archer in Feishu direct messages and group chats.

## Prerequisites

- You are signed in to Archer in a workspace where you have permission to manage connections.
- You have a Feishu account with permission to create or configure a Feishu app.
- Archer has a working model configured so you can send a test message after setup.

## Open Messaging platforms

Click your account avatar at the bottom of the left navigation bar in Archer, select **Settings**, and open **Features → Messaging platforms → Feishu**.

![Messaging platforms and Feishu connection entry](../../assets/channels/feishu-entry.png)

*Select Feishu under Messaging platforms, then choose QR code or manual setup. Bot names are hidden in this screenshot.*

## Method 1: Scan QR code

1. Open **Settings → Messaging platforms** in Archer and select **Feishu**.
2. Under **Connection method**, select **Scan QR code**.
3. When the QR code appears, scan it with Feishu and confirm app creation and authorization on your phone. If the QR code expires, select **Scan QR code** again.
4. Return to Archer, wait for the bot to appear in the list, and confirm that its status is **Connected**.
5. Open a direct message with the bot in Feishu and send a test question, such as "Hello, what can you do?".
6. Once you receive a reply, the bot is ready to use. If the status shows **Connected** but you receive no reply, follow the checks in [Channels FAQ](../../help/channels-faq.md).

Scanning the QR code creates the connection. Wait until the status shows **Connected**, then confirm message delivery with a test message.

## Method 2: Manual setup

Use this method if you already have a Feishu app and bot credentials.

![Feishu manual setup screen](../../assets/channels/feishu-manual-setup.png)

*Select Feishu under Messaging platforms, then choose Manual setup.*

1. Open [Feishu Open Platform](https://open.feishu.cn/app){ target="_blank" rel="noopener noreferrer" } and create or open a custom enterprise app. Add the **Bot** capability, then copy its **App ID** and **App Secret** from the credentials page.
2. Under **Permissions & Scopes**, enable the permissions needed for the bot to receive and send messages. If you need group mentions, file attachments, or interactive cards, enable those permissions as well.
3. In Archer, open **Settings → Messaging platforms → Feishu**, select **Manual setup**, enter the **App ID** and **App Secret**, and click **Save and connect**. Keep the Archer server running.
4. In the Feishu app event and callback settings, choose persistent connection (WebSocket) for event delivery and subscribe to the **Receive messages** event. Configure recall events and card callbacks too if your workflow needs them. If Feishu warns that a connection must be established first, verify step 3 and then save the event settings again.
5. Under **Version Management & Release**, create and publish a version of the app. Wait for review approval if required, and confirm that your test user is within the app's availability scope.
6. Return to Archer and confirm that the bot shows **Connected**. Find the bot in Feishu and send a direct message to verify that it replies.

App Secret is a sensitive credential. Keep it secure and never paste it into group chats or public documents. Feishu console labels and permission rules can change over time. See the [Messaging API documentation](https://open.feishu.cn/document/uAjLw4CM/ukTMukTMukTM/reference/im-v1){ target="_blank" rel="noopener noreferrer" } and the [App Publishing Guide](https://open.feishu.cn/document/best-practices/intro-to-custom-app-review?lang=zh-CN){ target="_blank" rel="noopener noreferrer" }. Test the complete manual setup workflow in your target enterprise environment.

## Use in group chats

Add the bot to a Feishu group chat, then mention **@Bot** followed by your question. Members in a group chat may share context within the same session. Check the group audience before sending sensitive content.

If the connection fails or the bot does not reply, see [Channels FAQ](../../help/channels-faq.md).
