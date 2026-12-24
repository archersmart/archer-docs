# Columns

Columns are the basic unit of a semantic model. Every query builds on a model's columns and measures. You can use columns directly for grouping and filtering, and you can also reference them inside ad-hoc aggregation formulas (such as `sum(qty)`). Because of this, you do not need to predefine a [measure](measures.md) for every one-off total. In the Archer semantic model editor, manage columns in the **Columns** section.

## Manage columns { #columns }

1. On the **Semantic models** tab, click a modeled table's name or **Modeled** badge in the left table tree to open the editor on the right.
2. View or edit existing columns in the **Columns** section. To derive a new column from physical table fields, click **Add a column** at the bottom.
3. Click **Save and apply** in the top-right corner of the editor when finished.

![Columns editor](../../assets/data-access/semantic-modeling/modeling-list-editor-page.png)

**Field reference**:

| Field | Description |
| --- | --- |
| **Name** | Column name in the semantic model, referenced directly by measure formulas, joins, and queries. If a physical schema change invalidates a column, an invalid indicator appears next to its name. |
| **Expression / SQL mapping** | Defines how Archer reads or computes this column from the physical table. Leave blank to read the physical column of the same name, or enter a SQL expression to derive values or normalize enums, such as `coalesce(status, 'unknown')` or `amount * 1.13`. |
| **Type** | Column data type: **Text (`TEXT`)**, **Integer (`INT`)**, **Decimal (`DOUBLE`)**, **Boolean (`BOOLEAN`)**, **Date (`DATE`)**, **Timestamp (`TIMESTAMP`)**, or **Array (`ARRAY`)**. |
| **Business description** | Explains the column's business meaning, units, or allowed values (for example, `Source type (master schedule, production plan, picking plan, rep)`). Clear descriptions help AI understand questions and pick the right column. |
| **Primary key** | Marks the column as a unique row identifier for deduplication and [relation](relations.md) join validation. |

## Use columns in queries { #query }

After saving a model, test grouping, filtering, and time granularity in **Query preview**:

![Columns and time range in Query preview](../../assets/data-access/semantic-modeling/query-preview-dialog.png)

- **Grouping columns**: Select one or more columns in the **Dimensions** dropdown. You can search by column name and preview sample values.
- **Time granularity**: Only **Date (`DATE`)** and **Timestamp (`TIMESTAMP`)** columns support time granularity (day, week, month, and so on) and time range filtering.
- **Filters and time range**: Add conditions under **Filters** (such as `=` and `in`). Under **Time range**, pick a date or timestamp column and use presets such as **This month**, **Last month**, **Last quarter**, and **This year**. Then click **Preview SQL** or **Run the query** to check the output.
