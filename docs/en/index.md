# Overview { #overview }

**Archer** is an industrial AI platform (industrial AI Harness foundation) for manufacturing enterprises. It connects read-only to existing databases and business APIs, and uses the **Industrial Ontology** to unify plant-wide business concepts, metric definitions, and business rules. Teams also combine **long-term memory**, **Wiki**, **Skills**, and **Agent profiles** to enable [RSI Self-Improvement](user-guide/rsi-self-improvement.md). Every user collaborates on the same governed facts across the desktop app, web app, and messaging channels.

## Who Archer Is Built For { #target-customers }

Archer serves manufacturing enterprises with intensive cross-department collaboration and strict data security needs. Typical customers include discrete manufacturers in automotive components, electronics and PCBA, and industrial equipment. Individuals can start quickly with the desktop app. Enterprise teams can deploy privately by workspace.

<div class="archer-audience-grid">
<div class="archer-audience-card">
  <span class="archer-audience-card__tag">Management</span>
  <div class="archer-audience-card__title">Plant directors and operations leaders</div>
  <p class="archer-audience-card__desc">Unify core metrics such as on-time delivery, inventory turnover, and capacity load. Review meetings use one shared set of facts and cut manual cross-department reconciliation.</p>
</div>
<div class="archer-audience-card">
  <span class="archer-audience-card__tag">Frontline & Operations</span>
  <div class="archer-audience-card__title">R&D, planning, supply chain, sales, and equipment teams</div>
  <p class="archer-audience-card__desc">Query data, plan schedules, check orders, and search equipment manuals in workbenches or Feishu, DingTalk, and WeCom groups. Let automation tasks compile shift handovers and weekly reports on schedule.</p>
</div>
<div class="archer-audience-card">
  <span class="archer-audience-card__tag">IT & Operations</span>
  <div class="archer-audience-card__title">Enterprise IT and platform administrators</div>
  <p class="archer-audience-card__desc">Connect read-only to existing ERP, MES, WMS, and EAM systems with zero changes to source systems. Manage model providers, workspace permissions, and audit logs centrally inside private networks.</p>
</div>
</div>

## Why Choose Archer { #why-archer }

Giving employees standalone personal AI tools creates new data silos. Production calculates 96% on-time delivery from a local MES spreadsheet, while fulfillment calculates 72% from an order tracking sheet. Teams generate more documents, but metric definitions drift further apart.

Archer builds a unified foundation of facts and knowledge first, then lets every role collaborate with AI. The table below compares common approaches with Archer:

| Common approach | Operational pain points | How Archer works |
| --- | --- | --- |
| Standalone personal AI tools per role | Spreadsheets and prompts scatter across personal computers. Different teams calculate the same metric in different ways. Frontline experience disappears when staff leave. | Unify plant-wide concepts, metric definitions, and rules first with **Data Sources** and **Industrial Ontology**. Turn experience into enterprise assets through **Wiki**, **Project memory**, and **Industrial RSI**. |
| Heavy customization of legacy industrial software | Implementation takes months and forces workflows to fit the software. Rules sit hardcoded in code and are hard to adjust after go-live. | Connect read-only to existing databases and APIs with zero changes to source systems. Start with one high-pain workflow. Evolve your **Industrial Ontology**, **Skills**, and **RSI** assets over time, and reuse them across workspaces and plants. |
| Single model vendor lock-in without guardrails | Teams cannot choose cloud or private models by task or security level. Weak isolation and missing approvals raise the risk of data leaks and accidental writes to production databases. | Stay **model-neutral**. Connect cloud and on-premises private models in the same workspace and switch models per session or Agent profile. Deploy privately with **Docker**, block database writes at the platform layer, and keep every run traceable, explainable, and verifiable. |

## Core Product Strengths { #advantages }

