# Semantic Modeling Overview { #_1 }

The **Semantic models** page under **Data Management > Data Ingestion > Semantic models** maps physical database tables into business language. You define dimension columns, metric formulas, and table joins here. Once models are in place, AI can answer business questions using consistent definitions, such as "completion rate by production line last quarter".

Connect your data sources on the **Data Ingestion** tab first. See [Databases Overview](../data-sources/index.md).

## Core concepts { #core }

SQL semantic modeling centers on three building blocks:

- **[Columns](dimensions.md)**: The basic unit of a semantic model. Maintain column names, SQL mappings, data types, business descriptions, and primary keys under **Columns**. Columns control how queries group and filter data, and they can also appear directly inside aggregation formulas.
- **[Measures](measures.md)**: Business metric formulas and reusable custom aggregation templates under **Measures**. Measures define how Archer calculates key metrics.
- **[Relations](relations.md)**: Model-to-model entity connections under **Joins**, viewed and reviewed in the **Graph** view. Relations define how Archer joins data across tables.

## Page layout { #overview }

The page offers two views: **List** and **Graph**. It opens in **List** view by default.

![Semantic modeling main page](../../assets/data-access/semantic-modeling/modeling-list-editor-page.png)

- **Left table tree**: Groups tables by **Data source > Database > Table**. Search by table name and sort by modeling status or name. Each table displays a **Modeled** or **Unmodeled** badge. Select tables to generate models in batches. The bottom bar shows the selected table count and provides **Select unenhanced** (hold Shift and click to select a range of visible tables).
- **Right editor**: Click a modeled table's name or **Modeled** badge to open its semantic model. Edit the model description, [Columns](dimensions.md), [Measures](measures.md), and [Relations](relations.md). Click **Save and apply** in the top-right corner to save changes, or click **Discard edits** to revert unsaved edits.
- **Top toolbar**: On the left are **Generate semantic models** and **Generate / Enhance with AI** for selected tables. On the right are **Export all**, **Bulk import**, **AI tasks** (with a pending review badge), and **Refresh**.

## Quickstart workflow { #workflow }

Follow these four steps to turn business tables into usable semantic models:

1. **Generate base models**: Select tables and click **Generate semantic models** to scaffold base models from physical schemas and keys.
2. **Generate or enhance with AI**: Click **Generate / Enhance with AI** so AI writes business descriptions, suggests measures, and discovers table joins.
3. **Refine core settings**: Open each model, check its [Columns](dimensions.md), [Measures](measures.md), and [Relations](relations.md), and click **Save and apply**.
4. **Verify with Query preview**: Click **Query preview** at the top of the editor to check metrics and joins without writing SQL.

## Generate semantic models { #generate }

Generate base models directly from table schemas and primary/foreign keys without calling AI. This is useful when you want to scaffold the structure first.

1. Select one or more tables in the left table tree. Select a data source or database checkbox to pick the entire group.
2. Click **Generate semantic models** in the top toolbar.
3. When generation finishes, Archer shows how many models were created and how many already-modeled tables were skipped.

## Generate / Enhance with AI { #ai }

Let AI read table schemas to fill in business descriptions, suggest measures, and propose joins. For unmodeled tables this generates new models, and for existing models this enhances them.

1. Select target tables and click **Generate / Enhance with AI** in the top toolbar. You can also open one model and click **Enhance with AI** in the editor header to process only that table.
2. In the **AI generate / enhance** dialog, confirm the scope (data sources and table list) and check the AI model. The model is fixed when the task starts, so configure a default AI model for your workspace first.
3. Add constraints in **Business instructions** if needed, such as "use English descriptions, express amounts in USD, and infer only supported relationships". Descriptions and display labels follow the app language by default (English when the UI is in English), and business instructions can specify another language.
4. Click **Start task**. The task runs in the background with a live progress card in the bottom-right corner. You can view and edit other models while it runs. Click **View task and suggestions** on the card to open task details at any time.

![AI generate / enhance dialog](../../assets/data-access/semantic-modeling/start-ai-modeling-dialog.png)

**Application rules**: Models without manual edits apply automatically after validation passes. Models with manual edits are never overwritten automatically. Instead, AI proposals enter the pending review queue for you to review table by table.

## View AI tasks and suggestions { #tasks }

Click **AI tasks** in the top toolbar (or **View task and suggestions** in the progress card) to open the task dialog.

![AI tasks dialog](../../assets/data-access/semantic-modeling/ai-task-history-dialog.png)

- **Left task history**: Lists all AI tasks in chronological order. Search by table name, model, or person. Each item displays its status (**Completed**, **Partially failed**, **Failed**, **Cancelled**, or **Interrupted**) and processed count (`Processed N/M`).
- **Right task details**: Shows the start time, starter, AI model, duration, counts of processed, succeeded, failed, and pending tables, and the business instructions entered at launch.
- **Table results**: Lists one row per table. Expand a row to view processing steps and suggestion counts (annotations, new measures, new joins). For tables with pending suggestions, open **Review changes** to compare **Baseline** against **AI suggestion**, then choose **Apply table suggestion** or **Ignore suggestion**.
- **Batch apply**: Click **Apply pending suggestions in dependency order** to apply all pending suggestions according to table dependencies.
- **Retry and cancel**: After a task finishes, click **Retry unfinished tables** to adjust business instructions and rerun. You can cancel a running task at any time while keeping completed suggestions.

## Query preview { #preview }

After saving a model, use **Query preview** to test measures, dimensions, and joins without writing SQL.

1. Click **Query preview** in the editor header to open the dialog.
2. Select the [measures](measures.md) to query on the left. You can also enter a temporary custom formula with an alias.
3. Choose grouping [columns](dimensions.md). For date or timestamp columns, you can pick a time granularity such as day, week, or month.
4. Add filters, a time range (with **This month**, **Last month**, **Last quarter**, and **This year** presets), ordering, and a row limit if needed.
5. Click **Preview SQL** to inspect the generated SQL. Click **Run the query** to execute it on the data source and view result rows and duration on the right.

![Query preview dialog](../../assets/data-access/semantic-modeling/query-preview-dialog.png)

The right pane always shows both the full SQL and the SQL for each metric so you can verify definitions. If you leave the row limit blank, the server applies its default cap.

## Export and bulk import { #import-export }

Migrate semantic models across environments, such as from staging to production.

- **Export**: Click the export icon in the editor header to export the current model as a JSON file. Click **Export all** in the top toolbar to download models in the current scope as a ZIP archive.
- **Bulk import**:
  1. Click **Bulk import** in the top toolbar to open the dialog.
  2. Click **Choose files** and pick one exported ZIP archive or multiple model JSON files. You cannot mix both in one import.
  3. Click **Check import**. Archer matches data sources and compares differences without changing existing models.
  4. Review the check summary (new, to update, to decide, unchanged, failed). For existing models with different content, choose **Overwrite** or **Skip** per model, or click **Overwrite all** / **Skip all**. Failed items list their validation errors.
  5. Click **Import**. Archer shows the result for each model when the import finishes.

![Bulk import dialog](../../assets/data-access/semantic-modeling/batch-import-dialog.png)

## Delete a semantic model { #delete }

1. Click the delete icon in the editor header.
2. Confirm the model name in the dialog and click **Delete**.

![Delete semantic model confirmation](../../assets/data-access/semantic-modeling/delete-model-dialog.png)

Deleting removes only the semantic model and leaves the physical table in your data source untouched. You can regenerate a model for that table later on the **Semantic models** tab.
