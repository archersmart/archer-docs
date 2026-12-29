# Sales Orders FAQ { #sales-orders-faq }

## Why can I not see Setup, Form settings, or Memory management? { #admin-only-views }

Those three areas are available only to **Platform admins** and **Workspace admins** of the current workspace. Regular workspace members see **Overview**, **Order entry**, and **Order history** under **Smart sales → Sales orders**. Ask a workspace admin to connect ERPs, edit form fields, or manage team memory rules.

## Why does Order history show only my own orders? { #member-order-scope }

The Sales orders workbench scopes business records by role. Regular members see only their own order metrics, delivery dates, and history records. Workspace admins and platform admins can view records across the entire workspace and filter or export by operator.

## Can I still view order history or ask questions before Setup is complete? { #incomplete-setup-behavior }

Yes. When an ERP connection, required order action, or order form is missing, Archer blocks external writes to that ERP without locking out the rest of the workbench. You can still inspect **Overview** and **Order history** within your permissions and ask questions in **Order entry** chat.

## Why can an existing draft not be submitted after switching ERPs? { #switch-erp-draft }

To prevent cross-ERP miswrites, every order draft is bound to the target ERP identity and permissions active when it was generated. Switching the session's target ERP—or having an admin remove the original ERP—blocks the old draft and never silently reroutes it to another ERP. Select the intended ERP and ask the assistant to generate and confirm a new draft before approval.

## Will identical order numbers across two ERPs collide? { #duplicate-order-number }

No. Archer records the ERP source identifier alongside the order number and groups **Order ledger** rows and **Changes** diffs strictly by **same ERP source + same order number + same order line**. When multiple ERPs are connected, lists and detail modals also badge each order with its ERP name.

## Why is a form disabled in Setup → Order form? { #unselectable-form }

An order form must have at least one field set to **Visible**. Empty forms and forms whose fields are all hidden cannot be bound in **Setup → Order form**. Open [Form settings](../user-guide/workbenches/sales-orders/form-settings.md), add or enable at least one visible field, and save.

## How is Submitted without edits calculated? { #accuracy-calculation }

**Submitted without edits** tracks all orders reviewed and submitted through confirmation draft cards. Orders confirmed without changing card values count as **Without edits**; orders where a coordinator changed any field (such as quantity, delivery date, or color code) before submitting count as **With edits**. Click the metric card in **Overview** to inspect each order and its edited fields.

## Why can Archer not read an uploaded order screenshot? { #vision-model-required }

If the active chat model does not support vision natively, an admin must configure a default vision model under **Settings → Models** so Archer can parse uploaded order screenshots and handwritten photos. See [Model Configuration](../user-guide/models.md).

## Why is there no "Add rule" button in Memory management? { #no-add-rule-button }

Sales memory rules are distilled primarily from real order-entry corrections (with **Auto-learn** enabled, editing a shorthand mapping or binding on a draft card feeds structured rules automatically). To add rules manually in bulk, click **Raw memory** in the top right and edit the project memory Markdown document; see [Memory management](../user-guide/workbenches/sales-orders/memory-management.md).
