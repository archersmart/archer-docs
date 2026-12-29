# Smart Inspections { #equipment-inspections }

**Smart inspections** lives under **Industry Workbenches → Equipment → Smart inspections**. It checks device telemetry readings on a daily schedule, on risk detection, or after repairs against configured baselines, and requests an on-site check only when readings fall outside range.

## Prerequisites { #prerequisites }

- A workspace admin has enabled at least one [monitoring rule](setup.md#monitoring-rules) that includes **measurement points** (rules with alarm codes only cannot power measurement inspections).
- Configure baseline minimums or maximums on the relevant measurements in source mapping; measurements without baselines report **Missing baseline**.

## Try the Interactive Inspection Examples { #inspection-examples }

Before creating a live policy (or whenever no measurement rule is enabled yet), explore the **Inspection examples** sandbox covering **Daily check**, **Risk check**, and **After repair**:

- Edit simulated readings (such as spindle temperature or coolant flow) to see how Archer classifies **Within baseline**, **On-site check needed**, or **Readings unavailable**.
- The sandbox never creates policies, writes reports, or sends notifications. Click **Use this trigger** to carry a trigger preset straight into **New policy**.

## Draft, Trial-Run, and Enable a Policy { #create-policy }

Both regular members and workspace admins can draft and **Trial run** an inspection policy, while **Confirm and enable** requires a workspace admin:

1. Open the **New policy** tab.
2. (Optional) Describe what to check in **Describe a check** (for example, `Check CNC spindle temperatures daily at 8 am.`) and click **Draft policy** to prefill the form, or fill it manually:
   - **Select devices and measurements**: Enter a policy name, choose an enabled monitoring rule, and select devices and measurements.
   - **Choose triggers** (multi-select): **Daily** (local time and time zone), **On risk detection**, and **After repair**.
   - **Review and test**: Choose an on-site notification chat from the monitoring rule or **Report only**. Only out-of-range readings trigger notifications.
3. Click **Trial run** to execute a preview without sending any messages.
4. After reviewing the preview, a workspace admin clicks **Confirm and enable** to authorize the policy. Editing policy parameters requires running another trial before enabling.

## Review Reports and Manage Policies { #policies-and-reports }

![Smart inspections reports page](../../../assets/workbenches/equipment/inspections-reports.png)

### Inspection Reports (`Reports` tab) { #inspection-reports }

- Displays the next scheduled check banner and lets you filter between **All reports** and **Needs attention**.
- Each run card shows trigger type (`Scheduled`, `On risk detection`, `After repair`, or `Manual`), status (**Completed**, **Inspection incomplete**, **Notification failed**, **Failed**, **Queued**, **Skipped**), and per-device outcomes:
  - Out-of-range, stale, low-sample, or missing-baseline issues include actionable remedy hints.
  - Click **Check current readings** to fetch live telemetry without modifying the saved report, or **Open device record** to jump to the device page.
  - Expand **Execution details** to audit policy ID, executor identity, approver, and authorized rule grant.

### Workspace Policies (`Policies` tab) { #manage-policies }

- Lists each policy's state (**Enabled** / **Revoked**), device and measurement scope, next check time, and approver.
- **Workspace admins can**:
  - **Run now**: Trigger an immediate check (shows a confirmation warning if out-of-range readings may notify the configured target).
  - **Revoke access**: Stop all future checks while preserving historical inspection reports.

## Next Steps { #next-steps }

- Adjust measurement baselines or rule notification targets: [Setup](setup.md#step-monitoring)
- Investigate alerts and verify recovery criteria: [Alerts and analysis](alerts-and-analysis.md)
- Troubleshoot permissions, stale readings, or missing baselines: [Equipment Management FAQ](../../../help/equipment-faq.md)
