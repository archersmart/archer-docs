# Upgrade Desktop App { #desktop-upgrade }

This guide explains how to update the Archer desktop app on your computer. Desktop updates upgrade only your local client and never upgrade or restart a remote Archer server. To upgrade a team server, see [Upgrade with Docker](docker.md).

## Option 1: Check and Update Inside the App { #in-app-update }

1. Click **Check for updates** in the desktop sidebar to check for new versions or security updates.
2. When an update is available, review the release summary and click **Download update**. Archer downloads the package and verifies its integrity automatically.
3. After download completes, finish installation based on your platform and build type:
    - **In-place update packages**: Click **Restart & install** and confirm the dialog to restart and apply the update.
    - **Installer handoff packages** (for example unsigned desktop builds): Click **Open installer** or **Reveal file** and follow your system installer wizard to install over the existing app.
4. If you prefer to update later, click **Remind later** or **Skip this version**. You can click **Restore skipped version** at any time.

!!! note
    - **Local mode**: Restarting to install interrupts active local sessions. Wait for running tasks to finish before restarting.
    - **Connected to a remote server**: Restarting the local desktop app updates only your client and does not interrupt tasks running on the remote server.
    - **Version jumps and enterprise policies**: If you see **Intermediate upgrade required**, upgrade to the specified intermediate version first. If the sidebar shows **Updates are disabled**, your administrator turned off automatic update checks via managed policy. Follow your team's internal distribution guide to get the installer.

## Option 2: Download and Install Manually { #manual-update }

If online update checks are unavailable or you work in an air-gapped network, install over the existing app manually:

1. Read the [Release Notes](../release-notes.md) for the target version to check for breaking changes or intermediate upgrade requirements.
2. Quit Archer completely. Back up important work files and `~/.archersmart/` in your user directory if needed.
3. Download the latest installer for your OS and chip architecture (macOS `.dmg`, Windows `.exe`, or Linux `.AppImage`) from the [Archer Releases page](https://github.com/archersmart/release/releases){ target="_blank" rel="noopener noreferrer" } (or your internal mirror) and install over the current version.

## Verify the Update { #verify }

Reopen Archer and confirm the interface reports the target version. Open existing projects and sessions, then send a test message to verify chat works normally. To configure update channels, check frequency, internal update feeds, or view managed policy diagnostics, see [Settings → About](../user-guide/settings/about.md#desktop-updates).
