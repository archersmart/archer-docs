# Relations

Relations define join paths (`JOIN` in SQL) between semantic models. With relations in place, AI joins tables automatically across models. For example, it can calculate work order output grouped by production line name even when those fields live in separate tables.

## Configure joins { #joins }

Manage joins manually in the **Joins** section at the bottom of the model editor:

1. Open the starting model for the join (for example, the production work orders table) and expand **Joins** at the bottom.
2. Click **Add a join**, then search for and select the target model in the dropdown. You can join models in the same database or across databases within the same data source.
3. Configure the **Join conditions** by selecting the local column and target column pair, such as `orders.customer_id = customers.id`. Click **Add pair** if the two tables join on multiple columns.
4. Click **Save and apply** in the top-right corner. Archer validates that the target model and columns exist when saving.

## View and review in the Graph view { #graph }

Switch to the **Graph** view at the top of the page to inspect the join network across all models in a data source.

![Relation graph view](../../assets/data-access/semantic-modeling/relation-graph-view.png)

### Browse and filter the graph

- **Switch scope**: Select a data source and database (or **All databases**) at the top. Summary counters next to the selectors display the number of models, relations, and cross-database related models.
- **Filter relation status**: Use the toolbar filters to show **All relations**, **Applied**, **Pending suggestions**, or **Ignored suggestions**.
- **Line legend**:
  - **Solid line**: Applied join saved in the model.
  - **Dashed line**: Pending join suggested by AI.
  - **Dotted line**: Physical foreign key reference from the database (turn on the **Physical foreign keys** toggle in the top-right corner to view).
- **Focus and canvas controls**:
  - Click any table node to highlight its connected edges and view its description and columns in the right-hand **Model details** drawer. Drag node headers to reposition them, and press `Escape` to close the drawer.
  - Turn on **Only selected table and neighbors** in the top-right corner to show only the selected table and its one-hop neighbors when inspecting large schemas.
  - Use **Fit view**, **Rearrange**, or expand the graph controls (**Find a model**, **Zoom in**, **Zoom out**, **Refresh**) to navigate the canvas.

### Review AI-suggested joins

After you run [Generate / Enhance with AI](index.md#ai), newly discovered joins appear as dashed lines in the graph:

1. **Review one join**: Click a dashed line to open the **Relation details** drawer on the right. Check the **Join conditions** (local column = target column), **Cardinality** (such as `many_to_one`), and proposal summary. Click **Review and apply** to accept the join, or click **Ignore suggestion** to dismiss the current suggestion version.
2. **Batch review**: Click **Review and apply** in the top-right toolbar to open the review dialog. Select the new joins to accept and click **Apply selected joins**. Batch apply writes only the selected joins and leaves other pending model changes untouched.

> If either model in a join has unsaved edits or is not yet applied, Archer prompts you to save or apply those models first.
