# Sales Orders Overview { #sales-orders-overview }

The **Sales orders** workbench lives under **Industry Workbenches → Smart sales → Sales orders**. It gives sales coordinators, order clerks, and sales managers a single workflow from pasting customer messages, Excel sheets, or screenshots through draft verification, approval-gated ERP writes, delivery reminders, audit history, and one-click repeat orders.

## Roles and Views { #roles-and-views }

When you expand **Smart sales → Sales orders**, both the sidebar submenu and the top tab bar show the views available to your role:

| View | Visible to | Purpose |
| --- | --- | --- |
| **Overview** | All workspace members | Track order counts, submission issues, submitted-without-edits rate, delivery dates, and recent orders |
| **Order entry** | All workspace members | Paste customer messages or upload Excel files/screenshots, verify drafts, and submit to ERP after approval |
| **Order history** | All workspace members | Search and export **Order ledger** or **Individual writes**, compare field diffs, and start repeat or edit flows |
| **Form settings** | Platform admin / Workspace admin | Define order form fields, localized display names, required/read-only rules, and AI guidance |
| **Memory management** | Platform admin / Workspace admin | Maintain structured **Field mapping** and **Binding** memory rules in Table or Graph view |

Only platform admins and current workspace admins see the **Setup** button (the gear icon on the **Sales orders** sidebar row and the **Setup** button on the right side of the top navigation bar).

!!! tip "Pin to the left rail"
    Hover over the **Sales orders** row under **Industry Workbenches → Smart sales** and click the pin button to pin **Sales orders** directly to the main left navigation rail.

## Explore the Order Overview { #overview-dashboard }

Opening **Sales orders** lands on **Overview**, summarizing order volume, delivery risk, and team activity for the workspace (or for your own account if you are a regular member).

![Sales orders overview dashboard](../../../assets/workbenches/sales-orders/overview-dashboard.png)

### Key Metrics Strip { #kpi-strip }

Four clickable KPI cards sit at the top of the page:

- **Orders today**: Distinct orders with writes today. Click to open **Order history** filtered to today.
- **Orders (7 days)**: Distinct orders handled over the last 7 days (multiple writes to the same order count once). Click to inspect the 7-day list.
- **Submission issues today**: Failed or rejected writes today. Highlights in red when above 0; click to jump directly to **Individual writes** filtered to failed and rejected attempts.
- **Submitted without edits**: Share of reviewed orders submitted directly from confirmation cards without manual edits. Click the card to open the breakdown modal comparing **Without edits** and **With edits** (showing which fields changed), and click any order number to inspect its full record.

![Submitted without edits breakdown modal](../../../assets/workbenches/sales-orders/overview-accuracy-dialog.png)

### Recent Orders, Delivery Dates, and Team Activity { #overview-sections }

- **Recent orders**: Lists recently handled orders (tagged with ERP name badges when multiple ERPs are connected). Use **Find an order number** in the card header for quick lookup, or click any row to inspect lines and write history.
- **Delivery dates**: Displays an interactive delivery calendar highlighting upcoming dates. The default window is 14 days and can be changed to `7 days`, `14 days`, `30 days`, or a custom `1–90` days. Click a calendar date to filter orders due that day, or click **Automate** to prefill a scheduled [Automation task](../../automation/create.md) for the active delivery window.
- **Team activity · 7 days (admins only)**: Shows top operators by order count over the last 7 days. Click any operator to filter **Order history** to that person.

!!! note "Data visibility scope"
    Regular workspace members see only their own order metrics, delivery dates, and history records. Workspace admins and platform admins see all workspace activity and can filter by operator.

## When Setup Is Incomplete { #incomplete-setup }

If no ERP is ready yet, the workbench keeps existing history and chat accessible rather than locking the entire screen:

- **Admins** see a three-step progress banner (**Connect ERP → Order actions → Order form**) with a **Setup** button.
- **Members** see an **Order entry is not set up yet** notice, can click **Open chat** to ask questions, and retain read access to their existing order history.

## End-to-End Workflow { #end-to-end-flow }

1. **Admin completes setup**: Connect ERP API sources, select order actions, and assign an order form in [Setup](setup.md).
2. **Admin refines forms and memory**: Adjust field labels, AI guidance, and customer shorthand rules in [Form settings](form-settings.md) and [Memory management](memory-management.md).
3. **Coordinators enter orders**: Paste customer text or upload Excel/screenshots in [Order entry](enter-orders.md), review the draft card, and approve the write.
4. **Track, audit, and repeat**: Inspect before/after field diffs, export Excel ledgers, or launch repeat/edit flows from [Order history](order-history.md).
