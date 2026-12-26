# Runtime Environment { #runtime-environment }

Open **Settings → Runtime environment** to view and manage engineering software dependencies on the Archer host. These runtimes support parametric CAD modeling, STEP export, finite element analysis (FEA), circuit inspection, rendering, and 3D print slicing in workbenches such as **Smart R&D**.

The top of the page displays the host platform and CPU architecture (`Archer host · Platform / Architecture`). Click **Check again** to re-detect the status of all components. Installing, repairing, and configuring paths require **platform administrator** permission.

![Runtime environment settings page](../../assets/user-guide/settings/runtime-environment.png)

## Supported Components { #components }

Archer organizes runtime components into three groups:

| Group | Component | Purpose |
| --- | --- | --- |
| CAD design | **CAD Core** | Model parametric parts and assemblies, preview them, and export STEP files. |
| CAD design | **FEA (finite element analysis)** | Estimate stress and deformation under static loads (requires Netgen and CalculiX). |
| Electronics design | **KiCad** | Create and check circuit schematics and PCB layouts. |
| Rendering and 3D printing | **Blender** | Render images and animations of CAD models. |
| Rendering and 3D printing | **OrcaSlicer** | Slice 3D models and generate G-code for 3D printers. |

Common status badges mean: `Checking`, `Ready` (verified and ready to use), `Detected` (executable found; run a workflow to confirm), `Unverified` (found but not yet verified at runtime), `Not installed`, `Incompatible` (version mismatch), `Restart required` (restart Archer after install or path change), and `Check failed`.

## Install or Repair CAD Core { #install-cad-core }

- **macOS desktop releases with bundled package**: Platform administrators click **Configure** on the **CAD Core** card to open its modal, then click **Install now** (or **Repair now** if the installation is broken or missing assets). Archer installs, verifies, and prepares the runtime in sequence. Wait for active sessions to finish, then quit and reopen Archer to activate the new runtime.
- **Linux, Docker, or builds without a bundled package**: Configure the CAD environment manually on the Archer host, or use a container image that includes CAD Core. To add FEA or KiCad tools, follow the host setup guide. The macOS installer script supports `--with-fea` and `--with-pcb`.

!!! note
    If the deployment sets the `ARCHER_CAD_RUNTIME` environment variable, Archer prefers that path. Remove `ARCHER_CAD_RUNTIME` before switching to the bundled managed installer.

## Configure Paths and Concurrency Limits { #configure }

Click **Configure** on a component card when tools live in custom locations or when you need to limit local resource usage:

- **Shared directory for CAD Core, FEA, and KiCad**: All three components share one managed CAD Python environment directory (the FEA and KiCad modals offer a **Configure in CAD Core** shortcut). In **CAD Core** configuration, enter the absolute path under **Manual CAD environment directory** or click **Choose folder**, then click **Save** and **restart Archer** to apply. When a custom path is saved, click **Restore automatic selection** to return to automatic detection. Choose the managed CAD Python environment directory rather than the standalone `KiCad.app`.
- **Executable paths for Blender and OrcaSlicer**: In the component modal, enter the absolute path under **Executable path** or click **Choose file** (on macOS, you can also select an `.app`), then click **Save**. When a custom path is saved, click **Restore automatic selection** to reset, or click **Open official download** to download an installer.
- **Max concurrent CAD engines**: In **CAD Core** configuration, set the maximum number of warm local CAD processes across projects (`1–16`, default `4`) and click **Save**. Archer evicts idle engines automatically when the limit is reached; changes apply immediately without restarting.

!!! tip
    If you view this page from the team web app or a remote connection, install the tools on the Archer host first. Then sign in as an administrator in the host's local desktop app to configure paths.
