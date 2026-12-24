# Connect Slack

After you connect a Slack app to Archer, you can chat with the bot in Slack direct messages or channels.

## Prerequisites

- You are signed in to Archer and have permission to add bots in the current workspace.
- You have permission to create and install apps in the target Slack workspace. If administrator approval is required, contact your Slack administrator first.
- Archer has a working model configured.

## Create and install the Slack app

![Slack setup screen](../../assets/channels/slack-setup.png)

*Copy the app manifest on the Slack setup page, then enter both tokens after creating the app.*

1. Open **Settings → Messaging platforms** in Archer and select **Slack**. The setup instructions and token fields appear directly on the page.
2. Click **Copy app manifest**, then click **Create Slack app**.
3. On the Slack app creation page, choose **From a manifest**, select your target workspace, paste the manifest you copied, and finish creating the app.
4. Open **OAuth & Permissions** in your Slack app, install the app to the workspace, and approve the requested scopes.
5. Copy the **Bot User OAuth Token**. It usually starts with `xoxb-`.
6. Open **Basic Information → App-Level Tokens**, create an App Token with the `connections:write` scope, and copy the token. It usually starts with `xapp-`.
7. Return to Archer, enter the **Bot Token** and **App Token**, and click **Save and connect**.
8. Confirm that the connection status shows **Connected**. To use the bot in a channel, invite it to the target channel.

Both tokens are credentials. Keep them secure.

## Test the bot

- **Direct message**: Open a direct message with the bot and send a question.
- **Channel**: Send `@Bot Hello, what can you do?`.

Channel replies appear in the thread of your question. Send commands as messages too, such as `@Bot /status` in a channel.

If you do not receive a reply, check three things. Confirm that the bot is in the channel, that app permissions are approved, and that Archer shows **Connected**.
