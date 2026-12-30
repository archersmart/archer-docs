# Projects & Chat { #_1 }

Several projects can share a knowledge base. Once an administrator links a project, members with [read access](members-and-management.md) can look up information and check sources in project conversations.

## Link a knowledge base to a project

Platform and workspace administrators can link a knowledge base and a project in the same workspace.

1. Open **Wiki** in the sidebar. On the **Book Club Wiki** card, click the project count at the bottom right, for example **0 linked projects**.

    ![Linked project count on the knowledge base card](../../assets/wiki/library-project-entry.png){ width="420" }

2. Select **Weekend Book Club** from the project list and click **Link project**.

    ![Selecting Weekend Book Club in Linked projects](../../assets/wiki/select-project.png){ width="640" }

3. Check that **Weekend Book Club** appears in the list with **Automatic retrieval enabled**.

If the knowledge base is already open, go to **Overview**, click **Manage** next to **Linked projects**, then click **Link project**. You can also open **… → Knowledge base settings → Linked projects** from the top right.

## Manage a project’s knowledge sources

Click **… → Project Wiki** next to the project in the sidebar to open **Project knowledge sources**. You can also click the project name under **Linked projects** on **Overview**. Administrators can choose **Manage association** in the **Linked projects** dialog.

- Click **Associate Wiki**, select the knowledge bases and click **Associate Wiki** to save. To create a new one, click **Create and associate**.
- Toggle **Project automatic retrieval** for a knowledge base. The change applies from the next turn and affects only this project.
- Click **Unlink** next to a knowledge base and confirm to stop retrieval from it. The knowledge base and previous citations remain available.

![Automatic retrieval enabled for Book Club Wiki in Project knowledge sources](../../assets/wiki/project-retrieval.png)

## Look up knowledge in chat

1. Open or start a conversation in **Weekend Book Club**.
2. Check the Wiki toggle next to the message box. With **Wiki on**, Archer can search linked knowledge bases where retrieval is enabled and you have read access. Switch to **Wiki off** to disable automatic retrieval for this conversation.
3. To require a search for one message, start it with `@wiki` and a space. Try `@wiki When does book club registration close? Please cite the source.`
4. Click a citation in the answer. Check the passage under **Wiki sources** and click **View original file** to verify it.

![Wiki on and a question starting with @wiki in project chat](../../assets/wiki/wiki-mention-example.png)

Use `@wiki off` before a message to skip Wiki for that turn. Neither command changes the conversation’s saved preference.

If you see only a crossed-out book icon, click it to check project links and retrieval settings. Confirm that the knowledge base is active and you have read access.

## Save an answer to Wiki

1. Check the answer, then click the **Save to Wiki** bookmark below it.
2. Choose an active knowledge base linked to the project where you have contribution access. Check who can read the saved answer before sharing it.
3. Click **Save to Wiki**. When the operation finishes, the tooltip changes to **Saved**. If it shows **Conflict pending**, go to **Overview → Processing & to-dos** in the destination knowledge base and click **Review** to [resolve the conflict](read-and-explore.md#conflicts).

![Choosing a destination in Save to Wiki](../../assets/wiki/capture-to-wiki.png){ width="480" }

Archer saves only the answer. The original files stay in the source knowledge base and require separate access. You can also ask Archer to save knowledge in chat. If several destinations are available, choose one when prompted. See [RSI Self-Improvement](../rsi-self-improvement.md) for how saved answers work with memory and Skills.
