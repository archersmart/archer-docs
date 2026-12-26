# Messages & Replies { #_1 }

Send messages to Archer in a session, follow the response process, and copy, fork, or export replies.

## Send a Message { #send-message }

1. Type your request in the input box, such as "Summarize the code structure in this folder". The input placeholder reads **`Ask anything. @ files, $ skills, / commands`**.
2. Press `Enter` to send. Archer creates a new session only after you send the first message. The session then appears in the left list with an automatic title based on your content (including image-generation conversations).

- While Archer generates a reply, the send button turns into **Stop**. Click it to interrupt at any time.
- **Inline queued additional messages**: Messages sent while a reply is running appear as dashed bubbles at the bottom of the transcript (**Waiting to be processed**) and run after the current step or reply finishes, isolated from attachments in other drafts. On any queued message you can:
    - Click **Send now** (or press `⌘ + Enter`) to dispatch it immediately;
    - Click **Edit** to revise the text, or **Withdraw** to cancel it;
    - Change the default behavior in [General Settings](preferences.md).

![Chat interface](../assets/user-guide/chat/reply-done.png)

## Use References, Commands, and Skills { #commands-and-skills }

The composer supports three shortcut triggers:

- **`@` for files and references**: Type `@` to pick project files, attachments, or linked Wiki references.
- **`$` (or Chinese IME `¥` / `￥`) for Skills**: Type `$`, `¥`, or `￥` to show only available Skills and bind one directly; regular currency amounts such as `¥100` are ignored.
- **`/` for the full command menu**: Type `/` to open the grouped menu with three sections:
    - **Add**: **File** uploads a file to the session. See [Upload Attachments and View Outputs](attachments-and-results.md#upload).
    - **Commands**: **Permission** (`/permission`) switches the session permission preset. **Model** (`/model`) picks the model for the current session.
    - **Skills**: Lists available Skills alongside commands so you can pick from one menu.

For permission presets and approvals, see [Session Permissions & Approvals](session-permissions.md). For adding and managing Skills, see [Skills](skills.md).

![Selecting skills and commands from the composer shortcut menu](../assets/user-guide/chat/slash-command-menu.png)

## Monitor Generation { #monitor-generation }

Replies stream in real time. While a reply generates, you can:

- **Execution steps (`x/x steps`)**: Multi-step runs display a live collapsible **Execution steps** checklist with completion counts and per-step status, and retain a step snapshot on the settled turn header.
- **Reasoning and tool activity**: Check the **Thinking…** elapsed timer and expand reasoning summaries; after the reply finishes, click the elapsed summary to expand full tool calls and results.
- **Stable reading position and return to latest**: Scrolling up during streaming anchors your viewport instead of snapping back to the bottom. A floating **Back to latest message** button appears at the bottom so you can glide smoothly back to the latest message.
- **Context usage**: Check the context usage ring at the bottom right of the input box to see the share of context used. When context nears capacity, Archer compacts it automatically.

![Response generation progress](../assets/user-guide/chat/generating.png)

The top of the session also provides **Chat** and **Trajectory** tabs. **Trajectory** is designed for debugging and displays detailed execution steps for the turn.

## Act on a Reply { #reply-actions }

Each reply has an action row below it:

![Reply action row](../assets/user-guide/chat/action-row.png)

| Action | Description |
| --- | --- |
| Copy | Copy the reply text. |
| Good response / Bad response | Submit feedback to help improve quality. |
| Fork | Start a new session from this reply without changing the original session. |
| Export | Export the reply as a Markdown file. |

The right side of the action row displays token usage (click to view the breakdown), duration, completion status with tool count, and relative completion time (such as `1m ago`). Image-generation turns also roll per-image costs into the session cost summary; see [Image Generation](image-generation.md).

!!! note
    If a reply fails (for example, exhausted quota, network timeout, or an interrupted upstream stream that produced no reply), Archer retries recoverable failures automatically. If the turn still fails, an explicit recovery notice appears in place of a blank reply so you can retry or switch models.
