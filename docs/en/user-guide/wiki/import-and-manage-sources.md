# Manage Sources { #_1 }

## 1. Import files

You need Contributor or higher access to the target knowledge base, and the Wiki knowledge maintenance model must be configured.

1. Open the target knowledge base and click **Import source** in the top-right corner.
2. Confirm that **Import into** shows the target knowledge base. Select a **Destination folder** if you want to organize the files.
3. Click to choose files, or drag and drop files into the upload area. You can select multiple files at once.
4. Review your selected files and click **Start import**. Archer accepts the files and processes them in the background.
5. Track progress under **Source processing** on the **Overview** page. After processing finishes, open the sources and knowledge pages to verify content and citations.

![Import sources](../../assets/wiki/import-sources.png)

The upload area lists Markdown, PDF, Word, Excel, PPT, images, and web pages. Actual parsing quality varies by file content, parsing method, and runtime environment. Review parsed results carefully for scans, images, and complex layouts.

## 2. Import public web pages

1. Click **Import source**. Select the web page option, or paste a public web page URL in the dialog and confirm as prompted.
2. Choose a **Destination folder** and click **Start import**.
3. Check the result under **Source processing**. After processing finishes, open the source to verify the captured text.

Use public web pages that Archer can reach. Pages that require login or private permissions may fail to import.

## 3. Organize sources with folders

1. Switch to **Resources** in the left sidebar of the knowledge base.
2. Click **＋** next to **My sources**, select **New folder**, enter a name, and confirm.
3. Open **More actions** next to a folder or source. Depending on your permissions, you can select **Upload here**, **Rename**, **Move to**, or remove the item.
4. When you delete a folder, sources inside it move to **Unfiled**.

For example, an equipment maintenance knowledge base can use folders named "Equipment Manuals", "Maintenance Logs", and "Fault Cases".

## 4. View original files and parsed results

1. Select a file from the left source list to open its details.
2. Depending on the file type, view **Original**, **Parsed text**, or **Processing details**. Download the original file when available.
3. For supported PDFs, click **Linked** to open the side-by-side comparison view. The left pane shows the original page, and the right pane shows the parsed text. Click a locatable region or paragraph to jump to its match on the other side. You can also switch between **Markdown** and **JSON** views.
4. Click **Processing details** to view processing stages and execution records.

![Linked PDF parsing comparison](../../assets/wiki/parsed-source.png)

Cross-pane region highlighting works only when the parsed source includes location data.

## 5. Update and remove sources

With the required permissions, open **More actions** next to a source or task to reparse a source, generate knowledge, or regenerate knowledge. Reparsing processes the original file again. Generating knowledge reuses existing parsed text.

Administrators can select **Remove from list** on a source. Removing a source keeps generated summaries, entities, concepts, and citations. The original file and parsed text also remain available for traceability. If you need to change existing knowledge content, review the related knowledge pages as well.

Imported sources are shared according to the knowledge base permissions. Confirm the target knowledge base and sharing scope before you upload files.
