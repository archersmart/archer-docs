# Equipment Management FAQ { #equipment-faq }

## Why is there no manual "Add device" or single-device edit form in Device registry? { #no-manual-device-form }

The current UI manages the device register uniformly through **Import Excel** and **Import from data source** (matching by asset code to create or update records) to keep asset codes consistent and prevent duplicates. Update your Excel sheet or source system and re-import to revise fields, or use **Clean up devices** as an admin to remove obsolete records.

## Why were leading zeros stripped from asset codes during Excel import? { #excel-leading-zeros }

Format the **Asset code** column as **Text** in Excel before saving (for example, `0008`), or start from **Download blank template**. Verify the parsed asset codes on the preview step before clicking **Import**.

## Why are some devices blocked from deletion in Clean up devices? { #cleanup-blocked }

Archer protects devices that still have active operational dependencies. A device cannot be deleted while it:
1. Is referenced by a monitoring rule (remove it from the rule first);
2. Is covered by an enabled smart inspection policy (revoke that policy first under **Smart inspections → Policies**);
3. Has an unresolved alert (complete follow-up or confirm recovery first).

Permanent deletion removes only Archer's local device record and bindings; source databases, Wiki files, and external repair records remain untouched.

## Does clicking Confirm recovery on an alert authorize production release? { #recovery-not-release }

No. **Confirm recovery** only closes risk follow-up inside Archer and **never authorizes production release**. Formal maintenance sign-off and production restart remain governed by your external system and plant approval workflow.

## Why can I not enable a Smart inspection policy? { #inspection-prerequisites-and-admin }

Verify two requirements:
1. At least one **enabled monitoring rule with measurement points selected** exists (rules watching alarm codes only cannot run measurement inspections);
2. Regular members can draft and **Trial run** policies, but **Confirm and enable**, **Run now**, and **Revoke access** require a workspace administrator.

## How do I resolve "Data expired" or "Missing baseline" in inspection reports? { #inspection-stale-or-baseline }

- **Data expired**: Confirm the device is actively reporting, verify **Source timezone** in the source mapping matches the database timestamps, and check whether **Stale after seconds** is too tight. Once fresh readings arrive, click **Check current readings** or run again.
- **Missing baseline**: Ask an admin to open **Setup → Connect online data** and set a baseline minimum or maximum on the listed measurements.

## Why is Request help unavailable on an alert? { #assist-unavailable }

**Request help** sends a notification to the **Maintenance supervisor** chat configured on the alert's monitoring rule. If no maintenance supervisor is set—or the rule was paused or deleted—ask a workspace admin to update it in **Setup → Monitoring rules and daily briefing**.
