# Order Entry { #enter-orders }

In **Smart sales → Sales orders → Order entry**, coordinators paste customer messages or emails, upload Excel sheets or order screenshots, or reference previous orders to repeat or adjust them. Archer extracts order details using ERP master data and project memory, presents a confirmation draft for review, and writes to the target ERP only after human approval.

## Prerequisites { #prerequisites }

- A workspace admin has completed [Setup](setup.md) for at least one ERP (connection, order actions, and order form).
- A chat model is configured for the workspace. If you plan to upload handwritten photos or chat screenshots and your chat model does not support vision natively, ask an admin to configure a default vision model under **Settings → Models**; see [Model Configuration](../../models.md).

## Select the Target ERP { #select-target-erp }

Use the **Select ERP** dropdown above the composer to confirm which ERP system will receive the order:

- **Single ready ERP**: Selected automatically in every new session.
- **Multiple ready ERPs**: Select the target ERP explicitly when starting a new session. ERPs with incomplete setup appear disabled with their missing step noted.
- **Per-session scope**: Your ERP choice stays pinned to the current session when you return to it, but is never carried over automatically into a new session.

## Three Ways to Start an Order { #input-methods }

1. **Paste customer text**: Paste a WeChat message, email, or call note directly into the composer and send.
2. **Click 「Upload order file」**: Located above the composer, this accepts Excel workbooks (`.xlsx`, `.xls`, `.csv`) and order images/screenshots (multiple files supported) and automatically inserts the matching extraction prompt.
3. **Click 「Find or repeat an order」**: Inserts the `@Order/` mention picker scoped to the active ERP so you can select an existing order number for a repeat order, line addition, or edit.

## Review the Confirmation Draft and Memory References { #review-draft-card }

Archer parses customer, fabric, color, quantity, and delivery date against ERP master data and project memory, then displays an inline **Order confirmation draft** card.

- When team conventions match the message, a **Memory references (N)** bar appears beneath the reply. Click any chip to view the raw memory entry; admins can also click **Open in memory management** to jump directly to that rule.
- If required details are missing or conflict with an existing memory convention, Archer asks a clarifying question before preparing the draft.

![Order entry chat with confirmation draft card](../../../assets/workbenches/sales-orders/entry-chat-draft-card.png)

### Edit Draft Fields in the Side Panel { #edit-draft }

To adjust fields before submitting:

1. Click **Edit** on the confirmation card to open the **Edit draft** form panel in the right dock.
2. Track completion via the required-fields progress counter at the top, or toggle **Required fields only** to focus on mandatory items. Date values and required fields are validated before submission.
3. Click **Send to assistant** to generate an updated confirmation card. Repeated manual corrections can be distilled automatically into candidate [memory rules](memory-management.md) when auto-learning is enabled.

![Edit draft side panel](../../../assets/workbenches/sales-orders/entry-draft-edit.png)

## Approve the Write and Verify the Result { #approve-and-verify }

1. Once the draft looks right, click the confirm button on the card.
2. Writes always pass through safety guardrails: Archer displays a human approval prompt (governed by [Session Permissions & Approvals](../../session-permissions.md) and the API semantic model's approval policy) showing the target ERP, action, and key parameters.
3. After approval, Archer executes the ERP write and returns a read-only result receipt card.
4. Click the order number on the receipt card to preview order lines and write history inline, or click **Open in order history** to inspect the full ledger.

## Switching ERPs and Miswrite Safeguards { #target-safeguards }

Before both draft confirmation and actual ERP execution, Archer re-checks the original target ERP identity and your current access:

- **Switching target ERP**: If you switch the session's target ERP after a draft was generated, the old draft is blocked with a prompt to regenerate and confirm a new draft for the selected ERP.
- **Revoked or unavailable ERP**: If an admin removes or disables the original ERP before confirmation or during approval, Archer blocks the stale draft and **never** falls back silently to another ready ERP. Existing order history stays readable within your permissions.

## Next Steps { #next-steps }

- Audit writes, inspect field diffs, or launch repeat orders: [Order history](order-history.md)
- Improve recognition of customer shorthand and contacts: [Memory management](memory-management.md)
- Troubleshoot missing permissions, forms, or write errors: [Sales Orders FAQ](../../../help/sales-orders-faq.md)
