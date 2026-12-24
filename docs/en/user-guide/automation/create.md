# Create Task { #_1 }

This guide uses "summarize project progress every Monday at 09:00" as an example.

## Prerequisites

- You are signed in to Archer and have write permission for the target project.
- A working model is configured.
- The project contains the files the task needs, and your account can access them.

## Create manually

![Automation tasks entry](../../assets/automation/entry.png)

*Click **New** on the Automation tasks page.*

![New automation task form](../../assets/automation/create-task.png)

*Enter the task name, instructions, and execution settings. Scroll down to configure result push and schedule.*

1. Open **Automation tasks** and click **New** to open the **New automation task** form. You can also open the menu next to **New** and select **Create manually**.
2. Enter a **Task name**, such as "Weekly project progress summary".
3. Enter the **Instructions**, for example:

   > Summarize the past week's progress, follow-up items, and risks using the existing files in this project. If the files do not cover a topic, label it "No information found".

4. Under **Run location**, select the target project and a model. You cannot change the project after creation, so confirm it before saving.
5. Choose a session mode and **Session permissions**. For a first task, select **Create and reuse a session** so you can review past results in one conversation.
6. Under **Schedule**, select **Weekly**, Monday, `09:00`, and your time zone.
7. To send results to a messaging platform, follow [Deliver to Channels](deliver-to-channel.md).
8. Check the schedule and time zone, then click **Create task**.
9. Find the task in the list, open its details, and check the next run time. Click **Run now** in the top right, then switch to **Task run history** to check the status and result.
10. To pause future scheduled runs, turn off the enable toggle in the task details. You can turn it back on later.

### How to choose form settings

| UI location | What to select | Example |
| --- | --- | --- |
| **Run location → Workspace** | Select the project the task belongs to. You cannot change it after creation. | Choose the project that stores the files you want to summarize. |
| **Session permissions** | Choose which actions the task can perform. | Choose **Read Only** to review files only. Choose **Workspace Write** to create or edit files in the project. |
| **Model** | Choose a configured, working model. | Pick a model that can handle your project work. |
| **Run location → Run location** | Choose the session that holds the results. | Choose **Create and reuse a session** to view results in one conversation. |

## Create in chat

1. Open a conversation in the target project and describe what you need. For example: "Every Monday at 09:00 Shanghai time, summarize this project's progress and follow-up items from the past week."
2. If Archer asks for missing instructions, timing, or time zone details, reply with the information.
3. After Archer confirms the task, open its details to check the rules. Edit the task if needed.

![Choose how to create a task](../../assets/automation/create-menu.png)

## Writing effective instructions

State the **source scope, action, time range, and output format**. For example: "Summarize project records from the past week in three sections: progress, risks, and action items." The task can only use files that it has access to.

For details on schedules and session options, see [Schedule & Session](schedule-and-session.md).
