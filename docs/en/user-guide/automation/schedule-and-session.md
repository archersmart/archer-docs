# Schedule & Session { #_1 }

## Choose a schedule

![Schedule configuration screen](../../assets/automation/schedule.png)

*Choose the repeat option, run time, and time zone. This example shows a one-time run.*

Choose a repeat option under **Schedule**:

- **Once**: Run one time on a specific date and time.
- **Daily**, **Weekly**, **Every other week**, **Monthly**: Repeat on the chosen days or dates.
- **Interval**: Repeat at a fixed time interval.
- **Custom (Cron)**: Define a detailed rule with a five-field cron expression. For example, `0 9 * * 1-5` runs at 09:00 on weekdays in the selected time zone.

After setting the schedule, select a **Time zone** and check the next run time. For example, choose the Shanghai time zone for China Standard Time. Recurring tasks can end on a date, end after a set number of runs, or continue without an end date. Manual runs with **Run now** do not count toward the scheduled run limit.

If a monthly task runs on day 29, 30, or 31, Archer skips months that do not have that date.

## After sleep or downtime { #offline }

The Archer backend must be running when a task is due. After your computer sleeps or the server stops and restarts, a recurring task runs one catch-up execution for the most recent missed occurrence. It then resumes its normal schedule. A one-time task runs its missed execution once. You can view earlier missed times in the **Run calendar**. After recovery, open **Task run history** to check results before starting a manual run.

## Choose a session

| Option | How it works | Best for |
| --- | --- | --- |
| **Create and reuse a session** | Creates a session on the first run and reuses it for later runs. | Viewing ongoing results in one conversation. |
| **Create a session for each run** | Starts a separate session for every run. | Keeping each run's work and context separate. |
| **Run in a specific session** | Selects an existing active session in the same project. | Receiving results inside an existing conversation. |

If the selected session is archived or unavailable, choose another active session before running the task.

## Choose session permissions

A task runs under its creator's account permissions and the chosen **Session permissions** preset. Match the preset to what the task needs. Choose **Read Only** to review files only. Choose **Workspace Write** when the task needs to create or edit files in the project. Higher presets such as **Full access** allow writing outside the project or running more authorized actions automatically. Confirm the task truly needs those permissions before choosing a higher preset.

Archer may skip actions that require separate approval or exceed allowed permissions. Check the task reply to see why Archer skipped an action.
