# Device Registry { #equipment-devices }

**Device registry** lives under **Industry Workbenches → Equipment → Device registry**. Use it to maintain workspace equipment assets, link telemetry data sources, monitor OEE/utilization and live readings, review external repair history, and access priority manuals.

## Browse and Filter Devices { #device-registry }

The top collapsible **Data statistics** header shows 5 clickable counters (**Registered devices**, **Linked devices**, **No data source linked**, **Open alerts**, and **Devices with documents**) plus readable linked file count, followed by filter chips and search:

![Equipment device registry list](../../../assets/workbenches/equipment/device-registry.png)

- **Filter and search**: Filter by **All devices**, **Open alerts**, **No data source linked**, or **Retired**, and search by asset code, display name, model, workshop, or production line.
- **Inline data source linking (admins only)**: Click the **Data source** badge on any row to open **Link data source**, pick a mapped source, choose or verify the external device ID (preserving leading zeros), and run **Test data read** to confirm live samples.
- **Bulk import and cleanup (admins only)**: Use **Import Excel**, **Import from data source**, and **Clean up devices** in the toolbar.

!!! note "How devices are created and maintained"
    The UI creates and updates devices via **Import Excel** and **Import from data source** (matched by asset code) and removes unused assets via **Clean up devices**. Single-device manual creation or field editing is not exposed as a separate UI form.

### Clean Up Devices (Permanent Deletion) { #cleanup-devices }

Admins can click **Clean up devices** (or a row's delete button) to permanently delete local device records and bindings and free their asset codes (source databases, Wiki files, and external repair records remain untouched):

1. Archer checks all workspace devices (including retired ones) and blocks deletion for any device still referenced by a monitoring rule, an active inspection policy, or an unresolved alert.
2. Select eligible devices and click **Review selection**.
3. For multi-device cleanup, enter the exact device count to confirm, then click **Permanently delete (N)**.

## Inspect Individual Device Details { #device-detail }

Click any row to open **Device details**, organized into 4 tabs:

![Equipment device detail view with OEE chart](../../../assets/workbenches/equipment/device-detail.png)

### 1. Overview { #detail-overview }

- **Device details**: Manufacturer, model, serial number, workshop, production line, and linked **External device IDs**.
- **Utilization / OEE**: Plots OEE or utilization trends and averages across `2h`, `24h`, and `7d` windows, automatically falling back to the latest historical interval when no recent samples exist.
- **Alerts and analysis**: One-click shortcut to open alerts scoped to this device.
- **Basic documentation**: Lists priority reference manuals selected from shared equipment Wikis with preview/download actions; admins can click **Choose priority references** to update them.

### 2. Operating Data { #detail-operating-data }

- **Readings and alarms**: Synchronized multi-point trend charts (`2h`, `24h`, `7d`) with data quality and baseline badges (**Within baseline** / **Outside baseline**).
- **Replay**: Select a past timestamp to inspect historical readings or jump to **View last recorded interval**.
- **Linked alarms**: Lists alarms in the selected window with **Locate on charts** and **View analysis** shortcuts.
- **Device data sources (admins only)**: Add, remove, verify IDs, and test data reads for linked sources.

### 3. Repair History { #detail-repair-history }

When connected to an external repair system with a configured read model, displays formal external work order numbers, states, closed timestamps, and **Production release** status.

### 4. Profile Change History { #detail-profile-history }

Displays an immutable, paginated audit timeline of every device event (created, profile updated, retired, reactivated, data bindings updated, documentation updated) with operator attribution.

## Next Steps { #next-steps }

- Triage and analyze equipment alerts: [Alerts and analysis](alerts-and-analysis.md)
- Schedule automated telemetry checks: [Smart inspections](inspections.md)
