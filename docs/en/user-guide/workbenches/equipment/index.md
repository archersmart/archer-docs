# Equipment Management Overview { #equipment-overview }

The **Equipment management** workbench lives under **Industry Workbenches → Equipment**. Built for equipment leads, maintenance engineers, inspection technicians, and workspace admins, it unifies the device registry, live telemetry and alarm monitoring, Agent root-cause analysis, smart inspections, external repair tracking, and equipment Wiki manuals in one split-pane workspace.

## Workspace Layout and 4 Core Views { #layout-and-views }

Opening **Equipment** displays a split-pane layout: **Investigation chat** on the left (for ad-hoc questions or evidence-backed deep dives launched from any alert), and the **Equipment management** business panel plus **Session tools** (including **Shared workspace files**) on the right. Both the sidebar submenu and business header expose 4 views:

| View | Purpose |
| --- | --- |
| **Work overview** | Track monitoring coverage, 5 workspace KPIs, daily plant briefing, Agent findings with inline trends, my tasks, and recent activity |
| **Device registry** | Browse and filter equipment records, bulk import or clean up devices, and inspect OEE/utilization, live telemetry, repair history, and priority manuals |
| **Alerts and analysis** | Triage the alert queue, run **Analyze with Agent**, continue investigations in chat, log field feedback/assistance/recovery, and check external work orders |
| **Smart inspections** | Check telemetry readings on a schedule, on risk detection, or after repairs—preview via **Trial run** before admin activation and review reports |

Workspace admins also see **Setup** (the gear icon on the **Equipment** sidebar row and the **Setup** button in the top right of the business pane). Any member can pin **Equipment** to the left navigation rail from the **Industry Workbenches** drawer.

## Roles and Permission Boundaries { #roles-and-permissions }

| Role | Capabilities |
| --- | --- |
| **Regular workspace member** | View all 4 views, telemetry trends, repair history, and inspection reports; run **Analyze with Agent** and **Continue investigation**; claim alerts (**I'll take this**), add feedback/photos, **Request help**, **Snooze**, and **Check external records**; draft and **Trial run** inspection policies; preview/download shared workspace files and search accessible equipment Wikis. |
| **Equipment lead (assigned responsibility)** | All regular member actions plus **Confirm recovery** on open alerts (never authorizes production release). |
| **Workspace admin / Platform admin** | Access **Setup**, import Excel/data sources and **Clean up devices**, configure source mappings and device bindings, manage monitoring rules and daily briefings, assign maintenance responsibilities, link shared Wikis and device references, enable/run/revoke inspection policies, configure recovery criteria and submit **Request repair**, and upload/remove shared workspace files. |

## Monitor Plant Health in Work Overview { #work-overview }

**Equipment** opens to **Work overview**, auto-refreshing every 60 seconds (or on demand via **Refresh overview**).

![Equipment management work overview dashboard](../../../assets/workbenches/equipment/overview-dashboard.png)

- **Monitoring status and health banner**: Displays coverage state (**Monitoring active**, **Monitoring is not configured**, or **Partial data unavailable**) and the **Coverage through** timestamp. Blocked rules or mappings surface a warning triangle in the sidebar and banner, with an admin **Review monitoring** shortcut.
- **5 clickable KPI cards**: **Monitored devices**, **Devices at risk**, **Urgent alerts**, **Awaiting response**, and **Awaiting verification**. Device cards expand matching assets; alert cards filter **Agent findings** below.
- **Daily briefing**: Summarizes new alerts, recovered items, active repairs, and open follow-ups from the previous reporting day, linking directly into alert analysis or inspections.
- **Agent findings and inline trends**: Paginated open findings on the left with inline **I'll take this** and **View analysis** buttons; selecting a finding plots its live measurement trends on the right.
- **My tasks and Recent activity**: Shows unassigned alerts plus alerts owned by you alongside the 5 latest detections and updates.

## End-to-End Workflow { #end-to-end-flow }

1. **Admin completes setup**: Import devices from Excel or a data source, map telemetry/alarm fields, configure monitoring rules and daily briefings, assign responsibilities, and link equipment Wikis in [Setup](setup.md).
2. **Track assets and live readings**: Inspect OEE/utilization, telemetry replay, repair history, and priority manuals in [Device registry](devices.md).
3. **Investigate and close alerts**: Run Agent analysis, continue in Investigation chat, record field feedback, and verify recovery criteria in [Alerts and analysis](alerts-and-analysis.md).
4. **Automate reading checks**: Draft, trial-run, and authorize scheduled, risk-triggered, or post-repair checks in [Smart inspections](inspections.md).
