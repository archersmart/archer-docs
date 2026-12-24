# Manage Tasks { #_1 }

## View tasks and run results

![Automation task run calendar](../../assets/automation/run-calendar.png)

![Automation task run history list](../../assets/automation/run-history.png)

*Select **Task run history** in the task details and scroll down to view each run and its push status.*

1. Open **Automation tasks** and find your task in **Task views**.
2. Open the task details. Check task settings under **Rules**, or select **Task run history** to view the run calendar and run records.
3. Check the run status in **Task run history**, then open the linked session or result for details.

![Task rules and linked conversation](../../assets/automation/task-session.png)

| Status | Meaning and next step |
| --- | --- |
| **Running** | The run is still in progress. Check back later. |
| **Completed** | Archer generated a reply. Open the linked session to read it and check if Archer skipped any steps. |
| **Failed** | Open the run record and session. Follow the message to check the model, project, and permissions. |
| **Skipped** | The run did not start. Check the reason in the record, such as an active previous run or revoked creator access. |
| **Missed** | The calendar marks a missed scheduled time. Check whether a catch-up run completed after recovery. |

Archer tracks push status separately from task run status. If a task shows **Completed** but you did not receive the message, see [Deliver to Channels](deliver-to-channel.md#delivery-status).

## Run now

Open the target task and click **Run now**. This starts a manual run so you can test your instructions and results. The task's scheduled rules stay active.

![Run now button and task toggle](../../assets/automation/task-controls.png)

## Edit, pause, and resume

- **Edit**: Open the task details, update the instructions, schedule, or session settings, and save your changes. You cannot change the task's project after creation.
- **Pause**: Stops future scheduled triggers. Runs already registered continue until finished.
- **Resume**: Re-enable the task after you restore permissions and run conditions. If a one-time task's scheduled time has passed, update the time first.

Regular members manage tasks they created. Administrators can view tasks within their permission scope and use **Emergency pause** to stop another user's future scheduled runs when needed.

## Delete a task

Deleting a task stops future triggers and removes its run history. Already submitted runs continue to finish. Linked sessions and replies stay in session history. Confirm what you need to keep before deleting a task.
