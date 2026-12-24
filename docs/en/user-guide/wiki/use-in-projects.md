# Projects & Chat { #_1 }

## 1. Link projects

Linking projects requires administrator permissions. The knowledge base and the project must belong to the same workspace.

You can also click **...** next to a project name in the sidebar. Select **Project Wiki** to view and manage its knowledge sources.

1. Open the knowledge base and select **Linked projects** in the left sidebar.
2. Click **Link project**, choose the target project from the list, and confirm.
3. Return to the linked projects list and check the automatic retrieval status for that project. Use the switch to turn automatic retrieval on or off as needed.

You can also click **Project associations** on a knowledge base card in the Wiki list to open the linked projects dialog.

![Open project associations from the knowledge base list](../../assets/wiki/library-project-entry.png)

![Select a project to link](../../assets/wiki/select-project.png)

One knowledge base can link to multiple projects so everyone uses the same shared content. Updates to the knowledge base appear in every linked project. Project associations define available knowledge sources, but members still need Read access to the knowledge base.

Turning off automatic retrieval for one project affects only that project. Removing an association stops future retrieval in that project while keeping the knowledge base sources and historical citations.

## 2. Use Wiki in project conversations

1. Open a project that has a linked knowledge base. Open an existing session or start a new one.
2. Check the **Wiki** toggle near the input box. When it is on, Archer can retrieve from enabled, unarchived knowledge bases linked to the project that you have permission to read.
3. Ask a specific question, such as: "Based on the Equipment Maintenance Knowledge Base, summarize the pre-start inspection steps and list the sources."
4. Review the Wiki sources or citations in the answer and open the original document to verify them.

The toggle applies to all subsequent messages. If Archer shows **Wiki unavailable**, check that the project has a linked knowledge base, that automatic retrieval is on, and that you have Read access.

### Override Wiki for a single message

Type `@` in the input box. When **Wiki · Search Wiki** appears, click it or press Tab to select it.

![Search Wiki suggestion after typing @](../../assets/wiki/wiki-mention-menu.png)

After you select it, type your question. For example:

![Asking a question with @wiki](../../assets/wiki/wiki-mention-example.png)

- Type `@wiki What should I check before starting the equipment?` to require Wiki search for this turn.
- Type `@wiki off Polish this paragraph...` to turn off Wiki for this turn.

Both commands apply only to the current message. `@wiki` requires an available project knowledge base. If Archer lacks enough evidence, check the notice and refine your question or add more sources.

## 3. Save an answer back to Wiki

1. Click the **Save to Wiki** icon below a useful answer.
2. In the dialog, choose a target knowledge base where you have write access. Review the visible linked projects and sharing scope, then click **Save to Wiki** to submit.
3. Check the capture status. If the answer conflicts with existing knowledge, Archer does not overwrite it directly. Go to **Needs attention** / **Review proposals** on the Wiki **Overview** page to compare and confirm the change.

![Save answer to Wiki dialog](../../assets/wiki/capture-to-wiki.png)

Capturing an answer saves only the reply text. It does not copy original files or grant access to source libraries. The saved content follows the target knowledge base permissions. You can also ask Archer in chat to save knowledge. If multiple writable knowledge bases exist, follow Archer's prompt to choose a destination. To learn how Wiki feedback combines with long-term memory and Skills for organizational self-improvement, see [RSI Self-Improvement](../rsi-self-improvement.md).
