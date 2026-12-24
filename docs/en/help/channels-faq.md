# Channels FAQ { #_1 }

## Bot does not appear after scanning the QR code

Confirm that you completed every authorization step on your phone, then check the connections list in Archer again. If the QR code expired or the flow was canceled, start QR code scanning again.

## Bot shows "Connection failed"

Read the error message on the page first. For manual setup, confirm that your credentials are accurate, the platform app is enabled, and all required permissions are granted. For QR code setup, authorize the connection again. After updating credentials, wait for the connection status to refresh.

## Status shows "Connected", but direct messages get no reply

1. Open **Settings → Messaging platforms** and verify that the bot is still enabled and shows **Connected**.
2. Send a simple text message in a direct chat with the bot (such as "Hello") and confirm the message was sent.
3. Verify that Archer has an available model configured and that the connection creator still has access to the workspace and project.
4. In the messaging platform's app console, check bot features, message event subscriptions, send/receive permissions, published app version, and availability scope.
5. Check the chat for any pending question or approval prompt, respond as instructed, and check the result again.

## Direct chat works, but group chats or channels get no reply

Confirm that the bot has joined the target group or channel, then `@mention` the bot along with your question. In Slack, look for the reply inside the question's thread. In Feishu, also verify group-chat message permissions and the app's availability scope.

## Cannot find the bot in the messaging app

Verify in Archer that the bot is connected, then search for the connected app name in Feishu or Slack. If it still does not appear, check whether the app is installed or published and whether your account is within its availability scope. Contact your platform administrator if needed.

## No reply after sending a file

When you send only a file, Archer saves the file first. Send a follow-up question describing how you want Archer to process it. If the messaging platform reports an upload or download failure, resend the file as prompted.

## Why does the chat continue from earlier conversation context?

The same chat or thread normally reuses the context of its linked session. To start fresh context, send `/new`. To switch to another session, send `/sessionlist` and choose from the list.

## Is chat history kept after disabling or removing a connection?

Disabling or removing a connection stops incoming messages on that connection. Existing sessions and conversation history remain stored in Archer. After reconnecting, verify the connection and the chat's selected session again.
