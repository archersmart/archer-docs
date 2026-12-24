# Wiki FAQ


## Model not found or model unavailable

Open **Settings → Models** and verify that the provider, API Key, and model are added, enabled, and verified. Next, open **Settings → Wiki**, select that provider and knowledge maintenance model, and save. You can also test the connection in the Wiki list runtime settings.

## Parsing failed or document text is missing

Check the document parsing error in the job details first. Confirm that the file is intact and in a supported format, or that the web page is publicly accessible. Check your active parsing method, network connection, and MinerU service address and token. For scanned files or complex layouts, inspect the parsed text and side-by-side comparison. Adjust the source file or parsing method if needed, then retry from the interface.

## Parsing finished, but no knowledge pages were generated

Open the job details and check the model connection, quota, and error message for the knowledge generation stage. Once parsing succeeds, regenerating knowledge reuses the existing parsed output. Fix the issue and follow the on-screen option to retry or generate knowledge.

## Knowledge pages have content, but search cannot find them

Confirm that you are searching the right knowledge base with the right keywords, and check whether index updates failed. If you have edit permission, click **Rebuild index** on the Overview page. Rebuilding the index does not regenerate knowledge pages.

## Chat is not using the Wiki knowledge base

Confirm that the conversation belongs to a project linked to the target knowledge base with automatic retrieval enabled. Also confirm that you have read permission, the knowledge base is not archived, and Wiki is toggled on in the input box. To force retrieval for a single turn, prefix your question with `@wiki` and inspect the cited sources or notice.

## Knowledge base is invisible or action buttons are missing

Check the active workspace in the top-right corner, list filters, and archive status. The list shows only knowledge bases you have permission to access. Uploading, editing, sharing, and management each require specific permissions. Contact an administrator to adjust access.

## Content conflict or pending review proposals appear

Check the notice under **Needs attention** on the Overview page and open **Review proposals**. Compare the existing content with the proposed changes, then approve or reject accordingly. For complex recovery steps, back up affected content as instructed on screen and contact an administrator.

## Can I still use an archived knowledge base?

After archival, users with access can still view retained content, while project retrieval and new contributions pause. Administrators can restore it from the **Archived** list. Any aborted jobs must be retried manually.
