# Archer 工业 AI 平台 · Bilingual Glossary

Canonical domain terminology for Archer Industrial AI Platform user documentation (Simplified Chinese ↔ English). English UI labels align with Archer's `en.ts` locale.

## Language

### Platform & Workbenches / 平台与工作台

**Archer**:
The industrial AI platform (industrial AI Harness foundation) for manufacturing enterprises, unifying business data, organizational knowledge, multi-model capabilities, and team collaboration on one governed foundation.
_Avoid_: Archer 助手、个人 AI 助手、本系统 / Archer Assistant, personal AI assistant

**行业工作台 / Industry Workbenches**:
Manufacturing-specific workspaces built on the **Archer** foundation: 「智能研发」(`Smart R&D`), 「APS 协同」(`APS collaboration`), 「智能供应链」(`Smart supply chain`), 「智能销售」(`Smart sales`), and 「设备管理」(`Equipment management`).
_Avoid_: 业务插件、垂类模块 / business plugin, vertical module

**销售订单工作台 / Sales orders workbench**:
The order-entry and tracking workspace under 「智能销售 → 销售订单」(`Smart sales → Sales orders`), comprising 「概览」(`Overview`), 「录单」(`Order entry`), 「订单历史」(`Order history`), and admin-only 「表单设置」(`Form settings`) and 「记忆管理」(`Memory management`).
_Avoid_: 订单管理模块、录单插件 / order management plugin

**起步配置 / Setup**:
The three-step administrator wizard under 「销售订单 · 起步配置」(`Sales orders · Setup`) that connects ERP API **数据源** (`Data sources`), selects 「订单操作」(`Order actions`), and binds a 「录单表单」(`Order form`) per ERP.
_Avoid_: 初始化向导、全局数据配置 / initialization wizard

**录单表单 / Order form**:
A reusable field template managed in 「表单设置」(`Form settings`) that defines field keys, localized display names, visibility, required/read-only rules, and AI extraction guidance for order confirmation cards and order details.
_Avoid_: 订单模板、草稿表单 / draft form

**订单草稿 / Order draft**:
An order entry instance prepared by the assistant in a 「录单」(`Order entry`) session for operator review and editing before human approval and ERP submission. Tied to a single target ERP and regenerated whenever the target ERP changes.
_Avoid_: 录单表单、已提交订单 / submitted order

**订单历史 / Order history**:
The audit and follow-up view under 「销售订单 → 订单历史」(`Sales orders → Order history`) offering 「订单台账」(`Order ledger`, one row per order grouped by ERP source and order number) and 「操作流水」(`Individual writes`, one row per external write attempt).
_Avoid_: 订单管理、操作日志 / order management, generic audit log

**免修改提交率 / Submitted without edits**:
The overview metric measuring the share of reviewed orders submitted directly from confirmation cards without manual edits to fields such as quantity or delivery date (「直接提交」`Without edits` vs 「修改后提交」`With edits`).
_Avoid_: 识别准确率、自动通过率 / OCR accuracy

**记忆规则 / Memory rule**:
A structured convention managed in 「记忆管理」(`Memory management`) on top of the sales **项目记忆** (`Project memory`), divided into 「字段映射」(`Field mapping`, spoken shorthand to target value) and 「归属绑定」(`Binding`, subject relation to target value), viewable as a table or knowledge graph.
_Avoid_: 业务词典、硬编码映射表 / static dictionary

**研发设计项目 / Design project**:
An isolated personal CAD project created under 「智能研发（Experimental）」(`Smart R&D (Experimental)`) with its own files, **项目概览** (`Overview`), checks, exports, and **会话** (`Sessions`), kept separate from regular sidebar project trees and visible to workspace admins in 「只读审阅」(`Read-only review`) mode.
_Avoid_: 普通项目、CAD 文件夹 / regular project, local CAD folder

**CAD 工具箱 / CAD Toolbox**:
The categorized catalog of 42 built-in mechanical, checking, manufacturing, and documentation workflows plus workspace 「我的技能」(`My skills`) inside 「智能研发（Experimental）」(`Smart R&D (Experimental)`), hidden from the general Skills catalog and standard chat profiles.
_Avoid_: 通用技能页、CAD 插件商店 / general Skills page, plugin store

**工作概览 / Work overview**:
The default operations dashboard under 「设备管理」(`Equipment management`) showing workspace equipment KPIs, monitoring health, 「每日简报」(`Daily briefing`), 「Agent 发现」(`Agent findings`) with inline trends, and personal tasks.
_Avoid_: 设备首页、监控大屏 / generic dashboard

**设备档案 / Device registry**:
The workspace asset register under 「设备管理 → 设备档案」(`Equipment → Device registry`) populated by Excel or data-source import, linking each asset code to online telemetry/alarm sources, OEE/utilization trends, external repair history, and priority Wiki manuals.
_Avoid_: 资产库、静态设备表 / static asset sheet

