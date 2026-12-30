# Processing Status { #_1 }

Archer parses documents and generates knowledge pages in the background. Open **Overview** to see tasks for the knowledge base or **Resources** to check a specific document.

## Find a task

1. Open **Overview → Processing & to-dos → All tasks**. While Archer is generating the first knowledge pages, you can also click **View task progress**.
2. Find the file name under **Document parsing tasks**. Use **All statuses** to filter the list by status.
3. Click the task to open **Parsing details**.

![Document parsing tasks and the status filter in Overview](../../assets/wiki/tasks.png){ width="480" }

Under **Resources**, click the status beside a file name. You can also click **⋮** next to the document and choose **View progress** while the task is running or **Parsing details** at other times.

## Check the results

**Parsing stages** shows the status and duration of each stage, including document parsing, knowledge generation and saving pages. After indexing finishes, the **Save pages** row shows **Searchable**. Click the page count next to **Knowledge generation** for details. When usage data is available, expand **Model usage** to see the calls and usage for this run.

![Completed parsing stages, durations and generated knowledge pages](../../assets/wiki/job-details.png)

Click **Parsed text** in the **Document parsing** row to check the extracted text. Once the task finishes, click a title under **Generated knowledge pages** to [open the page and check its citations](read-and-explore.md).

## Resume or retry a task

Contributors can retry or cancel their own tasks for importing sources or saving answers. Editors can also manage other members' tasks. Check **Parsing details** to see which stage failed and why, then choose the appropriate action.

| Status or message | What to do |
| --- | --- |
| Queued, Parsing, Generating knowledge | Wait for the task to finish. To stop it, click **Cancel parsing**. |
| Waiting to retrieve parsing results | Click **Retrieve results again** to fetch the original MinerU task results without uploading the file again. |
| Paused | Follow the instructions to resolve the issue, then click **Continue job** to return the task to the queue. |
| Interrupted, Cancelled | Check where processing stopped and follow the prompt to reparse or retry knowledge generation. |
| Parsing failed | Check that the file opens or the web page is public and that the parser is available. Click **Reparse** to retry with the current parsing settings. |
| Parsed | Archer has extracted the text. Check that a knowledge maintenance model is configured, then ask an editor to click **Generate knowledge**. |
| Knowledge generation failed | Check the model connection and quota. Click **Retry knowledge generation** to reuse the parsed text. |
| Some knowledge pages failed | Check the affected pages and failure reasons. Click **Retry failed pages**, then **Retry failed pages only**. Published pages remain available. |
| Search index update failed | With edit access, select **… → Reindex** in the upper-right corner and click **Rebuild index** to refresh the search and link indexes. |

To reparse a completed document and update its knowledge pages, an editor can open **Resources** and select **⋮ → Rebuild knowledge** next to the document. Review the model and usage information, then click **Confirm rebuild**. Archer keeps previous parsing results and citations.

After retrying, return to **Overview → Processing & to-dos → All tasks** to check the result. If the issue persists, see the [Wiki FAQ](../../help/wiki-faq.md).
