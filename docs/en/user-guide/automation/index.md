# Automation Tasks Overview { #automation-overview }

Automation tasks let Archer run saved instructions on a schedule. You can also run them manually at any time. For example, Archer can summarize project progress every Monday, compile daily production exceptions, or generate weekly research reports.

## Common use cases

- **Recurring summaries**: Compile daily production line exceptions, or summarize weekly project progress and open items.
- **Recurring research**: Generate a weekly research report on a chosen topic.
- **Scheduled actions and reminders**: Save instructions for Archer to run at a set time, or start a manual run immediately.

Tasks can run inside Archer alone. To receive results in a messaging platform, turn on **Result push** and select a supported bot.

## Before you begin

Sign in to Archer. Confirm that you have write permission for the target project and at least one working model configured. Prepare the project files the task needs, and check that your account can access them. Scheduled runs require the Archer backend to be running at the scheduled time. For message delivery, connect a supported platform bot and send it one direct message first.

## What a task includes

- **Task name and instructions**: State what Archer must do and what the result must include.
- **Run location and model**: Choose the project the task belongs to and the model to use.
- **Schedule**: Set a one-time or recurring schedule and a time zone.
- **Session and permissions**: Decide where Archer saves results and what permissions the task can use.
- **Result push**: Optional. Send run results to a supported messaging platform bot.

## Getting started

1. Confirm that a working model and the target project are ready.
2. Open **Automation tasks** and click **New**.
3. Fill in the task details and schedule. Save the task, then click **Run now** to test it.
4. Check the run status and results in **Task run history**.

You can also ask Archer to create a task inside a project conversation. Follow the prompts to provide the task instructions, schedule, and time zone.

## Working with messaging channels

For example, you can receive a project progress summary in Feishu every Monday. First connect a Feishu bot and send it one direct message. Next create an automation task with your summary instructions and schedule. Turn on **Result push** and select that bot. After the task runs, check the result and push status in **Task run history**, or read the message in your Feishu direct chat. For full steps, see [Deliver to Channels](deliver-to-channel.md).

Scheduled runs require the Archer backend to be running at the scheduled time. The task creator must also keep access to the target project and session. See [Create Task](create.md) for details.
