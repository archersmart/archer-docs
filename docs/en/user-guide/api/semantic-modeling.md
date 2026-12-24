# API Semantic Modeling

API semantic models live under **Data Management > Data Ingestion > Semantic models** inside data source groups tagged with `(API)`. After you connect an [API data source](index.md), Archer converts endpoints from its Swagger specification into semantic models. Each model documents an endpoint's business purpose, arguments, answer fields, read profile, and write approval policy. This helps AI understand and call business APIs accurately.

Main capabilities:

- Inspect API endpoint modeling status in the endpoint tree and generate semantic models in batches
- Edit read operation settings for query endpoints (return shape, argument and answer descriptions, and read profile)
- Edit write operation settings for mutation endpoints (action descriptions, approval policy, and argument and answer descriptions)
- Use **Generate / Enhance with AI** to fill in field descriptions and review proposals in **AI tasks**
- Export, bulk import, and delete API semantic models

## Page layout and model generation { #overview }

Open the **Semantic models** tab to view all discovered endpoints grouped under `<Data source name> (API)` in the left endpoint tree. Each endpoint shows a **Modeled** or **Unmodeled** badge.

- **Generate base models**: Select one or more unmodeled endpoints, or select the data source checkbox for the whole group. Click **Generate semantic models** in the top toolbar to build base models from the Swagger specification.
- **Generate / Enhance with AI**: Select endpoints and click **Generate / Enhance with AI**. AI fills in model descriptions, operation display names, and business descriptions for arguments and answer fields.

## Edit read operation models (query endpoints) { #read }

Click a query endpoint (such as the `GET` endpoint `v1_bom_headers`) in the left endpoint tree to open the read operation model editor on the right. Click **Save and apply** in the top-right corner when finished, or click **Discard edits** to revert unsaved changes.

![Edit read operation semantic model](../../assets/data-access/api-semantic-modeling/api-read-operation-editor-page.png)

**Configuration fields**:

- **Model description**: Explain when and why to use this endpoint in business terms so AI selects it accurately.
- **Read endpoint**:
  - **Endpoint identifier and return shape**: Displays the generated endpoint name and read-only HTTP method and path at the top. Use the dropdown on the right to specify what the operation returns: **One (one)**, **Many (many)**, or **Unset**.
  - **Display name**: Enter a readable business name for this query operation.
  - **Arguments**: Lists path parameters, query parameters, and request body fields. Add or refine the business description for each argument. For nested structures, expand the schema property tree below to document nested fields.
  - **Answer**: Lists returned response fields and their descriptions. Expand nested objects in the property tree to describe subfields.
  - **Read profile**: For paginated or time-filtered list endpoints, check the rows path (`rowPath`). Configure **Total count path**, **Page parameter**, **Page size parameter**, **Time field**, **Time start parameter**, **Time end parameter**, **Group-by parameter**, and **Group-by fields** as needed.

## Edit write operation models (mutation endpoints) { #write }

Click a mutation endpoint in the left endpoint tree, such as a `POST`, `PUT`, or `DELETE` endpoint like `post_v1_bom_headers`. The write operation (action) model editor opens on the right.

![Edit write operation semantic model](../../assets/data-access/api-semantic-modeling/api-write-operation-editor-page.png)

**Configuration fields**:

- **Model description**: Explain the business effect of this write action and any preconditions, such as ID generation rules or status constraints.
- **Actions**:
  - **Approval policy**: Select **No approval** or **Approval required** in the right-hand dropdown. When set to **Approval required**, AI asks the user to confirm in the session before calling the endpoint so business data is not changed by mistake.
  - **Display name**: Set a readable business name for the action.
  - **Arguments and Answer**: Review descriptions for request arguments, answer fields, and nested schema properties so AI passes accurate parameters.

## View AI tasks and review suggestions { #tasks }

After you start **Generate / Enhance with AI**, the task runs in the background. Click **AI tasks** in the top toolbar to view past tasks and pending suggestions.

![AI tasks and suggestion review dialog](../../assets/data-access/api-semantic-modeling/api-ai-task-history-dialog.png)

- **Task history and progress**: Lists tasks chronologically on the left with their status (**Completed**, **Interrupted**, **Failed**, or **Cancelled**) and progress count. Search by table, endpoint, or person.
- **Endpoint results**: Shows start time, starter, AI model, duration, and succeeded, failed, and pending counts on the right. Expand an endpoint row to view its processing steps. For manually edited models, new AI suggestions wait for review. Compare changes and apply or ignore each proposal, or use **Apply pending suggestions in dependency order** and **Retry unfinished tables**.

## Export, bulk import, and delete { #manage }

- **Export**: Click the export icon in the top-right corner of the editor to export the current API semantic model as a JSON file. Click **Export all** in the top toolbar to download models in the current scope as a ZIP archive for cross-environment migration.
- **Bulk import**: Click **Bulk import** in the top toolbar and choose an exported ZIP archive or multiple model JSON files. Click **Check import** first to review differences and pick overwrite or skip, then click **Import** to finish syncing.

![Bulk import semantic models dialog](../../assets/data-access/api-semantic-modeling/api-batch-import-dialog.png)

- **Delete model**: Click the delete icon in the top-right corner of the editor, confirm the model name in the dialog, and click **Delete**. Deleting removes only the semantic model and its modeling records. The API data source stays intact, and you can regenerate the model later from the left endpoint tree.

![Delete semantic model confirmation dialog](../../assets/data-access/api-semantic-modeling/api-delete-model-dialog.png)
