# Memory Management { #memory-management }

**Memory management** lives under **Smart sales → Sales orders → Memory management** and is visible only to platform admins and current workspace admins. It surfaces customer shorthands, product mappings, and contact bindings stored in the Sales workbench's [Project memory](../../project-memory.md) as a structured table and interactive knowledge graph so the team can verify and refine conventions centrally.

## How Memory Rules Are Created { #how-rules-are-created }

Memory rules grow out of real order-entry workflows rather than an empty "Add rule" form:

1. **Auto-learning from draft corrections**: With **Auto-learn** enabled, when coordinators correct a mapping or confirm a convention on an [Order entry](enter-orders.md) draft card, Archer automatically distills structured rules with updater attribution and timestamps.
2. **Editing raw memory**: Admins can click **Raw memory** in the top right to edit the underlying Markdown document directly when bulk-adding or reorganizing rules.

Structured rules fall into two kinds:

- **Field mapping**: Maps spoken shorthand or aliases to canonical ERP values (for example, mapping a customer's informal fabric nickname to an ERP specification).
- **Binding**: Connects a person, store, or customer name to a canonical entity or code (for example, binding a contact name to a customer, or a customer to its ERP customer code).

## Table View: Browse and Edit by Category { #table-view }

The page opens in **Table** view. The **Category** rail on the left groups rules dynamically by field name and relation name, with counts for **All rules** and each category.

![Memory management: Table view](../../../assets/workbenches/sales-orders/memory-table.png)

- **Search**: Filter by customer, subject, shorthand alias, or target value in the search bar.
- **Edit a rule**: Click **Edit** on any row:
  - **Field mapping** rules let you switch between **Manual** editing and **Match from API**. With **Match from API**, pick an ERP source and endpoint to search live customer or product master data directly and avoid typos; Archer re-verifies the selected master-data entry before saving.
  - **Binding** rules let you edit the subject, relation, and bound target value with a live preview of the canonical memory line.
- **Delete a rule**: Click **Delete** and confirm to remove the convention from project memory.
- **Conflict protection**: If another admin or background learning updated project memory while you were editing, Archer reloads the latest version on save and prompts you to re-apply your change safely.

## Graph View: Explore Entity Relationships { #graph-view }

Switch to **Graph** in the top-right segmented toggle to explore how customers, contacts, shorthand aliases, and ERP target values connect across all categories.

![Memory management: Knowledge graph view](../../../assets/workbenches/sales-orders/memory-graph.png)

- **Filter and search**: Filter by rule type (**Binding**, **Field mapping**) or entity role (**Hub**, **Subject**, **Target**), or search nodes by name.
- **Explore connections**: Click any node to open the right inspector listing linked rules, click **Focus neighborhood** to isolate direct connections, or click **Locate in table** to jump back to that exact row in **Table** view.
- **Zoom and fullscreen**: Use the canvas controls to zoom in/out, fit the graph, or inspect dense networks in fullscreen.

## Auto-Learn Toggle and Raw Memory { #learning-and-raw }

- **Auto-learn**: Toggle at the top right to control whether draft corrections and conversations keep feeding new rules into the Sales project memory. Turning it off pauses new automatic updates without deleting existing rules.
- **Raw memory**: Opens the full Markdown project memory viewer/editor along with current byte usage and injection budget.

## Trace Memory Usage in Chat { #trace-in-chat }

Whenever Archer applies stored conventions during [Order entry](enter-orders.md#review-draft-card), a **Memory references (N)** bar appears below the reply. Click a chip to inspect the exact raw line; admins can click **Open in memory management** to jump directly to and highlight that rule here.

## Next Steps { #next-steps }

- Understand how cross-session memory budgets and gates work: [Project Memory](../../project-memory.md)
- Test your updated conventions in live order entry: [Order entry](enter-orders.md)
