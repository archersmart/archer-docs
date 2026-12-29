# Industry Workbenches Overview { #workbenches-overview }

Industry Workbenches are dedicated workspaces for manufacturing workflows, located in the **Industry Workbenches** drawer on the left rail. Every workbench shares the same **Data sources**, **Industrial Ontology (Semantic models)**, **Wiki**, **Project memory**, and **role-based access** foundation so teams work from one governed source of truth instead of isolated tools.

## Industry Workbenches vs. General Project Workbench { #vs-project-workbench }

- **General Project Workbench**: Best for open-ended conversations, ad-hoc file work, knowledge lookups, and scheduled automation tasks grouped by project.
- **Industry Workbenches**: Purpose-built views, form definitions, external write histories, and embedded AI chat tailored to recurring plant workflows such as sales order entry, equipment inspection, and scheduling.

## Built-in Industry Workbenches { #built-in-workbenches }

Archer includes five manufacturing workbenches that administrators enable and assign per workspace as needed:

| Workbench | Primary workflow | Guide |
| --- | --- | --- |
| **Smart R&D (Experimental)** | Isolated design projects, 2D sketching, 42-tool CAD Toolbox, 3D/drawing Viewer, and one-click delivery export | [Smart R&D Overview](research/index.md) |
| **Smart sales** | Sales order entry, multimodal order extraction, repeat/edit flows, delivery reminders, and order history tracking | [Sales Orders Overview](sales-orders/index.md) |
| **Equipment management** | Device registry, live telemetry and alarm monitoring, Agent root-cause analysis, smart inspections, and repair verification | [Equipment Management Overview](equipment/index.md) |
| **APS collaboration** | Scheduling queries, capacity checks, and work-order delivery alignment over business data and Industrial Ontology | Coming soon |
| **Smart supply chain** | Cross-department inventory status, material readiness, and purchasing exception analysis | Coming soon |

## Access and Data Prerequisites { #prerequisites }

- **Data sources and semantic models**: Seamlessly connects to existing business databases and REST / Swagger APIs, running queries and controlled write actions guarded by Industrial Ontology (semantic models), draft review, and human approval.
- **Role separation**: Platform admins and current workspace admins connect ERP sources, configure actions, and maintain forms and memory rules. Regular members run daily tasks inside enabled workbenches within their permission scope.
- **Pin for quick access**: Inside the **Industry Workbenches** drawer, you can pin frequently used entries (such as **Sales orders**) directly to the left rail for one-click switching.

## Next Steps { #next-steps }

- Start CAD design projects and engineering checks (Experimental): [Smart R&D Overview](research/index.md)
- Start multimodal sales order entry: [Sales Orders Overview](sales-orders/index.md) · [Sales Orders Setup](sales-orders/setup.md)
- Set up device registers, live monitoring, and smart inspections: [Equipment Management Overview](equipment/index.md) · [Equipment Setup](equipment/setup.md)
- Learn how underlying API connections and semantic actions work: [API Overview](../api/index.md) · [API Semantic Modeling](../api/semantic-modeling.md)
