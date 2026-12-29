# 概览 { #overview }

**Archer** 是面向制造企业的工业 AI 平台（工业 AI Harness 底座）。它无缝接入既有数据库与业务接口，用**工业本体（Ontology）**统一全厂业务概念、指标口径与规则。团队还可以组合**长期记忆**、**Wiki 知识库**、**Skills 技能**与**智能体配置**实现 [RSI 自进化](user-guide/rsi-self-improvement.md)，让全厂在桌面端、网页版与消息群中基于同一份受控事实协同工作。

## 谁适合使用 Archer { #target-customers }

Archer 面向跨部门协作密集、数据安全要求高的制造企业。典型客户包括汽车零部件、电子与 PCBA、工业设备等离散制造团队。个人可以先用桌面版快速验证，企业团队可以按工作区私有化部署。

<div class="archer-audience-grid">
<div class="archer-audience-card">
  <span class="archer-audience-card__tag">经营与管理</span>
  <div class="archer-audience-card__title">厂长与经营管理层</div>
  <p class="archer-audience-card__desc">统一订单准交率、库存周转和产能负载等核心口径。复盘会直接看同一份事实，减少跨部门人工对账。</p>
</div>
<div class="archer-audience-card">
  <span class="archer-audience-card__tag">一线与业务</span>
  <div class="archer-audience-card__title">研发、计划、供应链、销售与设备团队</div>
  <p class="archer-audience-card__desc">在工作台或飞书、钉钉、企业微信群里查数、排产、核单和查设备手册。把交接班与周报交给自动化任务定时汇总。</p>
</div>
<div class="archer-audience-card">
  <span class="archer-audience-card__tag">IT 与运维</span>
  <div class="archer-audience-card__title">企业 IT 与平台管理员</div>
  <p class="archer-audience-card__desc">零改造无缝接入既有 ERP、MES、WMS 与 EAM 系统。在纯内网环境中统一管理模型服务商、工作区权限与审计日志。</p>
</div>
</div>

## 为什么选择 Archer { #why-archer }

制造企业直接给员工分发独立的个人 AI 工具，往往会制造大量新的数据孤岛。生产用本地 MES 表格算出准交率 96%，交付用跟单表算出 72%。文档越生成越多，业务口径却越用越乱。

Archer 先建统一的事实与知识底座，再让各岗位协同使用 AI。下表对比了常见做法与 Archer 的差异：

| 常见做法 | 落地痛点 | Archer 的做法 |
| --- | --- | --- |
| 各岗位独立使用个人 AI 工具 | 表格和提示词散落在个人电脑，同一指标各算各的账。员工离职后，一线经验随即流失。 | 先用**数据源**与**工业本体**统一全厂概念、口径和规则。再通过 **Wiki 知识库**、**项目记忆**与 **RSI 自进化**将经验沉淀为企业资产。 |
| 传统工业软件重度定制 | 实施周期长，必须配合软件改造业务流程。规则写死在代码里，交付后难以随业务调整。 | 零改造无缝接入既有数据库与接口，先从单个高痛点场景上线。沉淀的**工业本体**、**Skills 技能**与 **RSI 经验**可持续演进，并跨工作区和跨厂区复用。 |
| 绑定单一模型厂商、缺乏护栏 | 业务受限于单一厂商，无法按任务或安全级别选用公有云与私有模型。缺乏隔离与审批约束，数据外泄和误写生产库风险高。 | 坚持**模型中立**，同一工作区可并行接入公有云与内网私有模型，并按会话或智能体配置灵活切换。支持 **Docker** 私有部署，底层只读拦截写库，执行全程可追踪、可解释、可溯源。 |

## 核心产品优势 { #advantages }

