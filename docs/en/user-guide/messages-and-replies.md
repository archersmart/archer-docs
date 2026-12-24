# Messages & Replies { #_1 }

Send messages to Archer in a session, follow the response process, and copy, fork, or export replies.

## Send a Message

1. Type your request in the input box, such as "Summarize the code structure in this folder". The input placeholder reads **Type your request, / for commands, or @ for references…**.
2. Press `Enter` to send. Archer creates a new session only after you send the first message. The session then appears in the left list with an automatic title based on your content.

- While Archer generates a reply, the send button turns into a stop button. Click it to interrupt at any time.
- Messages sent during generation enter a queue and run automatically after the current reply finishes. You can change this behavior to send immediately in [General Settings](preferences.md), or press `⌘ + Enter` to send one message immediately.

![Chat interface](../assets/user-guide/chat/reply-done.png)

## Use Commands and Skills

Type `/` in the input box to open the command menu. It has three sections:

- **Add**: **File** uploads a file to the session. See [Upload Attachments and View Outputs](attachments-and-results.md#upload).
- **Commands**: **Permission** (`/permission`) switches the session permission preset. **Model** (`/model`) picks the model for the current session.
- **Skills**: Lists available Skills. Click one to invoke it.

For permission presets and approvals, see [Session Permissions & Approvals](session-permissions.md). For adding and managing Skills, see [Skills](skills.md).

![Slash command menu](../assets/user-guide/chat/slash-command-menu.png)

## Monitor Generation

Replies stream in real time. While a reply generates, you can:

- Check the **Thinking…** elapsed timer and expand **Model reasoning** to read the reasoning summary.
- After the reply finishes, click **Elapsed N s** to expand the full turn process, including tool calls and results.
- Check the context usage ring at the bottom right of the input box to see the share of context used. When context nears capacity, Archer compacts it automatically.

![Response generation progress](../assets/user-guide/chat/generating.png)

The top of the session also provides **Chat** and **Trajectory** tabs. **Trajectory** is designed for debugging and displays detailed execution steps for the turn.

## Act on a Reply

Each reply has an action row below it:

![Reply action row](../assets/user-guide/chat/action-row.png)

| Action | Description |
| --- | --- |
| Copy | Copy the reply text. |
| Good response / Bad response | Submit feedback to help improve quality. |
| Fork | Start a new session from this reply without changing the original session. |
| Export | Export the reply as a Markdown file. |

The right side of the action row displays token usage (click to view the breakdown), duration, tool call count, and completion time.

!!! note
    If a reply fails (for example, due to exhausted quota or a network timeout), an error card shows the reason in place of the reply. Archer retries some errors automatically. For other errors, resolve the issue as shown and resend your message.
