# Automation FAQ { #_1 }

## Why did my automation task not run at the scheduled time?

1. Open the task details and verify the enabled toggle, next run time, and time zone.
2. Open **Task run history** and check whether the scheduled date shows running, failed, skipped, or missed.
3. Verify that the Archer backend is running, the task creator still has access to the workspace and project, and the selected session is available.
4. Inspect the specific reason in the run record. To verify immediately, confirm no run is active and click **Run now**.

For catch-up rules after sleep or downtime, see [Schedule & Session](../user-guide/automation/schedule-and-session.md#offline).

## What should I do if a task fails or is skipped?

Open **Task run history** to inspect why the run failed or was skipped, then open the linked session for full details. Common checks include model availability, project and session access, and whether the task has sufficient permissions.

## The task ran, so why did it skip a specific action?

Check the skip reason inside the task reply. Some operations require separate confirmation or exceed the permissions of the task settings or its creator. Adjust permissions as needed or complete that step manually in the session.

## Why can I not select a bot for result delivery?

Confirm that you created the bot, the messaging platform supports result push, and the connection is enabled and available. Also confirm that you have sent the bot a direct message. After sending a direct message, click **Refresh connections** in the task form. The form displays why any bot cannot be selected.

## What should I do if result push fails?

Open that run record and check the task status and push status separately. If the task finished, open its session first to read the output. For a push failure, verify the bot connection and direct chat, then click **Push again**. If the prior push result was unconfirmed, check the messaging app first to see whether it already arrived.

## What is the difference between pausing and deleting a task?

Pausing stops future scheduled triggers while keeping the task and its run history. Deleting stops future triggers and removes the task's run history. Runs that are already registered continue, and existing sessions and replies remain intact.

## Can I generate a weekly research report?

Yes. Select **Weekly research report** under **Recommended** in Automation tasks, then fill in the topic, schedule, background material, and save directory. This task requires enabled web search, browser access, and public web page reading, plus the required project and tool permissions. After a run finishes, view and download the delivered Markdown report from the run history.
