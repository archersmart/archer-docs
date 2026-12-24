# Walkthrough Example { #_1 }

## Scenario: Build an equipment maintenance knowledge base

An equipment maintenance team wants to store equipment manuals, daily maintenance logs, and fault handling guides in one place. They also want project conversations to search those records and cite the source.

### Step 1: Configure models

An administrator adds and verifies a model in **Settings → Models**. Next, open **Settings → Wiki** and choose a provider and a **Knowledge maintenance model**. Select **Built-in parsing** as the parsing method and click **Save general settings**. If the team needs MinerU later, add a MinerU connection based on your environment.

### Step 2: Create the knowledge base and folders

Open **Wiki → New Wiki** and enter:

- **Knowledge library name**: `Equipment Maintenance Knowledge Base`
- **Description**: `Equipment operating procedures, maintenance logs, and troubleshooting guides`

After creation, open **Resources** and create three folders: "Equipment Manuals", "Maintenance Logs", and "Fault Cases".

### Step 3: Import sources and review results

1. Click **Import source**, select an equipment manual PDF, and set **Destination folder** to "Equipment Manuals".
2. Check task status under **Source processing** on the **Overview** page and wait for processing to finish.
3. Open the source and inspect **Parsed text**. If **Linked** view is available, compare the original pages against the parsed text.
4. Open the generated pages under **Knowledge** to verify equipment details, procedures, and source citations.

### Step 4: Grant permissions and link a project

In **Members and permissions**, assign **Reader** to reference users and **Contributor** to members who upload sources. Assign **Editor** to members who maintain content. Next, in **Linked projects**, select "Equipment Maintenance Project" and confirm that automatic retrieval is on.

### Step 5: Ask questions in chat

Open "Equipment Maintenance Project", turn on the **Wiki** toggle near the input box, and send:

> `@wiki Based on the Equipment Maintenance Knowledge Base, what items must be checked before starting the equipment? List the sources.`

Check the citations in the reply and open the original manual to verify them. If Archer finds no evidence, verify that source processing finished, that the project link is active, and that you have Read access. Then include a more specific equipment name or import additional sources.

### Step 6: Maintain over time

Import new manuals and maintenance logs into their matching folders as they arrive. Review **Needs attention**, failed tasks, and member permissions on **Overview** regularly. When a project no longer needs the knowledge base, turn off automatic retrieval for that project or remove the project association.
