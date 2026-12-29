# Form Settings { #form-settings }

**Form settings** lives under **Smart sales → Sales orders → Form settings** and is visible only to platform admins and current workspace admins. Use it to define order form fields, bilingual display names, required/read-only rules, and AI extraction guidance applied to confirmation draft cards, the **Edit draft** panel, and **Order history** details.

## Prerequisites { #prerequisites }

- **Workspace admin** or **Platform admin** permissions for the current workspace.
- To import fields from an ERP write endpoint, connect at least one enabled API data source in [Setup](setup.md) first.

## Create a Form { #create-form }

1. Open **Smart sales → Sales orders → Form settings** to review existing workspace forms, descriptions, field counts (total, visible, required), and any **unlabeled** warnings.
2. Click **New form** and choose how to start:
   - **Blank form**: Start with an empty field list and add fields manually.
   - **From API**: Name the form and open **Generate fields from an API** immediately to pull parameters from an assigned ERP write endpoint.
3. Enter a **Form identifier** (unique in the workspace, using lowercase letters, digits, and dashes, such as `sales-order`) and a **Form name** (such as `Sales order`), then click **Create**.

## Import or Edit Fields { #manage-fields }

Click **Configure** next to any form in the list to open its field editor.

![Form settings field editor](../../../assets/workbenches/sales-orders/form-settings-editor.png)

### Import Fields From an ERP Write Endpoint { #import-from-api }

1. Click **Import from API** in the toolbar.
2. Select an assigned **Data source** and write **Endpoint** (`POST`, `PUT`, `PATCH`, or `DELETE`).
3. Select the parameters to import (existing fields are skipped automatically, and internal keys such as `id`, `line_id`, and `created_at` are unchecked by default), then click **Add N fields**.

### Add or Edit Field Properties { #edit-field }

Click **Add a field** or **Edit** on a row to configure each field:

| Property | Description |
| --- | --- |
| **Field key** | Exact parameter key expected by the ERP API payload. |
| **Display name** | Human-readable label shown in order cards, the draft editor, and order details. Supports separate Chinese and English labels that follow the active UI language. |
| **AI guidance** | Formatting rules, code conventions, or unit hints (for example, `Keep the trailing period in codes like XH01.`) used by Archer when extracting values from messages, Excel files, or screenshots. |
| **Type** | Supports `Text`, `Number`, `Date`, `Long text`, and `Select` (dropdown options are populated dynamically from ERP master data during order entry). |
| **Required / Read-only / Visible** | Controls mandatory validation before submission, auto-filled read-only fields, and visibility in order forms. Inline switches in the table also let you toggle **Visible** and **Required** directly. |

### Reorder and Filter Fields { #reorder-and-filter }

- Drag the handle on the left of any row (or focus it and press the Up/Down arrow keys) to reorder fields in confirmation cards.
- Use the search box and filter pills (**All**, **Visible**, **Unlabeled**) to focus on fields that still need labels or guidance.

## Generate Bilingual Display Names With AI { #generate-labels }

When importing technical parameter names from an ERP spec (such as `cust_cd` or `etd_date`), you can fill display names in bulk:

1. Click **Generate names with AI** in the toolbar.
2. Archer scans only unnamed fields (up to 200 per batch) and uses the workspace's default chat model to propose both Chinese and English display names.
3. Review or adjust any suggested name in the preview table, then click **Apply to draft**.
4. If more than 200 fields were unnamed, run the action again after applying the first batch.

## Preview and Save { #preview-and-save }

1. Click **Preview** in the header to open **Order form preview** and inspect the layout of enabled fields. Click any field inside the preview to jump straight to editing it.
2. Click **Edit form details** to update the form display name or description.
3. Click **Save** to apply your changes. Leaving the page with unsaved changes prompts you to **Save and continue**, **Discard changes**, or **Keep editing**.

!!! note "Shared forms and minimum visibility"
    Multiple ERPs can share the same form in [Setup](setup.md#step-order-form). A form must have at least one **Visible** field to be selectable for order entry.

## Next Steps { #next-steps }

- Bind the configured form to an ERP: [Setup](setup.md#step-order-form)
- Maintain customer shorthand and master-data conventions: [Memory management](memory-management.md)
