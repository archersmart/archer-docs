# RSI Self-Improvement { #rsi-self-improvement }

**Industrial RSI (Recursive Self-Improvement)** is the combined mechanism Archer uses to turn daily operating experience into organizational assets. Instead of relying on frequent model weight fine-tuning, it continuously improves the **Harness** around the model. It combines **Industrial Ontology**, **Long-term Memory**, **Wiki**, **Skills**, and **Agent Profiles** so agents become more accurate through real business use.

## Core Principle: Evolve the Harness, Not Just the Model { #harness-principle }

In open enterprise production environments, **Agent = Model + Harness**. Delivery accuracy rarely depends on base model weights alone. It also depends on metric definitions, SOPs, callable skills, and execution guardrails.

The conventional approach appends every new rule to a single system prompt. As that prompt grows, attention degrades, token costs rise, and governance breaks down. Archer splits evolvable context into five independent components. Each component is injected on demand, checked by its own gate, and auditable at any time:

<div class="archer-diagram-wrap archer-only-light" markdown="1">
![Archer RSI recursive self-improvement architecture diagram (light)](../assets/en/user-guide/rsi/rsi-harness-light.svg)
</div>

<div class="archer-diagram-wrap archer-only-dark" markdown="1">
![Archer RSI recursive self-improvement architecture diagram (dark)](../assets/en/user-guide/rsi/rsi-harness-dark.svg)
</div>

## Composable Capabilities: How the Five Components Work Together { #components }

RSI self-improvement is not a single toggle. It is a coordinated set of five product capabilities, each capturing organizational knowledge and operating experience at a different scope:

| Component | Scope | What It Captures | Write & Safety Gates | Documentation |
| --- | --- | --- | --- | --- |
| **Industrial Ontology (Semantic Models)** | Full workspace / Cross-workbench | Business concepts, field descriptions, measures, cross-table joins, and API read/write semantics. | AI enriches semantics and proposes dashed **Pending suggestions** in the relation graph. It never overwrites manual edits. Human review is required before activation, and SQL-free **Query preview** verifies results. | [Semantic Modeling Overview](semantic-modeling/index.md) · [API Semantic Modeling](api/semantic-modeling.md) |
| **Long-term Memory** (Session Memory + Project Memory) | Single session / Single project | Continuation progress (`.memory/<session-id>.md`) and confirmed cross-session facts (`memory.md` four sections). | **Propose-commit separation**: models can only propose line-level edits. Deterministic code gates validate writes before saving. Memory is injected as low-priority reference data. | [Project Memory](project-memory.md) |
| **Wiki** | Cross-project / Workspace-shared | Equipment manuals, SOPs, process specs, and verified solutions from chat. | Flows back via **Save to Wiki**. Content conflicts route automatically to **Review proposals** for human approval. | [Wiki Overview](wiki/index.md) · [Projects & Chat](wiki/use-in-projects.md) |
| **Skills** | Workspace / Global / Industry workbench | Standardized procedures, templates, and tool workflows for specific tasks. | Supports **Build with Archer**, package uploads, and auto hot-reload from shared `~/.agents/skills`, with deterministic source priority. | [Skills](skills.md) |
| **Agent Profiles (AgentProfile)** | Workspace / Project / Session | Role prompts, default chat model, tool allowlists, skill mounts, and safety guardrails. | Declarative rules stay decoupled from learned memory. Changes apply at workspace, project, or session scope. | [Agent Profiles](settings/agent-profiles.md) |

## Two-Level Self-Improvement Loop { #two-level-loop }

Archer structures self-improvement into two loops: **in-task (session-level)** and **cross-task (Harness-level)**.

### 1. In-Task Loop: Continuous Correction and Continuation Inside a Session

1. **Inject live context**: Before each turn, Archer loads the active [Agent profile](settings/agent-profiles.md) and its guardrails. It injects [Industrial Ontology](semantic-modeling/index.md) definitions, adds [Project memory](project-memory.md) within budget, and exposes enabled [Skills](skills.md).
2. **Execute with controls and evidence**: Archer queries business data using Industrial Ontology definitions and searches SOPs with `@Wiki` to cite source passages. Sensitive actions require human confirmation under [Session Permissions & Approvals](session-permissions.md), and full traces stay auditable.
3. **Update session memory automatically**: When a completed turn produces confirmed progress or decisions, Archer updates the session memory note under the project folder. Both manual notes and automated summaries are preserved so long tasks resume accurately in later turns.

### 2. Cross-Task Loop: Distill Experience and Feed It Back to the Team

