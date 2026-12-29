# Smart R&D FAQ { #research-faq }

## Do I need to configure a SQL database before using Smart R&D? { #no-sql-needed }

No. **Smart R&D** operates directly on **Design projects** and the local CAD engine without requiring a SQL or API data source. Once a workspace admin grants you **Smart R&D** access, you can create or import a project right away.

## Why do Design projects not appear in the regular sidebar project tree? { #cad-project-isolation }

Design projects carry a dedicated CAD project tag and stay isolated from the regular sidebar, general project lists, and global search so CAD artifacts and check JSON files do not clutter everyday workspaces. Manage all design projects from the **Smart R&D** landing page and the **Design projects** sidebar tree.

## Why does another member's project show Read-only review when opened by an admin? { #read-only-review }

To protect an engineer's active work, workspace admins can inspect members' design projects and sessions in **Read-only review** mode: 3D models and files can be viewed, while renaming, archiving, reference uploads, exports, manual CAD edits, and Toolbox actions stay disabled.

## Why do the 42 CAD tools not appear on the general Skills page? { #scoped-skills }

The 35 built-in CAD research skills (backing 42 Toolbox cards) and custom packages uploaded under **My skills** are scoped strictly to the **Smart R&D** workbench and the `research-cad` profile, keeping general **Skills** and standard conversations clean.

## Which file formats and limits apply when importing a CAD project? { #import-limits }

Project import supports `STEP`, `STL`, `GLB`, `DXF`, `3MF`, `PDF`, `Python` (`.py`), and related engineering files, up to **512 files** and **256 MiB** per project. Import copies files into a new design project and leaves your original local files untouched.

## Why are FEA or KiCad tools unavailable in the Toolbox? { #arm64-and-runtime }

Check dependency status under **Settings → Runtime environment**:
- On `linux/arm64` container deployments, `FEA` and `KiCad` are not supported and appear disabled in the Toolbox, while core CAD modeling and export continue to work.
- `Blender` and `OrcaSlicer` require configured local executable paths (platform admins on supported local macOS desktop builds can also install or repair `CAD Core` offline in one click). See [Runtime Environment](../user-guide/settings/runtime-environment.md).

## Why does the web app say Archer and CAD Viewer must share the same server address? { #viewer-same-origin }

Web deployments require the browser to load Archer and `/api/projects/*/cad-viewer/` from the same origin (scheme, host, and port). If you deploy behind a reverse proxy, make sure both paths are served through the same domain and protocol.

## Does clicking Export consume model tokens? { #export-no-llm }

No. **Export** in **Overview** packages current STEP, STL, engineering drawing PDFs, BOM, documents, pictures, and `RECEIPT.md` directly on the server without running an LLM turn.
