# Create, Import & Sketch { #projects-and-sketch }

Opening **Industry Workbenches → Smart R&D** with no project selected displays the Smart R&D landing page. Start a **Design project** by describing a part with a 2D sketch, choosing one of 11 engineering templates, or importing an existing folder of CAD files and drawings.

## Explore the Smart R&D Landing Page { #landing-view }

The landing page places the **Describe your part** prompt composer at the top and your **Your projects** thumbnail grid below (including **Read-only review** projects for admins).

![Smart R&D landing page and design projects grid](../../../assets/workbenches/research/landing-and-projects.png)

- **Pin to the left rail**: Hover over **Smart R&D** in the **Industry Workbenches** drawer and click the pin icon to pin it to the left navigation rail. Clicking **Smart R&D** again while inside a project returns to this landing page.
- **Prompt to project**: Keep **Project** set to **New design project** (or choose an existing writable project), describe the part, and send. Archer creates the project and starts the `research-cad` agent to build the initial draft.

## Draft With a 2D Sketch { #sketch-drafting }

When geometry is faster to draw than describe:

1. Click **Sketch** in the landing composer to open **Draw a sketch**.
2. Sketch rough outlines and callouts with **Select**, **Line**, **Rectangle**, **Circle**, **Arrow**, **Dimension**, and **Text** (plus **Undo**, **Clear**, fullscreen toggle, and `Shift` snapping).
3. Rough shapes are fine—**only the numbers you type in dimension callouts are treated as exact sizes**.
4. Click **Attach sketch**. Archer attaches both `sketch.png` and a structured geometric description (`sketch.txt`) to your prompt.

![Interactive 2D sketch canvas modal](../../../assets/workbenches/research/sketch-canvas.png)

## Create From Engineering Templates { #create-from-template }

1. Click **New** in **Your projects** to open the **New** template dialog.
2. Pick from 11 built-in templates across 4 categories:
   - **CAD**: `Part` (opens directly in CAD tools), `Assembly`, `Sheet metal part`
   - **Electronics**: `Circuit board` (KiCad schematic and PCB layout)
   - **Robotics**: `Robot description` (URDF), `MuJoCo scene`
   - **Documents**: `Product requirements (PRD)`, `Engineering requirements`, `FMEA`, `Design review`, `Blank project`
3. Enter a project name. Hardware templates let you choose **Units** (`Millimeters` or `Inches`), and adding details in **What it is** automatically sends the initial generation prompt after creation.

![New design project template modal](../../../assets/workbenches/research/new-project-templates.png)

## Import Local CAD Files or Folders { #import-project }

1. Click **Import** in **Your projects** (or drag files or a folder directly onto the section).
2. Select files or a folder (`STEP`, `STL`, `GLB`, `DXF`, `3MF`, `PDF`, `Python`, and related engineering files; up to **512 files** and **256 MiB** per project).
3. Verify the project name, file count, and detected model count in the preview, then click **Import 1 project**. Your original local files stay untouched—Archer copies them into the new design project.

## Manage Design Projects and Sessions in the Sidebar { #manage-project-tree }

While in **Smart R&D**, the sidebar displays the **Design projects** tree:

- **Project actions (`···` menu)**: Open Project Wiki, open Project memory, **Pin project**, **Rename**, **Duplicate** (including files), edit **Project properties** (material and Markdown summary), set default Agent profile (**Follow workbench default**), or **Archive project**.
- **Restore archived projects**: Expand **Archived projects** at the bottom of the tree and click **Restore** beside any archived project.
- **Sessions**: Expand a project to switch between its sessions, or rename, copy session ID, fork, pin, and archive sessions.

## Next Steps { #next-steps }

- Review Overview cards, 3D Viewer interactions, drawing annotations, and package export: [Project Overview, CAD Viewer & Export](cad-and-overview.md)
- Explore the 42-tool CAD Toolbox and team custom skills: [CAD Toolbox & Custom Skills](toolbox-and-skills.md)
