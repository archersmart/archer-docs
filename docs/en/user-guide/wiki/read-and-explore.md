# Knowledge & Graph { #_1 }

## 1. Find sources or knowledge

1. Open the knowledge base and enter keywords in **Search resources and knowledge** at the top.
2. Select a matching source or knowledge page from the results.
3. You can also switch between **Resources** and **Knowledge** in the left sidebar to browse by category.

If content does not appear, confirm the active knowledge base and search terms. Then check the source processing status. Newly imported sources appear after processing finishes. If search indexing fails, a member with Edit access can run **Rebuild index**.

## 2. Read knowledge pages and citations

Select a page under **Knowledge** in the left sidebar to view source summaries, entities, or concepts. A page can show definitions, aliases, attributes, relationships, related knowledge, and source references.

The three categories organize knowledge as follows:

- **Summaries**: Summarize the main content of an imported source and link to knowledge pages generated from it. For example, an equipment maintenance manual summary helps you understand the manual quickly.
- **Entities**: Represent specific objects identified in sources, such as a machine, company, or software tool. An entity page records its name, attributes, and related items.
- **Concepts**: Explain ideas, methods, or principles from sources, such as "Preventive Maintenance" or "Repeat Positioning Accuracy". A concept page describes the meaning and conditions of use.

For example, the summary covers the full maintenance manual. "Robot A-17" becomes an entity page. The meaning of its parameter "Repeat Positioning Accuracy" becomes a concept page. Related pages link to each other.

Click any **Reference** on a page to open the linked source and check the original text and available page location. Always verify critical conclusions against the original source. Because models generate knowledge pages, human review is required.

Open **More actions** on a page to select **View info** or **Add to chat**. Available actions depend on the page and your permissions.

## 3. Explore the knowledge graph

![Knowledge graph example](../../assets/wiki/knowledge-graph.png)

This graph is for illustration only. Your actual graph reflects the sources and relationships in your knowledge base.

1. Select **Graph** in the left sidebar of the knowledge base, or click **Open graph** on **Overview**.
2. Click an entity or concept node to inspect its connections. Open its knowledge page when needed.
3. Use type and status filters to focus on relevant items. Use 1-hop or 2-hop depth to view direct connections or second-degree connections.
4. Use zoom in, zoom out, reset, and **Show all** to adjust the view.

The knowledge graph helps you discover connections across topics. To verify facts, open the corresponding knowledge pages and source references.

## 4. Check knowledge quality

On **Overview**, check **Needs attention**, failed tasks, and knowledge changes awaiting review. Members with Edit access can click **Check** to find structural or citation issues and follow the prompts to resolve them. Click **Reindex** to rebuild search and graph indexes without regenerating knowledge content.