1. **Refine the Industrial Ontology**: Under **Data Management → Data Ingestion → Semantic models**, run **Generate / Enhance with AI** to suggest new measures and cross-table joins. After you review suggestions in the relation graph and check results in **Query preview**, all workbenches use the updated definitions immediately.
2. **Distill project memory in the background**: After a session sits idle, a background pipeline combines session notes with raw tool evidence. It writes reusable facts into project memory so new sessions inherit them automatically.
3. **Save verified answers back to Wiki**: After a verified finding or troubleshooting procedure, click **Save to Wiki** below the reply to save it to a knowledge base. When a conflict occurs, Archer routes it to **Review proposals** for human review.
4. **Package recurring workflows as Skills**: Turn repeated report formulas, analysis procedures, or checklists into [Skills](skills.md) via **Build with Archer** or package upload. Enable them across your workspace or industry workbench.
5. **Bundle role capabilities into Agent Profiles**: Package verified prompts, a default model, tool scopes, skills, and guardrails into an [Agent profile](settings/agent-profiles.md). Bind it to a project or messaging bot so teammates reuse it immediately.

## Safety and Control Guardrails { #guardrails }

Without strict boundaries, self-improvement can write wrong definitions, unverified guesses, or sensitive credentials into long-term context. Archer enforces five built-in safeguards:

- **Human approval for ontology suggestions**: AI-generated descriptions and dashed join suggestions never overwrite manual settings. Business owners must confirm them before they take effect.
- **Propose-commit separation**: Neither the chat model nor the background distillation model can write memory files directly. Models propose line-level changes, and deterministic application code validates source evidence, secret denylists, sharing scope, deduplication, and byte budgets before writing to disk.
- **Memory is data, not instructions**: Project memory is injected as low-priority reference data. It never enters the system prompt and never grants extra tool or file permissions. Declarative rules stay in [Agent Profiles](settings/agent-profiles.md).
- If a saved answer **conflicts with existing knowledge**, editors can go to **Overview → Processing & to-dos** in the destination knowledge base and click **Review** to [compare both versions and resolve the conflict](wiki/read-and-explore.md#conflicts).
- **Full visibility, editing, pause, and reset**: You can edit raw text or clear all entries in the **Project memory** dialog. You can also pause learning at any time with **Learn from this project** or **Learn from this conversation** in the session menu.

## Run a Complete Self-Improvement Cycle { #walkthrough }

Use these five steps on a manufacturing analytics or equipment maintenance project to build team experience continuously:

### Step 1: Enrich and Approve the Industrial Ontology with AI

Open **Data Management → Data Ingestion → Semantic models** to add columns, measures, and cross-table relations for your databases or APIs. Run **Generate / Enhance with AI**. Review dashed **Pending suggestions** in the relation graph, approve valid joins, and verify metrics in **Query preview** without writing SQL.

![Semantic model relation graph and AI suggestion review](../assets/overview/semantic-relation-graph.png)

### Step 2: Confirm Project and Session Learning Are Enabled

Open `... → Project memory` from the project sidebar and confirm **Learn from this project** is enabled at the top left. As sessions run, Archer records confirmed project facts in four fixed sections and displays the current line count and byte budget at the top.

![Project memory dialog with distilled facts](../assets/user-guide/projects/project-memory-panel.png)

To exclude a temporary discussion or test from project memory, open **More session actions** in the top-right corner. Turn off **Learn from this conversation**.

![Learn from this conversation toggle in the session menu](../assets/user-guide/projects/session-learning-menu.png)

### Step 3: Save Verified Replies Back to Wiki

After completing a root-cause investigation or analysis in a Wiki-linked project, click the **Save to Wiki** icon below the reply. Choose the target knowledge base, confirm its linked projects and sharing scope, and click **Save to Wiki**. Archer compiles the entry into the knowledge graph and directs any conflicts to **Review proposals**.

![Save to Wiki dialog](../assets/wiki/capture-to-wiki.png){ width="480" }

### Step 4: Turn Recurring Procedures into Skills

Open **Plugins** in the left navigation bar, switch to the **Skills** tab, and click **+ Add → Build with Archer**, or upload a `.zip` / `.skill` package. Filter by **Workbench**, **Scope**, **Source**, **Status**, and **Category**, and use the **Workspace usage** switch to control team availability. If other tools on the same machine store shared skills in `~/.agents/skills`, Archer discovers and hot-reloads them automatically.

![Skills catalog and multi-facet filters](../assets/user-guide/basics/skills-catalog.png)

### Step 5: Assemble Capabilities in an Agent Profile

Open **Settings → Profiles** to package verified prompts, a default model, tool allowlists, Skills, and guardrail rules into one role profile. Set it as the **Default agent profile** in project settings so every teammate gets the full setup when starting a new session in that project.

![Agent profiles settings page](../assets/user-guide/settings/agent-profiles.png)

## Next Steps { #next-steps }

- Define columns, measures, cross-table relations, and API semantics: [Semantic Modeling Overview](semantic-modeling/index.md) · [API Semantic Modeling](api/semantic-modeling.md)
- Learn about session memory, the four sections of project memory, editing, and learning toggles: [Project Memory](project-memory.md)
- Manage custom skills, cross-tool shared skills, and workbench skills: [Skills](skills.md)
- Set up knowledge bases, search with `@Wiki`, and resolve review proposals: [Wiki Overview](wiki/index.md) · [Projects & Chat](wiki/use-in-projects.md)
- Bundle role prompts, skill mounts, and safety guardrails: [Agent Profiles](settings/agent-profiles.md)
