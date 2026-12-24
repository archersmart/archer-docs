# Wiki Overview { #wiki }

## What Wiki is

Wiki is the built-in knowledge base feature in Archer. You import documents and public web pages into a knowledge base. Archer parses these sources and generates knowledge pages. You can browse and search these pages, or let Archer search them in project conversations and cite the original sources.

For example, you can import equipment operating procedures, maintenance logs, and troubleshooting guides into an "Equipment Maintenance Knowledge Base". Team members can read the generated knowledge pages. They can also ask in a linked project conversation: "What should I check first when equipment fails to start?"

## What problems it solves

- **Centralized knowledge lookup**: Organize files and web pages by topic instead of searching across multiple locations.
- **Clear knowledge relationships**: Review generated summaries, entities, concepts, and the knowledge graph built from your sources.
- **Grounded project conversations**: Link knowledge bases to projects so Archer searches relevant sources and cites them in answers.
- **Team sharing and maintenance**: Administrators assign Reader, Contributor, or Editor permissions by role. One knowledge base can link to multiple projects.

## Key terms to know first

| Term | Meaning |
| --- | --- |
| Workspace | The boundary that organizes projects and knowledge bases. Check the active workspace in the top-right corner first. |
| Knowledge base | A collection of sources and knowledge pages focused on one topic, such as "Equipment Maintenance Knowledge Base". |
| Source | An imported original file or public web page. You can organize sources in folders. |
| Knowledge page | A summary, entity, or concept page generated from your sources, with source citations. |
| Knowledge graph | A graph of nodes and links that shows entities, concepts, and their relationships. |
| Parsing engine | A tool that converts files into structured text for downstream knowledge generation. |
| Knowledge maintenance model | The model that generates and updates knowledge pages from parsed sources. |
| Project association | The link that defines which knowledge bases a project can use as knowledge sources. |

## End-to-end workflow

1. Add and verify a model in **Settings → Models**. Then choose a knowledge maintenance model and document parsing method in **Settings → Wiki**.
2. Open **Wiki**, create a knowledge base, and import files or public web pages.
3. Wait for processing to finish. Check the results and citations in **Overview**, **Resources**, and **Knowledge**.
4. Grant member permissions, link projects, and enable project automatic retrieval as needed.
5. Turn on Wiki in project conversations to ask questions about your sources. Save useful answers back to the knowledge base when needed.
6. Check pending items and failed tasks regularly. Keep sources and member permissions up to date.

## Who does what

Administrators create knowledge bases, assign member permissions, and link projects. Readers view sources and knowledge pages. Contributors can also import new sources. Editors can maintain existing content. For the full permission matrix, see [Members & Permissions](members-and-management.md).

> Project associations control which knowledge bases a project can use. Member access to the content still depends on knowledge base permissions.
