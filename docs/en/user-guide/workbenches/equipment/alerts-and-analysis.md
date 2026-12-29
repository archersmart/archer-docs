# Alerts and Analysis { #equipment-alerts }

**Alerts and analysis** lives under **Industry Workbenches → Equipment → Alerts and analysis**. Use it to triage source alarms and trend anomalies surfaced by monitoring rules, run structured **Agent analysis**, continue evidence-backed investigations in chat, coordinate field follow-up, and check external repair orders.

## Filter the Alert Queue { #alert-queue }

Use the filter chips (**All**, **High risk**, **Open**, **Awaiting response**, **In progress**, **Recovered**) and search bar (device, alarm, source, or owner) to focus on active issues.

![Equipment alerts and analysis queue](../../../assets/workbenches/equipment/alerts-queue.png)

- Each item shows severity, device name, primary alarm summary, detection time, signal count, and current owner/status.
- Claim an alert inline via **I'll take this** (stopping automatic escalation) or click **View analysis** to open the full alert view.

## Run Agent Analysis and Continue in Chat { #agent-analysis }

Opening an alert shows **Agent analysis** in the main column, **Follow-up** and **Repair and verification** in the sidebar, and **Key evidence**, alert-window telemetry charts, and **Equipment Wiki search** below.

![Equipment alert analysis detail and follow-up panel](../../../assets/workbenches/equipment/alert-analysis-detail.png)

1. Click **Analyze with Agent** to stream progress stages (Connecting → Reading alert and device → Checking model → Collecting evidence → Waiting for model → Verifying citations).
2. Review the 4 structured sections backed by clickable evidence sources (telemetry slices, linked alarms, and equipment Wiki passages):
   - **Facts**: Verified data points directly observed from readings, alarms, or documentation.
   - **Possible causes**: Candidate root causes paired with **Supports** and **Conflicts with** evidence (unconfirmed causes always warn you to verify original signals and operating conditions first).
   - **To verify**: Evidence gaps and on-site checks still needed.
   - **Suggested actions**: Practical containment and diagnostic steps.
3. Click **Continue investigation** to prefill the left **Investigation chat** with the device ID, alert ID, telemetry time window, and cited evidence for multi-turn follow-up.

## Follow Up: Claim, Feedback, Assistance, and Recovery { #follow-up-actions }

The **Follow-up** card tracks ownership, notification delivery, escalation count, and activity history, offering:

- **I'll take this**: Assigns the alert to you and stops unanswered escalation reminders.
- **Add feedback**: Logs field observations or readings with an optional field photo (`JPEG` or `PNG`, up to 10 MB). Adding feedback does not change alert ownership.
- **Request help**: Notifies the **Maintenance supervisor** chat configured on the monitoring rule. A confirmation dialog reminds you this sends an assistance request and **does not** create a formal repair work order.
- **Snooze**: Requires a reason and future resume time. Unclaimed alerts still escalate according to rule delays.
- **Confirm recovery (workspace admins and assigned Equipment leads only)**: Closes risk follow-up with an optional note.

!!! warning "Confirming recovery does not authorize production release"
    Executing **Confirm recovery** in Archer only closes internal risk follow-up—it **never authorizes production release**. Formal maintenance sign-off and production restart remain governed by plant procedures and your external system.

## Repair and Verification: Recovery Criteria and Work Orders { #repair-and-verification }

The **Repair and verification** card connects to external repair tracking and continuous-reading verification:

- **Check external records**: Queries the connected repair system for the formal order reference, status, close time, and production release state.
- **Recovery criteria (admins only)**: Click **Recovery criteria** to configure the **Metric**, **Unit**, **Operating condition**, **Minimum / Maximum**, **Duration (min)**, and **Maximum sample gap (s)**. Only continuous, good-quality readings under matching operating conditions satisfy recovery.
- **Request repair (admins only, when an external write model is configured)**: Review asset and repair scope and confirm to create a formal work order in the external system (protected against duplicate submission). Without a write model, Archer remains read-only/advisory.

## Next Steps { #next-steps }

- Automate post-repair or daily checks for recurring risk signals: [Smart inspections](inspections.md)
- Inspect full device history, OEE, and operating data: [Device registry](devices.md)
