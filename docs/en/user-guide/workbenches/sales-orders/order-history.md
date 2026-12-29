# Order History { #order-history }

In **Smart sales → Sales orders → Order history**, coordinators and administrators search orders written through Archer, export Excel ledgers, inspect before-and-after field diffs, and launch repeat or edit flows with full order context carried back into chat.

## Switch Between Order Ledger and Individual Writes { #dual-views }

Use the segmented switch at the top left to toggle between two views:

- **Order ledger** (default): One row per order, grouped by **ERP source + order number** to display the latest summary, total quantity, write-count badge (such as `2 writes`), and latest outcome. Identical order numbers across different ERPs stay separate and never collide.
- **Individual writes**: One row per external write attempt, listing every create, update, delete, failed, or rejected call for auditing and troubleshooting.

![Order history: Order ledger view](../../../assets/workbenches/sales-orders/orders-ledger.png)

![Order history: Individual writes view](../../../assets/workbenches/sales-orders/orders-writes.png)

## Filter and Export to Excel { #filter-and-export }

1. Fill in or select filters in the top bar:
   - **Order no.**: Search by exact or partial order number.
   - **Order summary**: Search by customer name, fabric, or color code.
   - **Operator** (admins only): Filter by workspace member.
   - Click **Expand** for additional filters: **Delivery date** range, **Operation time** (`Today`, `7 days`, `30 days`, or custom date range), and **Status** (`All outcomes`, `Succeeded`, `Submission issues`, `Failed`, `Rejected`).
2. Click **Query** to apply filters or **Reset** to clear them. When the filter bar is collapsed, active filters stay visible as removable chips.
3. Click column headers to sort, and switch page size (`20`, `50`, or `100` rows per page) in the footer.
4. Click **Export** in the top right to download the filtered rows as an Excel (`.xlsx`) workbook including dynamic business fields, ERP system, write count, latest changes, operator, and timestamp.

## Inspect Order Details and Field Diffs { #order-detail-diff }

Click any row in **Order history** (or click an order number in **Overview** or a chat result card) to open the order detail modal:

![Order detail modal with before-and-after field diff](../../../assets/workbenches/sales-orders/orders-detail-diff.png)

- **Left write timeline**: Lists every write for that order (same ERP source and order number) in reverse chronological order with status indicators and line IDs. Click any entry to inspect that write snapshot.
- **Changes**: For update writes, highlights field-level additions and removals (**Before → After**), computed strictly against the previous write for the same ERP source, order number, and order line.
- **Order lines**: Merges order lines with line IDs, a **Current** badge on the active line, quantity, and a **Total quantity** summary pill.
- **Unchanged fields / Record fields**: Displays the remaining business fields recorded on that write.
- **Technical details (Debug mode only)**: When **Debug mode** is enabled in **Settings → General**, collapsible **Endpoint and action** and **Request and response** JSON sections appear with copy buttons.

## Repeat or Edit From History { #repeat-or-edit }

From the top of the order detail modal, carry the order directly back into **Order entry** without retyping order numbers or fabric specs:

- **Repeat or add a line**: Opens **Order entry** prefilled with `@Order/<orderNo>` and the original ERP source so you can specify additional lines or quantities before sending.
- **Change date or quantity**: Opens **Order entry** prefilled with an update prompt, then follows the standard confirmation draft and approval flow.

!!! note "Multi-ERP source locking"
    When multiple ERPs are connected, repeat and edit actions lock onto the order's original ERP source. If an admin has removed that ERP from Sales orders, historical records remain readable within your permissions, but new drafts cannot be written to that source.

## Visibility Scope { #visibility }

- **Regular workspace members**: View only their own order ledger, individual writes, and details. The **Operator** filter and column are hidden.
- **Workspace admins / Platform admins**: View records for all members in the current workspace, with operator filtering and export.

## Next Steps { #next-steps }

- Enter a new order in chat: [Order entry](enter-orders.md)
- Check delivery reminders and submitted-without-edits metrics: [Sales Orders Overview](index.md)
