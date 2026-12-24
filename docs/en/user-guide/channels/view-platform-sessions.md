# View Platform Sessions { #archer }

After you connect a messaging platform, you can chat with the bot on platforms such as Feishu. You can also return to Archer to view the matching sessions, questions, and answers.

## Where to find platform messages

1. Open Archer, click **Home** on the left, and expand the navigation sidebar.
2. Find **Platform Messages** and click its heading to expand it.
3. Find your IM project in the list, such as `admin-IM` in the screenshot below.
4. Expand the project and click a session marked with a Feishu, Slack, or other platform icon to view the conversation on the right.

![Platform message session in Archer](../../assets/channels/platform-session.png)

*Expand Platform Messages and your default IM project, then select a session to view questions and answers on the right. The selected session is from DingTalk, and other project names are hidden.*

## What an IM project is

**IM** stands for instant messaging, such as Feishu or Slack chat messages. `admin-IM` is the default messaging project that Archer creates on demand for the connection creator, where `admin` is the creator's Archer username. Other users see names matching their username, such as `<username>-IM`.

It collects default platform sessions and related files. Multiple bots connected by the same user in the same workspace can share one default IM project. Because of this, a single IM project can contain sessions from Feishu, Slack, and other platforms together.

**Default workspace** at the top of the page is your active workspace. `admin-IM` in the sidebar is a **Project** inside that workspace. Unless you pick another project, platform chats use your default IM project.

If you pick another project with chat commands, new messages go into a session in that selected project. After switching, subsequent messages run in a new session in the selected project, while the original session and history stay intact. See [Chat Commands](chat-commands.md) for project commands.

## Filter by project or session name

1. Next to the **Projects** heading in the left sidebar of Archer, click the magnifying glass icon (**Filter projects and sessions**).
2. Type a keyword from the project name or session title, such as `hello`.
3. Under **Platform Messages** in the filtered results, click the matching project and session. Platform icons next to sessions show their source platform.
4. Click **×** on the right side of the filter box to clear the filter and restore the full list.

This filter matches project and session names. Platform icons identify the message source.

## What if Platform Messages is missing

1. Next to the **Projects** heading in the Home navigation sidebar, click **View options**.
2. Under **Visibility**, confirm that **Show platform messages** is checked.
3. If a filter keyword is active, clear the filter first. Then expand **Platform Messages** and your IM project.
4. If the session still does not appear, confirm your active workspace, bot connection status, and access permissions. Then send a message on the platform and check again.

![Option to show platform messages](../../assets/channels/show-platform-messages.png)

*Check Show platform messages under View options.*

## Who can view sessions

Standard members can view projects and sessions they have permission to access. Workspace administrators and platform administrators can also view other members' default IM projects within their permission scope. Members sharing a session in a group chat or thread may share context and attachments. Check the participant scope before sending files.