<div class="archer-card-grid" markdown="1">
<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--rose" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5 4.5 5.6v5.7c0 4.9 3.2 8.7 7.5 10.2 4.3-1.5 7.5-5.3 7.5-10.2V5.6L12 2.5Z" fill="currentColor" fill-opacity="0.12"/><rect x="8.8" y="11.2" width="6.4" height="5" rx="1.2" fill="currentColor" fill-opacity="0.16"/><path d="M10.1 11.2V9.6a1.9 1.9 0 0 1 3.8 0v1.6"/><circle cx="12" cy="13.7" r="0.7" fill="currentColor" stroke="none"/></svg>
  </span>
  <span class="archer-card__title">主权 AI 与企业治理</span>
</div>
<div class="archer-card__body" markdown="1">
构建自主可控的**主权 AI**，支持桌面版与 Docker Compose 纯内网部署。数据、工业本体、知识库与项目记忆全部留存企业内部。内置多工作区隔离、角色权限、操作审批与审计日志。[使用 Docker 安装](installation/docker.md) · [用户与认证](user-guide/access/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 3h7.8L18.5 7.2v4.3A5.2 5.2 0 0 0 12 19.8H6.5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2Z" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M11.2 19.8H6.5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h7.8L18.5 7.2v3.6"/><path d="M14 3v4.5h4.5"/><circle cx="8" cy="10.2" r="0.85" fill="currentColor" stroke="none"/><path d="M10.2 10.2h4.6"/><circle cx="8" cy="13.8" r="0.85" fill="currentColor" stroke="none"/><path d="M10.2 13.8h1.3"/><circle cx="16.5" cy="16.5" r="4.2" fill="currentColor" fill-opacity="0.16"/><path d="m14.7 16.6 1.25 1.25 2.45-2.55"/></svg>
  </span>
  <span class="archer-card__title">数据安全与执行可溯源</span>
</div>
<div class="archer-card__body" markdown="1">
零改造无缝接入既有数据库与 API，关键操作须经草稿核对与人工审批。Agent 每次执行均留存轨迹、工具调用与审计日志，回答附原文与口径溯源，全程可追踪、可解释、可核验。[会话权限](user-guide/session-permissions.md) · [审计日志](user-guide/access/audit.md) · [数据接入](user-guide/data-sources/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--purple" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><polygon points="12,8.4 15.5,10.4 15.5,14.4 12,16.4 8.5,14.4 8.5,10.4" fill="currentColor" fill-opacity="0.16"/><circle cx="12" cy="12.4" r="1.25" fill="currentColor" stroke="none"/><circle cx="12" cy="3.8" r="1.8" fill="currentColor" fill-opacity="0.14"/><path d="M12 5.6v2.8"/><circle cx="4.8" cy="17.6" r="1.8" fill="currentColor" fill-opacity="0.14"/><path d="M6.2 16.4 8.5 14.4"/><circle cx="19.2" cy="17.6" r="1.8" fill="currentColor" fill-opacity="0.14"/><path d="M17.8 16.4 15.5 14.4"/></svg>
  </span>
  <span class="archer-card__title">工业本体统一口径</span>
</div>
<div class="archer-card__body" markdown="1">
将物理表和业务接口统一为全厂一致的业务概念、指标口径与规则，避免不同岗位各算各的账。团队在「语义模型」中配置列、度量与跨表关系，由 AI 辅助补齐并经人工审核后生效。[查看语义建模](user-guide/semantic-modeling/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--green" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="7.6" fill="currentColor" fill-opacity="0.08" stroke="none"/><path d="M4.5 11.2A7.6 7.6 0 0 1 18.5 7.6"/><path d="M18.5 4v3.6h-3.6"/><path d="M19.5 12.8A7.6 7.6 0 0 1 5.5 16.4"/><path d="M5.5 20v-3.6h3.6"/><path d="M12 8.4 12.95 11.05 15.6 12 12.95 12.95 12 15.6 11.05 12.95 8.4 12 11.05 11.05 12 8.4Z" fill="currentColor" fill-opacity="0.22" stroke-width="1.45"/></svg>
  </span>
  <span class="archer-card__title">RSI 递归自进化</span>
</div>
<div class="archer-card__body" markdown="1">
组合工业本体、长期记忆、Wiki 知识库、Skills 技能与智能体配置，持续进化运行底座。本体建议与 Wiki 冲突经人工审核生效，记忆经代码门禁沉淀，高频流程固化为团队技能。[查看 RSI 自进化](user-guide/rsi-self-improvement.md) · [Wiki 知识库](user-guide/wiki/index.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--amber" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><circle cx="4.8" cy="12" r="2.1" fill="currentColor" fill-opacity="0.20"/><path d="M6.9 11.2C10.5 11.2 10.8 5.5 14.4 5.5h2.9"/><circle cx="19.2" cy="5.5" r="1.9" fill="currentColor" fill-opacity="0.14"/><path d="M6.9 12h10.4"/><circle cx="19.2" cy="12" r="1.9" fill="currentColor" fill-opacity="0.26"/><path d="M6.9 12.8C10.5 12.8 10.8 18.5 14.4 18.5h2.9"/><circle cx="19.2" cy="18.5" r="1.9" fill="currentColor" fill-opacity="0.14"/></svg>
  </span>
  <span class="archer-card__title">模型中立与按需切换</span>
</div>
<div class="archer-card__body" markdown="1">
不绑定单一模型厂商，同一工作区可同时接入公有云与内网 OpenAI 兼容私有模型。支持在会话中按需切换模型与推理等级，也可按智能体配置绑定默认模型。[查看模型配置](user-guide/models.md)
</div>
</div>

<div class="archer-card" markdown="1">
<div class="archer-card__head">
  <span class="archer-card__icon archer-card__icon--cyan" aria-hidden="true">
    <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M6.3 4h11.4A2.3 2.3 0 0 1 20 6.3v4.4a5.2 5.2 0 0 0-8.1 6.3H7.6L4 19.8V6.3A2.3 2.3 0 0 1 6.3 4Z" fill="currentColor" fill-opacity="0.12" stroke="none"/><path d="M11.3 17H7.6L4 19.8V6.3A2.3 2.3 0 0 1 6.3 4h11.4A2.3 2.3 0 0 1 20 6.3v4.4"/><path d="M8 8.5h7.2"/><path d="M8 12h3.6"/><circle cx="16.6" cy="16.4" r="4.2" fill="currentColor" fill-opacity="0.16"/><path d="M16.6 14.4v2.1l1.5 1"/></svg>
  </span>
  <span class="archer-card__title">消息群协同与定时推送</span>
</div>
<div class="archer-card__body" markdown="1">
接入飞书、企业微信、钉钉、Slack 等 9 大消息渠道，在群聊和私聊中直接提问协作。用自然语言设置自动化任务，按班次或周度汇总结果并推送到群。[查看消息渠道](user-guide/channels/index.md) · [自动化任务](user-guide/automation/index.md)
</div>
</div>
</div>

## 架构 { #architecture }

Archer 采用三层解耦架构。底座先对齐企业事实与业务口径，再向上承接通用协同入口与行业工作台：

- **基础生态层**：无缝接入企业既有 ERP、MES、WMS、EAM 数据库与接口，导入非结构化工业文档。底层坚持**模型中立**，可按需接入公有云或企业内网私有模型服务。
- **Archer 核心底座层**：整合无缝数据接入、工业本体（含语义模型）、Wiki 知识库、工业 RSI 递归自进化、自动化任务与多工作区治理。不同岗位始终读取同一份受控事实，经验在人工审核下持续进化。
- **应用与协同层**：提供桌面版、团队网页版、9 大消息渠道与内置行业工作台。各角色按授权范围在日常工作流中协作。

<div class="archer-diagram-wrap archer-only-light" markdown="1">
![Archer 工业 AI 平台架构图（浅色）](assets/overview/architecture-light.svg)
</div>

<div class="archer-diagram-wrap archer-only-dark" markdown="1">
![Archer 工业 AI 平台架构图（深色）](assets/overview/architecture-dark.svg)
</div>

## 数据与语义关系一目了然 { #semantic-visibility }

工业本体在界面中通过「数据管理 → 数据接入 → 语义模型」落地配置。你可以为业务数据库和 Swagger / REST API 定义列、度量与跨表关系。关系图谱清晰区分「已生效」关联与 AI 发现的「待确认建议」。建模后，在「查询预览」中即可免写 SQL 核对生成语句与指标结果。

<div class="archer-showcase-figure" markdown="1">
![语义模型关系图谱视图](assets/overview/semantic-relation-graph.png)
</div>

详细配置见[数据库概览](user-guide/data-sources/index.md)、[语义建模概览](user-guide/semantic-modeling/index.md)与[API 概览](user-guide/api/index.md)。

## 统一项目工作台与受控执行 { #workspace-execution }

日常工作按「工作区 → 项目 → 会话」分层组织。每个项目对应独立目录，并自动沉淀[项目记忆](user-guide/project-memory.md)。你可以在会话中调用 [Skills 技能](user-guide/skills.md)、上传附件，或引用关联的 [Wiki 知识库](user-guide/wiki/use-in-projects.md)。发起会话时，按风险等级选择「仅可查看」「工作区内修改」或「完全权限」。关键修改操作须经人工审批。回复底部记录耗时、工具调用与 Token 用量，并可在「轨迹」视图回看完整执行步骤。

<div class="archer-showcase-figure" markdown="1">
![Archer 项目工作台与会话回复界面](assets/user-guide/chat/reply-done.png)
</div>

详细使用见[项目与会话](user-guide/projects-and-sessions.md)、[消息与回复](user-guide/messages-and-replies.md)与[会话权限与操作审批](user-guide/session-permissions.md)。

## 多工作区隔离与模型治理 { #enterprise-governance }

面向多部门或多厂区协作，管理员在「用户与认证」中创建独立工作区。各工作区的成员、项目、数据源、Wiki 知识库与模型凭据彼此隔离。平台角色与工作区角色共同控制访问权限。管理员可在同一工作区接入多家模型服务商，统一管理默认模型与审计记录。

<div class="archer-showcase-figure" markdown="1">
![多工作区管理界面](assets/user-guide/access/workspaces.png)
</div>

详细说明见[工作区与成员](user-guide/access/workspaces.md)、[角色与权限](user-guide/access/roles.md)与[模型配置](user-guide/models.md)。

## 行业工作台 { #workbenches }

在通用项目工作台之外，Archer 内置 5 个制造行业工作台。各工作台共享底层的数据接入、工业本体与 Wiki 知识库。管理员按工作区与角色按需分配，避免重复建设信息孤岛：

<div class="archer-workbench-grid" markdown="1">
<div class="archer-workbench-tile" markdown="1">
  <div class="archer-workbench-tile__title">智能研发（Experimental）</div>
  <p class="archer-workbench-tile__desc">支持独立研发设计项目、草图起稿、42 项 CAD 工具箱、3D / 工程图交互与一键导出。[查看智能研发指南](user-guide/workbenches/research/index.md)</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">APS 协同</div>
  <p class="archer-workbench-tile__desc">结合业务数据源与工业本体，辅助生产排程问询、产能核验与工单交期协同。</p>
</div>
<div class="archer-workbench-tile">
  <div class="archer-workbench-tile__title">智能供应链</div>
  <p class="archer-workbench-tile__desc">围绕库存状态、物料齐套与采购异常，开展跨部门数据核对与协同分析。</p>
</div>
<div class="archer-workbench-tile" markdown="1">
  <div class="archer-workbench-tile__title">智能销售</div>
  <p class="archer-workbench-tile__desc">提供销售订单概览、多模态智能录单、审批写入 ERP、交期提醒与订单历史追踪。[查看销售订单指南](user-guide/workbenches/sales-orders/index.md)</p>
</div>
<div class="archer-workbench-tile" markdown="1">
  <div class="archer-workbench-tile__title">设备管理</div>
  <p class="archer-workbench-tile__desc">整合设备档案、在线测点与告警监控、Agent 根因分析、智能巡检与维修复查。[查看设备管理指南](user-guide/workbenches/equipment/index.md)</p>
</div>
</div>

## 支持的生态与集成 { #ecosystem }

Archer 兼容制造企业常见的业务数据源、消息平台、模型类型与部署形态：

<div class="archer-eco-groups" markdown="1">
<div class="archer-eco-group" markdown="1">
<div class="archer-eco-group__label">业务数据源（无缝接入）</div>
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
<div class="archer-eco-group__label">消息渠道集成</div>
<div class="archer-eco-pills" markdown="1">
[飞书](user-guide/channels/connect-feishu.md){ .archer-eco-pill }
[Slack](user-guide/channels/connect-slack.md){ .archer-eco-pill }
[企业微信](user-guide/channels/index.md){ .archer-eco-pill }
[钉钉](user-guide/channels/index.md){ .archer-eco-pill }
[QQ](user-guide/channels/index.md){ .archer-eco-pill }
[微信](user-guide/channels/index.md){ .archer-eco-pill }
[Telegram](user-guide/channels/index.md){ .archer-eco-pill }
[Discord](user-guide/channels/index.md){ .archer-eco-pill }
[WhatsApp](user-guide/channels/index.md){ .archer-eco-pill }
</div>
</div>

<div class="archer-eco-group" markdown="1">
<div class="archer-eco-group__label">模型能力与部署形态</div>
<div class="archer-eco-pills" markdown="1">
[对话模型（LLM）](user-guide/models.md){ .archer-eco-pill }
[决策模型（JEV）](user-guide/models.md){ .archer-eco-pill }
[预测模型](user-guide/models.md){ .archer-eco-pill }
[OpenAI 兼容私有模型](user-guide/models.md#openai-compatible){ .archer-eco-pill }
[桌面版（macOS / Windows / Linux）](installation/desktop.md){ .archer-eco-pill }
[Docker Compose 私有部署](installation/docker.md){ .archer-eco-pill }
</div>
</div>
</div>

有关软硬件与网络配置要求，请参阅[环境要求](installation/requirements.md)。

## 下一步 { #next-steps }

| 我想做什么 | 推荐入口 |
| --- | --- |
| 从零安装并完成第一次对话 | [快速入门](quickstart.md) |
| 在个人电脑安装，或连接团队服务器 | [本地安装](installation/desktop.md) · [登录与连接服务器](installation/web.md) |
| 为团队私有化部署服务器版 | [环境要求](installation/requirements.md) · [使用 Docker 安装](installation/docker.md) |
| 接入业务数据库或 API 并建立语义模型 | [数据库概览](user-guide/data-sources/index.md) · [语义建模概览](user-guide/semantic-modeling/index.md) |
| 了解长期记忆、Wiki 与 Skills 组合自进化 | [RSI 自进化](user-guide/rsi-self-improvement.md) · [项目记忆](user-guide/project-memory.md) · [Skills 技能](user-guide/skills.md) |
| 搭建可溯源的设备手册与文档知识库 | [Wiki 概览](user-guide/wiki/index.md) |
| 在飞书或 Slack 中使用并配置定时推送 | [渠道概览](user-guide/channels/index.md) · [自动化任务概览](user-guide/automation/index.md) |
| 使用行业工作台（智能研发、智能销售、设备管理） | [行业工作台概览](user-guide/workbenches/index.md) · [智能研发](user-guide/workbenches/research/index.md) · [销售订单](user-guide/workbenches/sales-orders/index.md) · [设备管理](user-guide/workbenches/equipment/index.md) |
| 跟着带附件的完整示例演练一次 | [整理交接班记录教程](tutorials/shift-handover.md) |
| 排查登录、模型或连接异常 | [故障排查](troubleshooting.md) · [平台常见问题](faq.md) |
