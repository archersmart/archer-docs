# Project Overview, CAD Viewer & Export { #cad-and-overview }

Inside any **Design project**, the workspace splits into two panes: the chat conversation with contextual quick tools on the left, and the Right Dock on the right housing the pinned **Overview** alongside **CAD model**, **Drawing**, and **Document** tabs.

![Smart R&D project workspace and Overview panel](../../../assets/workbenches/research/project-overview.png)

## Track Design Status in Overview { #project-overview }

The **Overview** tab stays pinned first in the Right Dock and summarizes the current build state:

- **Header status and actions**: Shows the project name, overall check badge (**Passed**, **Needs a fix**, **Needs review**, **No checks yet**, or **Read-only review**), plus **Export**, **Open part**, and the `···` menu (**Open project folder** / copy path, **Refresh files**, **Rename**, **Duplicate**, **Project properties**, **Archive project**).
- **Hero summary card**: Displays the cover render, Markdown summary, key metadata (**Material**, **Parts**, **Last build** / **Latest file update**), and quick buttons for **Drawing** and **Parts list**.
- **Checks, Sizes, Open actions, and Decisions**: Collapsible cards summarize DFM/FEA/tolerance checks from `checks/*.json`, bounding dimensions, open engineering questions, and recorded decisions. Click any item in **Open actions** to send it straight into chat.
- **Categorized file browser and reference uploads**:
  - Filter across **All**, **CAD**, **DXF drawings**, **Documents**, and **References**, search by name, and toggle Grid/List view.
  - Click **Upload references** or drag PRDs, datasheets, or reference STEP/PDF files into the panel to copy them into `brief/references/` (up to 20 files / 64 MiB per upload).
  - For `.py` model scripts, clicking the card opens the source while clicking **View model** opens the built 3D solid in the CAD Viewer.

## Review and Edit in the Embedded CAD Viewer { #cad-viewer }

Clicking **Open part**, any supported CAD file (`.step`, `.stp`, `.stl`, `.xbf`, `.glb`, `.dxf`, `.3mf`, `.kicad_pcb`, `.kicad_sch`), or an engineering drawing PDF opens a **CAD model** or **Drawing** tab:

- **3D parts and assemblies**: Provides a FeatureManager tree and modeling ribbon (localized for both Chinese and English), assembly inspection, and **Isolate to edit** to open sub-parts in separate tabs.
- **Two-way sync for manual edits**: Manual parameter edits made in the 3D Viewer rebuild the model and silently queue a change summary that rides along with your next chat message so the agent stays in sync.
- **Drawing markup and Quick Edit**: Open a multi-sheet drawing PDF, circle or annotate changes with the pencil tool, and type a quick-edit note. Archer attaches the annotated screenshot (up to 5 markups per draft) and sends it to chat for automated model and drawing updates.
- **Unbuilt scripts**: Opening a `.py` script before its model is built displays the source code with **Build in chat** and **Repair in chat** shortcuts.

!!! note "Desktop vs. web behavior"
    Packaged desktop builds load the local CAD Viewer over an internal desktop protocol. In web deployments, Archer and the CAD Viewer must be accessed from the same server origin. When an admin inspects another member's **Read-only review** project, the Viewer opens in read-only viewing mode.

## Export Delivery Packages Without an LLM Turn { #export-package }

Export supplier-ready ZIP archives directly from **Overview** without running an agent turn:

1. Click **Export** in the **Overview** header.
2. Click **Export all**, or pick specific categories (**STEP**, **STL**, **Drawings**, **Bill of materials**, **Documents**, **Pictures**) and click **Export selected**.
3. Archer collects and converts current build outputs as needed, writes a `RECEIPT.md` manifest, and downloads a ZIP archive (up to 1 GiB).
4. Completed exports appear under **Recent exports** in **Overview** so you can inspect receipts or re-download packages without cluttering the regular file grid.

![Project Overview export category popover](../../../assets/workbenches/research/project-export.png)

## Next Steps { #next-steps }

- Run DFM, FEA, drawing, and manufacturing workflows: [CAD Toolbox & Custom Skills](toolbox-and-skills.md)
- Check local or server CAD runtime dependencies: [Runtime Environment](../../settings/runtime-environment.md)
