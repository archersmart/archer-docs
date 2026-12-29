# Setup { #sales-setup }

This guide walks platform admins and current workspace admins through **Sales orders · Setup** to connect one or more ERP API data sources, select order actions, and bind an order form so workspace members can start entering sales orders.

## Prerequisites { #prerequisites }

- **Workspace admin** or **Platform admin** permissions for the current workspace.
- The REST / Swagger (OpenAPI) base URL and credentials for each ERP system you want to connect. If a source is not registered yet, you can jump to **Data Ingestion** directly from Step 1; see [API Overview](../../api/index.md) for connection fields.
- Each ERP API must expose at least a **Find orders** (query) endpoint and a **Create order** endpoint. Adding, updating, or deleting order lines are optional.

## Open the Setup Modal { #open-setup }

Any of these admin-only entry points opens the same **Sales orders · Setup** modal (and remains available after setup so you can add ERPs or adjust mappings anytime):

- The gear icon (**Setup**) on the **Smart sales → Sales orders** sidebar row.
- The **Setup** button on the right side of the Sales orders top navigation bar.
- The **Setup** button on the incomplete-setup guide in **Overview** or the notice banner in **Order entry**.

## Step 1: Connect ERP { #step-connect-erp }

Choose which enabled API data sources are assigned to the **Sales orders** workbench.

1. Review the list of enabled API data sources and their connection badges (**Connected**, **Untested**, or **Check connection**).
2. If your ERP is not listed yet, click **Add API source** to create and configure it under **Data Ingestion**, then return here.
3. For any source showing **Untested** or **Check connection**, click **Test connection**. Once it shows **Connected**, select its checkbox. You can assign multiple ERPs.
4. Click **Save and continue**. Archer re-verifies connection status before saving the assignment.

![Setup Step 1: Connect ERP](../../../assets/workbenches/sales-orders/setup-erp-sources.png)

!!! note "Disabled data sources"
    Sources disabled in **Data Ingestion** are excluded from setup. Enable and test them there first before assigning them to Sales orders.

## Step 2: Configure Order Actions { #step-order-actions }

Confirm which semantic models handle order lookups and writes for each connected ERP.

1. If multiple ERPs are connected, pick the target ERP in the top **Select ERP** dropdown. Each ERP displays its current readiness state (**Ready**, **Set up order actions**, or **Select an order form**).
2. Review **Required actions** (both are required to pass this step):
   - **Find orders**: Used to look up existing orders and context (a generic customer lookup cannot replace an order lookup).
   - **Create order**: Used to create a new sales order.
   If multiple candidate models match an action, pick the right one in the dropdown.
3. Configure **Optional actions** as needed: **Add line**, **Update line**, and **Delete line**. Set any unused capability to **Off**; endpoints missing from the ERP spec appear as **Unavailable**.
4. If required or optional endpoints do not have semantic models yet, click **Set up missing actions (N)** to generate only the missing models on demand without overwriting existing ones. Click **Show API details** to verify underlying HTTP methods and paths.
5. Click **Save and continue**.

![Setup Step 2: Order actions](../../../assets/workbenches/sales-orders/setup-order-actions.png)

## Step 3: Select Order Form { #step-order-form }

The order form controls which fields, display names, and required checks appear in confirmation cards and the draft editor.

1. Confirm the active target ERP at the top of the modal.
2. Assign a form in either of two ways:
   - **Select an existing form**: Pick a configured workspace form from the dropdown (multiple ERPs can share one form). Empty forms and forms with zero visible fields cannot be selected.
   - **Create form from API**: Click **Create form from API** to import parameters from the ERP's **Create order** endpoint, enter a DNS-safe form identifier (lowercase letters, digits, and dashes), and optionally run **Generate names with AI** to fill bilingual labels.
3. Check the read-only **Form preview** area below to verify the visible fields and layout.
4. Click **Save and close**. If you connected more than one ERP, switch ERPs at the top and repeat Steps 2 and 3 for each ERP.

![Setup Step 3: Order form](../../../assets/workbenches/sales-orders/setup-order-form.png)

## Independent Saving and Multi-ERP Readiness { #independent-readiness }

- **Step-by-step persistence**: Each step saves independently. Closing the modal or cancelling the current step keeps previously saved steps intact; reopening resumes from your actual saved state.
- **Per-ERP readiness**: When multiple ERPs are assigned (for example, a domestic ERP and an export ERP), connection status, order actions, and form selection are validated independently per ERP. If ERP A is ready while ERP B is missing a create model, users can still submit orders to ERP A while writes to ERP B stay blocked with a clear hint.
- **Non-blocking degradation**: Incomplete setup never locks out the workbench. Members can still view **Overview** and **Order history** within their permissions and ask questions in **Order entry** chat.

## Next Steps { #next-steps }

- Fine-tune field order, types, and AI extraction guidance: [Form settings](form-settings.md)
- Enter and verify your first order: [Order entry](enter-orders.md)
- Review write approval policies or endpoint field comments: [API Semantic Modeling](../../api/semantic-modeling.md)
