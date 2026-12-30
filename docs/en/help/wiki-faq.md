# Wiki FAQ

## Why can’t I find a knowledge base or an action?

Check the workspace at the top right. Clear the search box in **Wiki** and select **All**. Look under **Archived** for archived knowledge bases. If you still cannot find it, ask an administrator to check [your access](../user-guide/wiki/members-and-management.md).

The label on each card shows your access level. Importing sources requires contribution access. Editing pages requires edit access. Only administrators can delete sources or manage permissions.

## What if the Wiki maintenance model is missing?

Click **Runtime** in the Wiki list to check the general settings. If only one knowledge base reports a problem, ask an administrator to open **… → Knowledge base settings** on its card and check for a custom model. Verify that the model is enabled and has passed validation, then [select the knowledge maintenance model and save](../user-guide/wiki/configure-models-and-parsing.md).

## Why did parsing fail or miss some content?

1. Open **Overview → Processing & to-dos → All tasks** and click the file name. Check the error in **Parsing details**. Make sure the file opens normally or the web page is publicly accessible.
2. For MinerU, ask an administrator to verify the service address, API token and connection. If the status is **Waiting to retrieve parsing results**, click **Retrieve results again**.
3. If a PDF is missing scanned pages or charts, open it in **Resources** and click **View parsed text**. Use **Linked** when available to compare the text with the PDF. If the PDF needs image recognition, ask an administrator to check [multimodal processing](../user-guide/wiki/configure-models-and-parsing.md).

After fixing the settings, click **Reparse** for a document that failed to parse. For a document that already has knowledge pages, an editor can choose **Rebuild knowledge**.

## Why are there no knowledge pages after parsing?

**Parsed** means Archer has extracted the text. Ask an editor to open **Parsing details** and click **Generate knowledge**. If the status is **Knowledge generation failed**, check the model connection and quota, then click **Retry knowledge generation**. If only some pages failed, you can [retry just those pages](../user-guide/wiki/tasks-and-troubleshooting.md).

## Why can’t I find a generated page in search?

Check the knowledge base, click the magnifying glass at the top and enter a keyword. Choose **All** and clear any file type filter. If you still cannot find the page, check the document under **Overview → Processing & to-dos → All tasks**. If the index update failed, an editor can select **… → Reindex** at the top right. Existing page content stays intact.

## Why isn’t chat using Wiki?

Check which project the conversation belongs to. Click **… → Project Wiki** next to the project name. Make sure the knowledge base is linked, **Project automatic retrieval** is on and the knowledge base is active. Check that you have read access and that the message box shows **Wiki on**.

To require a search for this turn, type `@wiki` and a space before the question. If the answer still lacks evidence, search the knowledge base directly and check the matching documents and pages. See [Projects & Chat](../user-guide/wiki/use-in-projects.md).

## What if two sources disagree?

Open **Overview → Processing & to-dos** and click **Review** next to **Conflicts**. Click **Review** on the relevant item to compare both excerpts. Editors can accept, edit or reject the suggestion. Archer updates related pages in the background after acceptance. See [Review knowledge conflicts](../user-guide/wiki/read-and-explore.md#conflicts) to check progress or retry failed updates.

## Can I get back an earlier version?

Open the page and click **Version history** at the top right to see retained versions. Editors can [compare and restore versions](../user-guide/wiki/read-and-explore.md#history). Deleting the page or its last source also deletes its history.

Deleting a document folder also deletes the documents inside it. To reorganize them, use [Move to folder](../user-guide/wiki/import-and-manage-sources.md).

## Can I still use an archived knowledge base?

Members can still read content their permissions allow. Archiving stops ongoing processing and project retrieval. Members cannot import new sources or save chat answers while the knowledge base is archived. An administrator can [restore the knowledge base](../user-guide/wiki/members-and-management.md) from **Archived**. Retry interrupted tasks manually.