<div class="archer-card-grid" markdown="1">
<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--rose" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5 4.5 5.6v5.7c0 4.9 3.2 8.7 7.5 10.2 4.3-1.5 7.5-5.3 7.5-10.2V5.6L12 2.5Z" fill="currentColor" fill-opacity="0.12"/><rect x="8.8" y="11.2" width="6.4" height="5" rx="1.2" fill="currentColor" fill-opacity="0.16"/><path d="M10.1 11.2V9.6a1.9 1.9 0 0 1 3.8 0v1.6"/><circle cx="12" cy="13.7" r="0.7" fill="currentColor" stroke="none"/></svg>
  </span>
  <span class="archer-card__title">Sovereign AI and enterprise governance</span>
</div>
<div class="archer-card__body" markdown="1">
Build autonomous, controllable **sovereign AI** with desktop and air-gapped Docker Compose deployments. All data, Industrial Ontology, Wiki knowledge, and project memory stay inside your network. Built-in multi-workspace isolation, role-based permissions, action approvals, and audit logs protect daily work. [Docker Deployment](installation/docker.md) · [Users & auth](user-guide/access/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 3h7.8L18.5 7.2v4.3A5.2 5.2 0 0 0 12 19.8H6.5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M11.2 19.8H6.5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7.8L18.5 7.2v3.6"/><path d="M14 3v4.5h4.5"/><circle cx="8" cy="10.2" r="0.85" fill="currentColor" stroke="none"/><path d="M10.2 10.2h4.6"/><circle cx="8" cy="13.8" r="0.85" fill="currentColor" stroke="none"/><path d="M10.2 13.8h1.3"/><circle cx="16.5" cy="16.5" r="4.2" fill="currentColor" fill-opacity="0.16"/><path d="m14.7 16.6 1.25 1.25 2.45-2.55"/></svg>
  </span>
  <span class="archer-card__title">Data security and traceable execution</span>
</div>
<div class="archer-card__body" markdown="1">
Connect read-only to existing databases and APIs with zero changes to source systems. Archer blocks database writes at the core layer and requires human approval for sensitive actions. Every Agent run records trajectories, tool calls, and audit logs, with source citations and metric definitions for full verification. [Session Permissions](user-guide/session-permissions.md) · [Audit Log](user-guide/access/audit.md) · [Data Ingestion](user-guide/data-sources/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--purple" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><polygon points="12,8.4 15.5,10.4 15.5,14.4 12,16.4 8.5,14.4 8.5,10.4" fill="currentColor" fill-opacity="0.16"/><circle cx="12" cy="12.4" r="1.25" fill="currentColor" stroke="none"/><circle cx="12" cy="3.8" r="1.8" fill="currentColor" fill-opacity="0.14"/><path d="M12 5.6v2.8"/><circle cx="4.8" cy="17.6" r="1.8" fill="currentColor" fill-opacity="0.14"/><path d="M6.2 16.4 8.5 14.4"/><circle cx="19.2" cy="17.6" r="1.8" fill="currentColor" fill-opacity="0.14"/><path d="M17.8 16.4 15.5 14.4"/></svg>
  </span>
  <span class="archer-card__title">Unified metrics through Industrial Ontology</span>
</div>
<div class="archer-card__body" markdown="1">
Map physical tables and business APIs into plant-wide business concepts, metric definitions, and rules so teams use one standard. Configure columns, measures, and cross-table joins in **Semantic models**. AI proposes missing definitions, and updates take effect only after human review. [Semantic Modeling](user-guide/semantic-modeling/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--green" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="7.6" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M4.5 11.2A7.6 7.6 0 0 1 18.5 7.6"/><path d="M18.5 4v3.6h-3.6"/><path d="M19.5 12.8A7.6 7.6 0 0 1 5.5 16.4"/><path d="M5.5 20v-3.6h3.6"/><path d="M12 8.4 12.95 11.05 15.6 12 12.95 12.95 12 15.6 11.05 12.95 8.4 12 11.05 11.05 12 8.4Z" fill="currentColor" fill-opacity="0.22" stroke-width="1.45"/></svg>
  </span>
  <span class="archer-card__title">Industrial RSI self-improvement</span>
</div>
<div class="archer-card__body" markdown="1">
Combine Industrial Ontology, long-term memory, Wiki, Skills, and Agent profiles to improve the execution foundation continuously. Ontology proposals and Wiki conflicts require human approval before taking effect. Deterministic code gates validate memory updates, and frequent workflows become shared team Skills. [RSI Self-Improvement](user-guide/rsi-self-improvement.md) · [Wiki](user-guide/wiki/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--amber" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="4.8" cy="12" r="2.1" fill="currentColor" fill-opacity="0.20"/><path d="M6.9 11.2C10.5 11.2 10.8 5.5 14.4 5.5h2.9"/><circle cx="19.2" cy="5.5" r="1.9" fill="currentColor" fill-opacity="0.14"/><path d="M6.9 12h10.4"/><circle cx="19.2" cy="12" r="1.9" fill="currentColor" fill-opacity="0.26"/><path d="M6.9 12.8C10.5 12.8 10.8 18.5 14.4 18.5h2.9"/><circle cx="19.2" cy="18.5" r="1.9" fill="currentColor" fill-opacity="0.14"/></svg>
  </span>
  <span class="archer-card__title">Model neutrality and flexible switching</span>
</div>
<div class="archer-card__body" markdown="1">
Avoid lock-in to any single model vendor. Connect cloud providers and on-premises OpenAI-compatible private models in the same workspace. Switch models and reasoning effort inside any session, or set default models per Agent profile. [Model Configuration](user-guide/models.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--cyan" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6.3 4h11.4A2.3 2.3 0 0 1 20 6.3v4.4a5.2 5.2 0 0 0-8.1 6.3H7.6L4 19.8V6.3A2.3 2.3 0 0 1 6.3 4Z" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M11.3 17H7.6L4 19.8V6.3A2.3 2.3 0 0 1 6.3 4h11.4A2.3 2.3 0 0 1 20 6.3v4.4"/><path d="M8 8.5h7.2"/><path d="M8 12h3.6"/><circle cx="16.6" cy="16.4" r="4.2" fill="currentColor" fill-opacity="0.16"/><path d="M16.6 14.4v2.1l1.5 1"/></svg>
  </span>
  <span class="archer-card__title">Messaging channels and scheduled delivery</span>
</div>
<div class="archer-card__body" markdown="1">
Connect 9 messaging channels, including Feishu, WeCom, DingTalk, and Slack, to ask questions and collaborate in groups and direct chats. Set up automation tasks in plain language to summarize shift or weekly updates and deliver them to channels on schedule. [Messaging Channels](user-guide/channels/index.md) · [Automation Tasks](user-guide/automation/index.md)
</div>
</div>
</div>

## Architecture { #architecture }

Archer uses a three-layer decoupled architecture. The foundation aligns enterprise facts and business definitions first, then powers shared collaboration tools and industry workbenches:

- **Base Ecosystem Layer**: Connects read-only to existing ERP, MES, WMS, and EAM databases and APIs, and imports unstructured industrial documents. Stays **model-neutral** so you can connect cloud or on-premises private model services on demand.
- **Archer Core Foundation Layer**: Combines read-only data ingestion, Industrial Ontology (including semantic models), Wiki, Industrial RSI self-improvement, automation tasks, and multi-workspace governance. Every role reads the same governed facts, and team experience improves under human review.
- **Application & Collaboration Layer**: Delivers the desktop app, team web app, 9 messaging channels, and built-in industry workbenches. Each role collaborates within its authorized scope in daily work.

<div class="archer-diagram-wrap archer-only-light" markdown="1">
![Archer Industrial AI Platform architecture diagram (light)](assets/en/overview/architecture-light.svg)
</div>

<div class="archer-diagram-wrap archer-only-dark" markdown="1">
![Archer Industrial AI Platform architecture diagram (dark)](assets/en/overview/architecture-dark.svg)
</div>

## Clear Data and Semantic Visibility { #semantic-visibility }

Configure the Industrial Ontology in **Data Management → Data Ingestion → Semantic models**. Define columns, measures, and cross-table joins for business databases and Swagger / REST APIs. The relation graph clearly separates **Applied** joins from AI-discovered **Pending suggestions**. After modeling, use **Query preview** to inspect generated SQL and check metric results without writing SQL.

<div class="archer-showcase-figure" markdown="1">
![Semantic model relation graph view](assets/overview/semantic-relation-graph.png)
</div>

See [Databases Overview](user-guide/data-sources/index.md), [Semantic Modeling Overview](user-guide/semantic-modeling/index.md), and [API Overview](user-guide/api/index.md) for setup details.

## Unified Project Workbench and Controlled Execution { #workspace-execution }

Daily work follows the **Workspace → Project → Session** structure. Each project maps to its own folder and builds [Project memory](user-guide/project-memory.md) automatically. Inside a session, you can run [Skills](user-guide/skills.md), upload attachments, or cite connected [Wiki](user-guide/wiki/use-in-projects.md) knowledge bases. Choose **Read Only**, **Workspace Write**, or **Full access** based on task risk. Sensitive changes require human approval. Each reply shows duration, tool calls, and token usage at the bottom, and you can review every step in the **Trajectory** view.

<div class="archer-showcase-figure" markdown="1">
![Archer project workbench and session reply view](assets/user-guide/chat/reply-done.png)
</div>

See [Projects & Sessions](user-guide/projects-and-sessions.md), [Messages & Replies](user-guide/messages-and-replies.md), and [Session Permissions & Approvals](user-guide/session-permissions.md) for usage details.

## Multi-Workspace Isolation and Model Governance { #enterprise-governance }

For multi-department or multi-plant teams, administrators create separate workspaces in **Users & auth**. Members, projects, data sources, Wiki knowledge bases, and model credentials stay isolated per workspace. Platform roles and workspace roles work together to control access. Administrators can connect multiple model providers in one workspace and manage default models and audit logs centrally.

<div class="archer-showcase-figure" markdown="1">
![Multi-workspace management interface](assets/user-guide/access/workspaces.png)
</div>

See [Workspaces & Members](user-guide/access/workspaces.md), [Roles & Permissions](user-guide/access/roles.md), and [Model Configuration](user-guide/models.md) for details.

## Industry Workbenches { #workbenches }

Beyond the general project workbench, Archer includes 5 built-in manufacturing workbenches. All workbenches share the same data ingestion, Industrial Ontology, and Wiki foundation. Administrators assign them by workspace and role to prevent duplicate information silos:

<div class="archer-workbench-grid" markdown="1">
<div class="archer-workbench-tile" markdown="1">
  <div class="archer-workbench-tile__title">Smart R&D</div>
  <p class="archer-workbench-tile__desc">Isolated design projects, 2D sketching, 42-tool CAD Toolbox, 3D/drawing Viewer, and one-click export. [View Smart R&D Guide](user-guide/workbenches/research/index.md)</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">APS collaboration</div>
  <p class="archer-workbench-tile__desc">Use business data sources and Industrial Ontology to support scheduling queries, capacity checks, and work-order delivery planning.</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">Smart supply chain</div>
  <p class="archer-workbench-tile__desc">Run cross-department data checks and analysis on inventory status, material readiness, and purchasing exceptions.</p>
</div>
<div class="archer-workbench-tile" markdown="1">
  <div class="archer-workbench-tile__title">Smart sales</div>
  <p class="archer-workbench-tile__desc">Sales orders overview, multimodal order entry, approval-gated ERP writes, delivery reminders, and order history tracking. [View Sales Orders Guide](user-guide/workbenches/sales-orders/index.md)</p>
</div>
<div class="archer-workbench-tile" markdown="1">
  <div class="archer-workbench-tile__title">Equipment management</div>
  <p class="archer-workbench-tile__desc">Device registry, live telemetry and alarm monitoring, Agent root-cause analysis, smart inspections, and repair verification. [View Equipment Guide](user-guide/workbenches/equipment/index.md)</p>
</div>
</div>

## Supported Ecosystem and Integrations { #ecosystem }

Archer works with common manufacturing data sources, messaging platforms, model types, and deployment modes:

<div class="archer-eco-groups" markdown="1">
<div class="archer-eco-group" markdown="1">
<div class="archer-eco-group__label">Business Data Sources (Read-Only Direct Connection)</div>
<div class="archer-eco-pills" markdown="1">
[MySQL](user-guide/data-sources/mysql.md){ .archer-eco-pill }
[PostgreSQL](user-guide/data-sources/postgresql.md){ .archer-eco-pill }
[SQL Server](user-guide/data-sources/sql-server.md){ .archer-eco-pill }
[SQLite](user-guide/data-sources/sqlite.md){ .archer-eco-pill }
[ClickHouse](user-guide/data-sources/clickhouse.md){ .archer-eco-pill }
[MongoDB](user-guide/data-sources/mongodb.md){ .archer-eco-pill }
[Redis](user-guide/data-sources/redis.md){ .archer-eco-pill }
[REST / Swagger API](user-guide/api/index.md){ .archer-eco-pill }
</div>
</div>

<div class="archer-eco-group" markdown="1">
<div class="archer-eco-group__label">Messaging Channel Integrations</div>
<div class="archer-eco-pills" markdown="1">
[Feishu](user-guide/channels/connect-feishu.md){ .archer-eco-pill }
[Slack](user-guide/channels/connect-slack.md){ .archer-eco-pill }
[WeCom](user-guide/channels/index.md){ .archer-eco-pill }
[DingTalk](user-guide/channels/index.md){ .archer-eco-pill }
[QQ](user-guide/channels/index.md){ .archer-eco-pill }
[WeChat](user-guide/channels/index.md){ .archer-eco-pill }
[Telegram](user-guide/channels/index.md){ .archer-eco-pill }
[Discord](user-guide/channels/index.md){ .archer-eco-pill }
[WhatsApp](user-guide/channels/index.md){ .archer-eco-pill }
</div>
</div>

<div class="archer-eco-group" markdown="1">
<div class="archer-eco-group__label">Model Capabilities and Deployment Modes</div>
<div class="archer-eco-pills" markdown="1">
[Chat models (LLM)](user-guide/models.md){ .archer-eco-pill }
[Decision models (JEV)](user-guide/models.md){ .archer-eco-pill }
[Forecast models](user-guide/models.md){ .archer-eco-pill }
[OpenAI-compatible private models](user-guide/models.md#openai-compatible){ .archer-eco-pill }
[Desktop app (macOS / Windows / Linux)](installation/desktop.md){ .archer-eco-pill }
[Docker Compose private deployment](installation/docker.md){ .archer-eco-pill }
</div>
</div>
</div>

For hardware, software, and network requirements, see [Requirements](installation/requirements.md).

## Next Steps { #next-steps }

| Goal | Recommended entry point |
| --- | --- |
| Install from scratch and send your first message | [Quickstart](quickstart.md) |
| Install on your computer or connect to a team server | [Desktop Installation](installation/desktop.md) · [Sign In & Connect to Server](installation/web.md) |
| Deploy a private server for your team | [Requirements](installation/requirements.md) · [Docker Deployment](installation/docker.md) |
| Connect a business database or API and build semantic models | [Databases Overview](user-guide/data-sources/index.md) · [Semantic Modeling Overview](user-guide/semantic-modeling/index.md) |
| Learn how long-term memory, Wiki, and Skills evolve together | [RSI Self-Improvement](user-guide/rsi-self-improvement.md) · [Project Memory](user-guide/project-memory.md) · [Skills](user-guide/skills.md) |
| Build a source-cited knowledge base for manuals and documents | [Wiki Overview](user-guide/wiki/index.md) |
| Collaborate in Feishu or Slack and schedule delivery | [Channels Overview](user-guide/channels/index.md) · [Automation Tasks Overview](user-guide/automation/index.md) |
| Explore industry workbenches (Smart R&D, Smart sales, Equipment) | [Workbenches Overview](user-guide/workbenches/index.md) · [Smart R&D](user-guide/workbenches/research/index.md) · [Sales Orders](user-guide/workbenches/sales-orders/index.md) · [Equipment](user-guide/workbenches/equipment/index.md) |
| Walk through a full example with file attachments | [Shift Handover Walkthrough](tutorials/shift-handover.md) |
| Fix sign-in, model, or connection issues | [Troubleshooting](troubleshooting.md) · [General FAQ](faq.md) |
