# CAD Toolbox & Custom Skills { #toolbox-and-skills }

The **CAD Toolbox** brings together 42 specialized workflows for mechanical design, manufacturability checks, fabrication prep, and engineering documentation, alongside **My skills** for uploading custom team research skills. All CAD tools stay scoped to **Smart R&D** and do not appear in the general **Skills** catalog.

## Open the Toolbox and Quick Tool Chips { #open-toolbox }

Inside any writable design project, access CAD tools from three places:

- **Quick chips above the composer**: Displays up to 4 ranked tool chips (2 on narrow screens) prioritized by your starred tools and project state. Clicking a chip inserts its `/skill` prompt into the composer.
- **More tools** above the composer: Opens the full **CAD Toolbox** popover.
- **Toolbox** wrench button in the Right Dock header: Opens the Toolbox while keeping your model or Overview visible.

![CAD Toolbox popover with categories and tools](../../../assets/workbenches/research/toolbox-popover.png)

## Browse the 42 Built-in Tools and Star Favorites { #browse-and-star }

The Toolbox organizes tools into 6 left-hand tabs:

| Tab | Contents |
| --- | --- |
| **Your tools** | Your starred favorites, saved per user across sessions. |
| **Design** | Parametric parts, assemblies, sheet metal, and circuit workflows (4 tools). |
| **Check** | FDM printing, CNC machinability, injection molding, FEA strength, fit clearance, drawing tolerances, and PCB DRC checks (14 tools). |
| **Make** | Slicing, CNC prep, sheet-metal DXF flat patterns, PCB fabrication outputs, renders, and standard parts (7 tools). |
| **Document** | Engineering drawings, exploded views, bills of materials (BOM), work instructions, PRDs, FMEA, and design reviews (17 tools). |
| **My skills** | Workspace-scoped custom **Smart R&D** skill packages. |

On every card you can:

- **Search**: Filter tools by keyword in the top search box.
- **Star / Unstar**: Add high-frequency tools to **Your tools** and boost them into the composer's quick chips.
- **Details and Add to chat**: Click **Details** to inspect the exact prompt and prerequisites, or **Add to chat** to insert the prompt into the composer so you can add dimensions, materials, or target paths before sending.

!!! note "Runtime availability notices"
    When a tool requires an engine unavailable on the current host (for example, `FEA` or `KiCad` on `linux/arm64`, or unconfigured `Blender` / `OrcaSlicer` paths), the card shows a disabled notice pointing to [Runtime Environment](../../settings/runtime-environment.md).

## Upload Custom Research Skills Under My Skills { #my-skills }

Package your team's CAD standards, review checklists, or scripts as a `.zip` or `.skill` archive:

1. Open **Toolbox** and switch to **My skills**.
2. Click **Upload skill** and select your `.zip` or `.skill` package. Archer scopes it automatically to **Smart R&D** so it stays out of general projects.
3. For each uploaded skill, you can:
   - Toggle **Enable / Disable** for workspace Smart R&D sessions.
   - Click **View** to inspect `SKILL.md` and bundled files.
   - Click **Replace package** to update the archive in place.
   - Click **Publish global copy** to share a verified skill copy.
   - Click **Delete** to remove obsolete team skills.

## Next Steps { #next-steps }

- Review Overview, 3D CAD Viewer, and export options: [Project Overview, CAD Viewer & Export](cad-and-overview.md)
- Check or install CAD runtime dependencies: [Runtime Environment](../../settings/runtime-environment.md)
- Troubleshoot imports, permissions, and runtime support: [Smart R&D FAQ](../../../help/research-faq.md)
