# Setup { #equipment-setup }

This guide walks workspace admins through **Equipment → Setup** to complete **Register devices**, **Connect online data**, and **Configure monitoring**, plus optional maintenance responsibilities and equipment Wiki manuals.

## Prerequisites { #prerequisites }

- **Workspace admin** or **Platform admin** permissions for the current workspace.
- An equipment list (`.xlsx` spreadsheet, or a connected database / read-only API data source with a semantic model).
- For live telemetry and alarms, assign your SCADA, time-series, or operational data source to **Equipment management** under **Data Ingestion** and model the relevant tables or endpoints; see [Databases Overview](../../data-sources/index.md) and [Semantic Modeling Overview](../../semantic-modeling/index.md).
- To deliver alert notifications to Feishu, DingTalk, WeCom, or Slack chats, connect the channel bot first and send a message from the target chat; see [Channels Overview](../../channels/index.md).

## Explore the Setup Modal { #setup-overview }

Click the gear icon beside **Equipment** in the sidebar or **Setup** at the top right of the business pane. A three-step progress bar (**Register devices → Connect online data → Configure monitoring**) sits above two columns of configuration cards (**Devices and data** and **Monitoring and collaboration**):

![Equipment management setup modal](../../../assets/workbenches/equipment/setup-modal.png)

## Step 1: Register Devices { #step-register-devices }

Import your equipment register from the **Devices and data** column:

- **Import Excel**: Follow the three-step flow (**Upload → Review → Results**):
  1. Optionally click **Download blank template** for an `.xlsx` starter (up to 8 MB and 500 rows; **format the Asset code column as text so leading zeros like `0008` are preserved**).
  2. Upload the file and confirm sheet, header row, and column mapping (**Asset code** and **Device name** are required).
  3. Inspect each row's action (**Create**, **Update**, **Skip**, **Conflict**), use inline **Correct row** if needed, re-preview, and click **Import N rows**. The source file is archived in the shared equipment project.
- **Import from data source**: Pick an assigned SQL database or single-read REST API data source and its semantic model, map columns, preview rows, and sync. Matching runs by **Asset code**; devices missing from the source stay intact in the registry.

## Step 2: Connect Online Data (Source Mapping) { #step-connect-data }

Click **Connect online data** under **Devices and data** to run the three-step mapping wizard:

1. **Select source**: Choose an assigned data source and its telemetry semantic model (or click **Assign data sources** to attach one first).
2. **Review fields**: Map telemetry asset key, sample time field, source timezone, optional quality field, and measurements (display name, model field, unit, stale timeout, and optional baseline min/max), plus an optional alarm model and alarm columns. Click **Suggest fields with AI** to prefill candidates.
3. **Test and link**: Pick a device, enter its external asset key, and click **Save and read** to verify live samples before saving.

## Step 3: Configure Monitoring Rules and Daily Briefing { #step-monitoring }

Click **Monitoring rules and daily briefing** under **Monitoring and collaboration** to open the two-tab configuration modal (**Monitoring rules** and **Daily plant briefing**):

![Monitoring rules and daily briefing modal](../../../assets/workbenches/equipment/setup-monitoring-rules.png)

### Configure Monitoring Rules { #monitoring-rules }

Click **Add rule** and complete the three sections:

1. **Monitoring scope**: Choose a ready source mapping and select at least one linked device.
2. **Monitoring conditions**: Enter comma-separated source alarm codes and/or select measurements for trend review (either or both), and optionally pick a **Decision model** (defaults to the workspace decision model).
3. **Notifications and escalation**:
   - Choose one or more notification chats from connected channels or enter `connection:chat ID` manually (leave blank for in-app alerts only).
   - Assign a **Maintenance supervisor** for alert **Request help** actions, and optionally configure **Backup contact**, **Equipment supervisor**, and first/second escalation delays (default `10m` / `30m`).
   - Optionally expand **Shift contacts** (route notifications by time window and workshop) and **Advanced options** (scan intervals, merge window, recheck duration, and thresholds).
4. Toggle **Start monitoring after saving** if you want the rule active immediately, then click **Save rule**.

### Configure Daily Plant Briefing { #daily-briefing }

Switch to the **Daily plant briefing** tab, set the **Plant time zone**, **Daily generation time**, and **Retention (days)** (`1–3650`), and click **Save schedule**. The briefing runs independently of monitoring rules and appears under **Work overview → Daily briefing**.

## Optional: Maintenance Responsibilities and Device Manuals { #roles-and-wiki }

- **Assign maintenance responsibilities**: Assign workspace members across 4 active roles (multiple members per role allowed): **Equipment lead** (permitted to **Confirm recovery** on alerts), **Maintenance supervisor**, **Technician**, and **Retest inspector**. All edits are recorded under **Change history**.
- **Link device manuals**: Under **Shared Wikis**, select one or more [Wiki](../../wiki/index.md) knowledge bases holding equipment manuals or SOPs (and optionally pick a **Default Wiki for publishing cases**). After saving, use **Device references** to pin priority reference files per device.

## Next Steps { #next-steps }

- Manage the asset register, OEE trends, and live readings: [Device registry](devices.md)
- Investigate alerts and verify recovery: [Alerts and analysis](alerts-and-analysis.md)
- Set up scheduled, risk-triggered, or post-repair checks: [Smart inspections](inspections.md)
