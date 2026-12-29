# Smart R&D Overview { #research-overview }

!!! info "Experimental feature"
    The **Smart R&D** CAD workbench is currently **Experimental**. Workflows, CAD runtime dependencies, and platform support are actively evolving.

The **Smart R&D** workbench lives under **Industry Workbenches → Smart R&D**. Built for mechanical, electronics, and manufacturing design engineers, it combines isolated **Design projects**, 2D sketch drafting and templates, embedded 3D CAD and engineering drawing views, a 42-tool **CAD Toolbox**, and one-click supplier package export without running an LLM turn.

## How Smart R&D Differs From the General Project Workbench { #vs-general-workbench }

- **No SQL data source required**: Open **Smart R&D** and create or import a project immediately—no database or API setup is needed first.
- **Dedicated design projects**: Each authorized member can maintain multiple separate **Design projects** (for example, `Motor cooling bracket` or `Spindle end cap`), each holding its own CAD models, drawings, checks, exports, and sessions. Design projects stay hidden from regular sidebar project trees and global search.
- **Workbench-scoped CAD Toolbox and skills**: The 35 built-in CAD research skills (backing 42 Toolbox cards) and team custom research skills apply only inside **Smart R&D**, keeping the general **Skills** catalog and standard chat profiles uncluttered.

## Roles and Permissions { #roles-and-permissions }

| Role | Capabilities |
| --- | --- |
| **Workspace member with Smart R&D access** | Create, import, rename, duplicate, archive, and restore **their own** design projects; use Sketch, CAD Toolbox, 3D/drawing viewers, and package export. |
| **Workspace admin / Platform admin** | Automatically granted Smart R&D access. In addition to managing their own projects, admins can inspect other members' design projects and sessions in **Read-only review** mode without altering files or running edits. |

!!! note "Revoking access"
    When a workspace admin revokes a member's **Smart R&D** access in [Workspaces & Members](../../access/workspaces.md), active runs across that member's design projects stop immediately and subsequent project or CAD Viewer requests are blocked.

## Runtime Environment Requirements { #runtime-requirements }

- **Core CAD capabilities**: Both the desktop app and Docker web deployment support parametric modeling, STEP / STL / GLB / DXF previews, and engineering drawing export.
- **Checking runtime status**: Open **Settings → Runtime environment** to inspect `CAD Core`, `FEA (finite element analysis)`, `KiCad`, `Blender`, and `OrcaSlicer`; see [Runtime Environment](../../settings/runtime-environment.md). Platform admins on supported macOS local desktop installs can install or repair `CAD Core` offline in one click and set maximum concurrent CAD engines.
- **Platform notes**: On `linux/arm64` containers, `FEA` and `KiCad` are unavailable and their Toolbox cards show clear disabled notices. In web mode, open Archer and the CAD Viewer from the same server origin.

## End-to-End R&D Workflow { #end-to-end-flow }

1. **Start or import a project**: Describe a part with a 2D **Sketch**, pick from 11 engineering templates across 4 categories, or import existing CAD folders; see [Create, Import & Sketch](projects-and-sketch.md).
2. **Design, review, and export**: Iterate in chat alongside the pinned **Overview**, edit 3D parameters or annotate drawings in the CAD Viewer, and export a supplier ZIP package; see [Project Overview, CAD Viewer & Export](cad-and-overview.md).
3. **Run CAD Toolbox workflows and team skills**: Use 42 built-in design, check, make, and document workflows and upload custom team skills under **My skills**; see [CAD Toolbox & Custom Skills](toolbox-and-skills.md).
