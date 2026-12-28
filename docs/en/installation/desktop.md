# Desktop Installation { #_1 }

Download the desktop installer to run Archer on your computer in minutes. The local edition requires no server or database setup. You can start chatting right away or connect to your team's Archer server at any time.

## Download and Install { #install }

Open the [Archer Releases page](https://github.com/archersmart/release/releases){ target="_blank" rel="noopener noreferrer" }, pick the latest release, and download the installer for your system:

| Operating system | Package format | Installation steps |
| --- | --- | --- |
| macOS | `.dmg` | Double-click the package, drag Archer into **Applications**, and open it. |
| Windows | `.exe` | Double-click the installer and click **Next** through the setup wizard. |
| Linux | `.AppImage` | Make the file executable (`chmod +x Archer-*.AppImage`), then double-click or run it from a terminal. |

!!! tip
    If multiple packages exist for your OS, match your processor architecture: choose `arm64` for Apple Silicon Macs and `x64` for most other macOS and Windows computers.

## First Launch { #first-launch }

- **Use locally on your computer**: Open Archer and follow [Quickstart](../quickstart.md) to pick a project folder and send your first message. All local data stays on your computer over loopback HTTP with no certificates or sign-in required.
- **Connect to a team server**: If your team already hosts an Archer server, click **Connect to another server** on the welcome or sign-in screen and enter the `https://` address from your administrator. See [Sign In & Connect to Server](web.md). If the server uses built-in internal HTTPS, install the administrator's root CA (`archer-ca.crt`) into your OS trusted root store once so both browsers and the Archer desktop app trust it.

## Update to a New Version { #update }

You can update online from inside the desktop app by clicking **Check for updates**, or download a newer installer from the Releases page to install over the existing app. See [Upgrade Desktop App](../upgrade/desktop.md) for full steps, intermediate version requirements, and notes.
