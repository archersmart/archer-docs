# Deliver to Channels { #_1 }

Archer can send automation task results to your messaging platform bot after each run finishes. Currently supported platforms are **Feishu, DingTalk, WeCom, and Slack**.

This guide uses "push a weekly project progress summary to Feishu every Monday" as an example.

## Prerequisites

1. Connect and enable a Feishu bot **that you created** in Archer, and confirm its status is **Connected**. See [Connect Feishu](../channels/connect-feishu.md).
2. Send one direct message to that bot in Feishu so Archer records the push destination.
3. Prepare the target project and a working model.

> By default, Archer delivers results to the bot's most recent direct chat. If multiple people share one bot, confirm who sent the latest direct message before setting up the task. Existing tasks with a saved direct chat address keep using that address. Switching to another bot connection uses the new bot's most recent direct chat.

## Create and test result push

![Enable result push and select a bot](../../assets/automation/delivery.png)

*Turn on Result push and choose a bot in the task details. Bot names are hidden in this screenshot.*

1. Open **Automation tasks** and click **New** to open the task form.
2. Enter the task name and instructions. Select the run location, model, and session mode.
3. Set **Schedule** to every Monday at `09:00` and select your time zone.
4. Turn on **Result push**, then select your bot under **Push bot**. If you just sent a direct message, click **Refresh connections**.
5. Check the task settings and click **Create task**.
6. Open the task details and click **Run now**.
7. After the run finishes, check the push status in **Task run history**. Open your Feishu direct chat to confirm the message arrived.

When a run succeeds, the message includes the task title, reply, and deliverable report files. When a run fails or is skipped, Archer sends a short notice. Actual content depends on the run outcome.

## Check and retry pushes { #delivery-status }

1. Open **Automation tasks**, select the task, and open **Task run history**.
2. Check the run result and push status. **Completed** means the task generated a reply. **Pushed** means Archer confirmed delivery.
3. If the task shows **Completed** but displays **Push failed**, check that the bot is enabled, connected, and has a valid direct chat address. Then click **Push again** in the run record.
4. Check the chat before clicking **Push again**. If confirmation stopped after sending, the platform may already have delivered the message.

## Follow up after delivery

After you receive a pushed message, your direct chat stays bound to its previous session. To ask follow-up questions about the task result, send the `/session id:...` command included in the pushed message. That switches your chat to the task session. To switch back to another session, send `/sessionlist` and then `/session <number>`, or send `/ls` and then `/go <number>`.
