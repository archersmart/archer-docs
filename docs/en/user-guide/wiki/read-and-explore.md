# Knowledge & Graph { #_1 }

To check the book club’s registration deadline, search for the registration page, then open its citation to verify the time in the original notice.

## Search documents and knowledge pages

1. Open **Book Club Wiki**. Click the magnifying glass at the top and enter `registration` in **Search documents and knowledge…**.
2. Choose **Knowledge pages** to see what Archer compiled or **Documents** to find the original file. You can filter documents by file type.
3. Click a result to open the page or document.

![Registration search results in Book Club Wiki](../../assets/wiki/search.png)

Search covers the current knowledge base. Starting from **Resources** selects **Documents** by default. Starting from **Wiki** selects **Knowledge pages**. Choose **All** to see both. The **Wiki** search filter matches only the current knowledge base’s name and description.

## Browse by topic and verify sources

Open the **Wiki** tab. In the sidebar, **Knowledge** groups entities and concepts by folder. For example, Qinghe Bookstore is an entity, and the waitlist policy is a concept. **Summaries** lists one summary per source. The sidebar search box searches both tabs.

1. Under **Knowledge**, open **Book Club Registration**. Click the folder name below the title to locate the page in the sidebar.
2. Click a citation in the text or a file under **Sources** to check the deadline. From a summary, click **View original file**.
3. Click a page under **Related knowledge** to read more.

![Book Club Registration with its folder, related pages and sources](../../assets/wiki/knowledge-page.png)

With edit access, switch to **Tree view** under **Knowledge**, click **New folder**, enter a name and press `Enter`. To move a page, drag it to the destination folder and confirm. The folder menu lets you create subfolders, rename folders and change their order.

When an administrator deletes a knowledge folder, Archer permanently deletes its subfolders and knowledge pages. The original documents remain available.

## Explore connections in the graph

Select **Graph → Overview** to see the entire graph. From a knowledge page, click **Show in graph** at the top right to focus on that page’s connections.

![The full graph for Book Club Wiki](../../assets/wiki/knowledge-graph.png)

- Click a node to read its page on the right. Click a line to see the relationship between two pages and its sources.
- Double-click a node to enter **Explore** and see its immediate connections. Hold `Shift` and click other nodes to expand their connections.
- Use **Filter** to narrow the graph by page type, relationship or status. Switch to **Topics** to browse by subject.

## Edit a page and restore a version { #history }

With edit access, open an entity or concept page and click **Edit knowledge page** at the top right. Change the title or Markdown text, check **Live preview** and click **Save**. The page shows its new version number.

1. Click **Version history** at the top right and select a version.
2. Choose **Full page** to read that version or **Compare** to see changes line by line between two versions.
3. To restore an older version, select it and check the version number on the button. In the example below, click **Restore v2**, then **Restore**. This requires edit access.

![Version history comparing the current v3 with v2](../../assets/wiki/page-history.png){ width="660" }

Restoring creates a new version and keeps the previous one in the history. Archer skips unavailable references and images. If all the sources cited by a version have been deleted, you can only preview that version.

Click **Retention** to see which versions Archer keeps. Deleting a page or its last source also deletes its version history.

## Review knowledge conflicts { #conflicts }

If the registration notice and event calendar list different attendance limits, open **Overview → Processing & to-dos**. The number on **Overview** counts pending conflicts. Members with edit access can resolve them.

Click **Review** next to **Conflicts** to see the disputed claim and the two sources.

![Expanded conflict showing the registration limit and locations in both sources](../../assets/wiki/review-conflict.png)

1. Click **Review** next to the claim. Compare excerpts A and B with the **Suggested resolution**.
2. Click **Accept suggestion** if it is accurate. To change it, click **Edit resolution**, revise the text and click **Accept edited resolution**. To keep the existing content, click **Reject**.
3. Check the outcome under **Reviewed**. After you accept a resolution, Archer updates the related pages in the background.

![Two source excerpts and a suggested resolution in Review proposals](../../assets/wiki/conflict.png)

To read a full document, click its name in the conflict list. Click **View knowledge conflict** in the preview to return to the review.

If an update failed, return to **Processing & to-dos**, click **View** on the conflict card and choose **Retry affected pages**. When the card shows **No conflicts**, click **View** to open the review history.

If a saved chat answer conflicts with an existing page, open the same review list. Compare **Existing knowledge** with **Proposed content**, then choose **Approve exact proposal** or **Reject**. Only administrators can review proposals that delete pages.

## Check links and citations

Open **More actions → Check** at the top right of the knowledge base. **Lint findings** lists broken links and citation issues. Click a page under **Linked from** to read the surrounding text.

With edit access, review the selection for each missing destination. Choose a replacement page, **Remove link and keep text** or **Skip for now**. Check the totals, then click **Repair links** to apply the selected changes to all referring pages. Archer checks the links again.

If a generated page is missing from search, first [check its processing status](tasks-and-troubleshooting.md). If the index update failed, an editor can choose **More actions → Reindex** and confirm with **Rebuild index**. This refreshes the search and graph indexes while keeping page content intact.