**监控规则 / Monitoring rule**:
An administrator-configured rule in 「设备管理」(`Equipment management`) binding a mapped data source and selected devices to alarm codes and/or trend measurements, optional decision model screening, notification targets, shift contacts, and escalation schedules.
_Avoid_: 告警阈值、定时巡检任务 / standalone threshold

**恢复条件 / Recovery criteria**:
Administrator-confirmed continuous telemetry thresholds (metric, unit, operating condition, bounds, duration, and sample gap) used under 「维修与复查」(`Repair and verification`) to verify whether a device returned to normal readings. Confirming recovery never authorizes 「复产许可」(`Production release`).
_Avoid_: 复产许可、自动复机条件 / production release sign-off

**智能巡检策略 / Smart inspection policy**:
A governed reading-check rule under 「设备管理 → 智能巡检」(`Equipment → Smart inspections`) over devices and measurements from an enabled **监控规则** (`Monitoring rule`), supporting daily, risk-triggered, and post-repair checks, non-notifying 「试运行」(`Trial run`), and admin authorization.
_Avoid_: 定时任务、人工点检表 / generic cron job, paper checklist

### Organization & Collaboration / 组织与日常协同

**登录方式 / Sign-in method**:
A way to sign in to Archer with a password or an external account. Each configured external application can appear as a separate choice.

**账号绑定 / Account linking**:
Connecting an external identity to an existing Archer account so the member can sign in with the same roles and workspace memberships.

**平台登录策略 / Platform sign-in policy**:
The rule that determines which sign-in methods regular members may use to enter any workspace. Platform Owners and Admins retain password access.

**工作区 / Workspace**:
Tenant-level isolation boundary that separates members, **项目** (`Projects`), **数据源** (`Data Sources`), **语义模型** (`Semantic models`), **Wiki 知识库** (`Wiki`), and model credentials.
_Avoid_: 空间、租户、本地工作目录（指代文件夹时使用 **项目**） / space, local folder (use **Project** for folders)

**项目 / Project**:
A folder container inside a **工作区** (`Workspace`) organized around a unit of work, holding its **会话** (`Sessions`), project files, and **项目记忆** (`Project memory`).
_Avoid_: 工作区、目录、任务组 / task group

**会话 / Session**:
One continuous conversation inside a **项目** (`Project`); the primary unit of collaboration with **Archer**.
_Avoid_: 任务（避免与 **自动化任务** 混淆） / task (reserve **Automation task** for scheduled jobs)

**子代理 / Subagent**:
A delegated child **会话** (`Session`) started inside a root **会话** (`lead`) via `spawn` (fresh context) or `fork` (parent context snapshot) to run parallel work under approval-free `never` mode and non-widening sandbox bounds.
_Avoid_: 子任务、分身、后台机器人 / subtask, clone, background bot

**协作树 / Collaboration tree**:
The hierarchy rooted at `lead` (depth `0`) that connects a root **会话** (`Session`) and all its delegated **子代理** (`Subagents`), inspected from the sticky 「会话详情」 (`Session details`) drawer.
_Avoid_: 调用链、会话树、子进程树 / call chain, subprocess tree

**会话记忆 / Session memory**:
Per-session Markdown note (`.memory/<session-id>.md`) updated after settled **会话** (`Session`) turns, preserving manual notes alongside automated summaries for continuation and feeding candidate clues into **项目记忆** (`Project memory`).
_Avoid_: 上下文缓存、会话压缩 / context cache, compaction summary

**项目记忆 / Project memory**:
Cross-session plain-text Markdown document (`memory.md` with four fixed sections) distilled by a background pipeline from settled **会话** (`Sessions`), validated by deterministic code gates, and injected within budget as low-priority reference data.
_Avoid_: 长期记忆缓存、系统提示词记忆 / system-prompt memory

**插件 / Plugin**:
The left-rail entry 「插件」(`Plugins`) housing outbound MCP server integrations (under the 「Plugins」 tab) alongside 「Skills 技能」 (under the 「Skills」 tab). When referring to an individual integration, **插件** refers to an outbound MCP connector rather than a **Skill**.
_Avoid_: 用 **插件** 单独指代 **Skill** 规范包 / using **Plugin** to mean a standalone **Skill** package

**Skill / Skills 技能**:
A reusable task instruction package (`SKILL.md` plus optional assets) managed under 「插件 → Skills」(`Plugins → Skills`) that guides **Archer** to follow verified workflows; written 「Skills 技能」 in Chinese prose when paired.
_Avoid_: MCP 插件、脚本模板 / MCP plugin, script template

**智能体配置 / Agent profile**:
A reusable agent template (`AgentProfile`) combining system prompt, optional default chat **模型** (`Model`), tool allow/deny lists, **Skill** mounts, workbench skill scope, and safety guardrails.
_Avoid_: 角色模板、助手预设 / persona preset

