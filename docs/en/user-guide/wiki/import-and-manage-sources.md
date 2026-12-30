# Manage Sources { #_1 }

Contributors can import files and public web pages. Before importing, check the [knowledge maintenance model](configure-models-and-parsing.md) and [who can access the knowledge base](members-and-management.md).

## Import files or public web pages

1. Open the target knowledge base, such as **Book Club Wiki**, and click **Import source** in the upper-right corner.
2. Check the knowledge base name under **Import into**. Select a **Destination folder**, or use **Unfiled** if you haven't created any folders yet.
3. Click **Upload files** and choose `Book Club Registration.md`, or drag multiple files into the dashed box.
4. Check the file names and click **Start import**. Once Archer confirms submission, open **Overview → Processing & to-dos → All tasks** to [track progress](tasks-and-troubleshooting.md).

![Choose a destination folder, upload files or enter a public URL](../../assets/wiki/import-sources.png){ width="664" }

To import a web page, click **Web link** in step 3, paste the full public URL and press `Enter` or click **Use URL**. Article links import a single page. Documentation sites and homepages trigger a site-wide import. Check the scope, then click **Start import**. Pages that require sign-in may fail to import.

Under **Resources**, an entire site appears as one source named after its domain. Open **Parsing details** for the site and check each page under **Imported pages**. If the import pauses at the batch limit, click **Resume import** to continue with the remaining pages.

You can upload Markdown, plain text, HTML, PDF, Word, Excel and PowerPoint files, as well as PNG and JPEG images.

### Handle duplicate files

If you see **Duplicate file** or **Same name, different content**, check the existing document's name and folder.

- Choose **Keep both** to import the file as a separate document.
- Choose **Replace** to save changed content as a new version. If the content is identical, Archer reparses the existing document. Replacing a file requires edit access. Wait for any current processing to finish first.
- Click **Cancel** for a single file. For a batch, click **Skip this file** to continue with the rest.

## Find and organize sources

Open **Resources** at the top of the knowledge base. Select a folder on the left to see documents in that folder and its subfolders. Search by file name or click **Filter** to narrow the results by file type, parsing status, source or update time.

![Folders and the list of documents in the selected folder under Resources](../../assets/wiki/documents.png)

### Create a folder

1. With edit access, click the folder icon with a plus sign next to **Folders**.
2. Enter a **Folder name**, such as `Event Schedule`, and choose the parent folder under **Create in**.
3. Click **Create folder**. When the folder appears on the left, click **Import source** in the upper-right corner to import files into it.

Hover over a folder and click **…** to select **New subfolder**, **Rename** or **Reorder sibling folders**.

### Move or download multiple documents

In **List view**, select the checkboxes next to the documents. In **Card view**, click **Bulk actions** first. To select a range, select the first document, then hold `Shift` and select the last one.

- Click **Download ZIP** at the bottom to download the original files grouped by folder.
- With edit access, click **Move to folder**, choose a **Destination folder** and click **Move**. Open the destination folder to verify the move.

## Check the original and related knowledge pages

1. Under **Resources**, click a file name to preview the original on the right.
2. Click **View parsed text** to check the extracted text. Click **Back to original** to return to the file.
3. In the upper-right corner of the preview, select **… → View related knowledge**. Open a generated summary or knowledge page to check its content and citations.

![Original book club registration document and the option to view parsed text](../../assets/wiki/parsed-source.png){ width="600" }

Choose **… → Download original** to save a copy or **… → Add to chat** to discuss the source in a conversation.

For a parsed PDF, click **Linked** to see the original page on the left and the Markdown or JSON on the right. If the parsed text includes location data, click a region or paragraph to locate its counterpart in the other pane.

## Delete documents or folders

**Deletion is permanent.** Deleting a folder also deletes all its subfolders and documents. Move any documents you want to keep out of the folder first.

Archer deletes all versions of the selected documents, their tasks and any knowledge pages based exclusively on them. Pages with other sources remain available, and Archer updates their citations.

Administrators can delete documents and folders under **Resources**.

- For one document, select **⋮ → Delete document** next to its name.
- For multiple documents, select them and click **Delete selected** at the bottom.
- For a folder, hover over it and select **… → Delete folder**.

Review what the confirmation dialog lists and click **Delete**. Archer runs the deletion in the background. When you receive the completion notice, check the document list.
