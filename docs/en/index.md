<div class="archer-hero" markdown="1">
![Archer](assets/archer-icon.png){ .archer-hero__logo .off-glb }

<div class="archer-hero__brand">Archer</div>
<p class="archer-hero__slogan">The industrial AI platform for manufacturing enterprises — run plants and equipment like autonomous driving</p>

<div class="archer-hero__actions" markdown="1">
[Quickstart](quickstart.md){ .archer-btn .archer-btn--primary }
[Desktop Installation](installation/desktop.md){ .archer-btn .archer-btn--secondary }
[Docker Deployment](installation/docker.md){ .archer-btn .archer-btn--secondary }
</div>
</div>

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
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
  </span>
  <span class="archer-card__title">Sovereign AI and enterprise governance</span>
</div>
<div class="archer-card__body" markdown="1">
Build autonomous, controllable **sovereign AI** with desktop and air-gapped Docker Compose deployments. All data, Industrial Ontology, Wiki knowledge, and project memory stay inside your network. Built-in multi-workspace isolation, role-based permissions, action approvals, and audit logs protect daily work. [Docker Deployment](installation/docker.md) · [Access & Permissions](user-guide/access/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/></svg>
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
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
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
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/></svg>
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
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3"/><path d="M15 1v3"/><path d="M9 20v3"/><path d="M15 20v3"/><path d="M20 9h3"/><path d="M20 14h3"/><path d="M1 9h3"/><path d="M1 14h3"/></svg>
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
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>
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

For multi-department or multi-plant teams, administrators create separate workspaces in **Access & permissions**. Members, projects, data sources, Wiki knowledge bases, and model credentials stay isolated per workspace. Platform roles and workspace roles work together to control access. Administrators can connect multiple model providers in one workspace and manage default models and audit logs centrally.

<div class="archer-showcase-figure" markdown="1">
![Multi-workspace management interface](assets/user-guide/access/workspaces.png)
</div>

See [Workspaces & Members](user-guide/access/workspaces.md), [Roles & Permissions](user-guide/access/roles.md), and [Model Configuration](user-guide/models.md) for details.

## Industry Workbenches { #workbenches }

Beyond the general project workbench, Archer includes 6 built-in manufacturing workbenches. All workbenches share the same data ingestion, Industrial Ontology, and Wiki foundation. Administrators assign them by workspace and role to prevent duplicate information silos:

<div class="archer-workbench-grid" markdown="1">
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">Smart R&D</div>
  <p class="archer-workbench-tile__desc">Parse engineering drawings, search process specifications, and capture design experience with Wiki.</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">APS collaboration</div>
  <p class="archer-workbench-tile__desc">Use business data sources and Industrial Ontology to support scheduling queries, capacity checks, and work-order delivery planning.</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">Smart supply chain</div>
  <p class="archer-workbench-tile__desc">Run cross-department data checks and analysis on inventory status, material readiness, and purchasing exceptions.</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">Smart sales</div>
  <p class="archer-workbench-tile__desc">Support business analysis, order tracking, and customer documentation so production and sales share one set of metrics.</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">Equipment management</div>
  <p class="archer-workbench-tile__desc">Connect equipment registers, operating logs, and maintenance manuals for fault tracing and shift inspections.</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">Forecasting</div>
  <p class="archer-workbench-tile__desc">Connect dedicated forecasting models to run trend and demand forecasts on unified business data definitions.</p>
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
| Walk through a full example with file attachments | [Shift Handover Walkthrough](tutorials/shift-handover.md) |
| Fix sign-in, model, or connection issues | [Troubleshooting](troubleshooting.md) · [General FAQ](faq.md) |