**自动化任务 / Automation task**:
A scheduled or manually triggered **Archer** job whose output is archived in a **会话** (`Session`) or delivered to connected **消息渠道** (`Messaging channels`).
_Avoid_: 定时任务、计划任务、任务 / cron job, standalone "task"

**会话权限预设 / Session permission presets**:
Per-session execution boundaries: 「仅可查看」(`Read Only`), 「工作区内修改」(`Workspace Write`), and 「完全权限」(`Full access`), paired with human approval prompts for sensitive actions.
_Avoid_: 只读模式、工作区写入、完全访问

### Data, Knowledge & Self-Improvement / 数据、知识与自进化底座

**数据源 / Data source**:
Seamless connection to an external business database (MySQL, PostgreSQL, SQL Server, SQLite, ClickHouse, MongoDB, Redis) or a REST/Swagger API managed under 「数据接入」(`Data Ingestion`), supporting unified queries and controlled write actions guarded by draft confirmation and human approval.
_Avoid_: 外部库、数据连接器 / external DB, data connector

**工业本体 / Industrial Ontology**:
The core semantic foundation (`Ontology`) in **Archer** that unifies plant-wide business concepts, entity relationships, metric definitions, business rules, and controlled actions across teams and workbenches.
_Avoid_: 用 **语义模型** 代替 **工业本体** 指代全厂口径与规则底座 / using "data model" for plant-wide ontology

**语义模型 / Semantic model**:
The visual configuration interface under 「数据管理 → 语义模型」(`Semantic models`) used to define columns (dimensions), measures, joins/relations, and SQL-free query previews within the **工业本体** (`Industrial Ontology`).
_Avoid_: 数据模型、宽表定义 / wide table definition

**Wiki 知识库 / Wiki**:
Built-in knowledge compilation engine that parses imported documents and public web pages into source-cited summaries, entities, concept pages, and knowledge graphs (`@Wiki` retrieval, 「收录到 Wiki」/`Save to Wiki`, and 「审查提案」/`Review proposals`).
_Avoid_: 文档库、RAG 知识库 / plain RAG store

**工业 RSI / Industrial RSI**:
Recursive Self-Improvement (`Agent = Model + Harness`): optimizing the harness around the model by combining **工业本体** (`Industrial Ontology`), **长期记忆** (`Session memory` + `Project memory`), **Wiki 知识库** (`Wiki`), **Skills 技能** (`Skills`), and **智能体配置** (`Agent profiles`) under propose-commit separation, deterministic gates, and human review.
_Avoid_: 黑盒自学习、自动改规则、模型在线微调 / black-box self-training, online weight fine-tuning

### Models & Channels / 模型与集成

**模型中立 / Model neutrality**:
**Archer** neither bundles nor locks into a single model vendor; one **工作区** (`Workspace`) can connect cloud **模型服务商** (`Model providers`) and on-premises OpenAI-compatible private models in parallel and switch **模型** (`Models`) per **智能体配置** (`Agent profile`) or per **会话** (`Session`).
_Avoid_: 裸连公有云大模型、内置自有大模型 / raw cloud LLM, built-in proprietary LLM

**模型服务商 / Model provider**:
An upstream provider connection configured in Settings → Models (such as DeepSeek, OpenAI, Gemini, or an OpenAI-compatible private endpoint).
_Avoid_: 模型平台、API 供应商 / model platform

**模型 / Model**:
A callable model instance under a **模型服务商** (`Model provider`), categorized into chat models (`LLM`), **生图模型** (`Image generation models`), decision models (`JEV`), and forecasting models (`Forecasting`).
_Avoid_: 引擎、AI / engine

**生图模型 / Image generation model**:
A **模型** (`Model`) with purpose set to 「生图」(`Image`) under a multi-purpose **模型服务商** (`Model provider`), used for direct image generation, multi-turn image editing, and delegated **子代理** (`Subagent`) image tasks. Isolated from 「默认聊天模型」(`Default chat model`) and 「自动」(`Auto`) chat routing.
_Avoid_: 画图工具、文生图插件 / drawing tool, image plugin

**消息渠道 / Messaging channels**:
External messaging platforms integrated with **Archer** (Feishu, Slack, WeCom, DingTalk, QQ, WeChat, Telegram, Discord, WhatsApp) for chat interaction and **自动化任务** (`Automation task`) delivery.
_Avoid_: 聊天工具、外部 IM / chat app

### Documentation Platform / 文档站版本与多语言

**文档版本 / Doc version**:
A published version identifier (such as `v0.1`) declared in `versions.json`, served under `/<version>/<lang>/`. The `latest` alias points to the current default version and is served at `/latest/<lang>/`.
_Avoid_: 发布分支、文档标签 / doc branch

**文档语言 / Doc locale**:
Explicit site language segment (`zh` for Simplified Chinese, `en` for English) resolved automatically on language-less entry URLs from stored user preference (`localStorage`) and browser `navigator.languages`.
_Avoid_: 翻译目录、子站
