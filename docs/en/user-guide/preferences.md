# General { #_1 }

Open **Settings → General** (shortcut `⌘ + ,` on macOS or `Ctrl + ,` on Windows and Linux) to configure default session permissions, interface language, appearance theme, conversation layout, busy Enter-key behavior, and debug options. Platform administrators can also adjust server-side **Backend logs** at the bottom of the page. All changes save automatically and apply immediately.

In the local desktop app or web app, the **Open config file** button in the top-right corner opens the local configuration file (`~/.archersmart/archer/settings.json`). This button is hidden when the desktop app is connected to a remote server.

![General settings](../assets/user-guide/preferences/general-settings.png)

## Interface and Session Preferences (Local Device) { #options }

The options below save as local client preferences on this device and do not affect other devices or server settings:

| Setting | Options and Description |
| --- | --- |
| Permission | Sets the default permission preset for new sessions: `Read Only`, `Workspace Write` (default), or `Full access`. Selecting **Full access** opens an **Enable Full access?** risk confirmation dialog; check **I understand the risks and want to continue** and click **Enable Full access** to apply. See [Session Permissions & Approvals](session-permissions.md) for permission boundaries. |
| Language | `中文` (default) / `English`. You can also switch languages at the bottom of the sign-in page. |
| Appearance | `Light` / `Dark` / `System` (default). You can also switch themes at the bottom left of the sign-in page. |
| Font size | Adjusts message text size in the conversation area only using `−` / `+` (`12px`–`17px`, default `14px`). |
| Home title | Customizes the heading displayed above the Home task input box (up to `80` characters, saved automatically; clearing restores the default title). |
| Conversation display | `Normal` / `Compact` (default). **Compact** collapses intermediate process steps for completed turns, which makes long sessions easier to scan. |
| Enter key when busy | Controls what pressing `Enter` does while the agent is generating a reply: `Queue` (default, sends automatically after the current turn ends) or `Send immediately`. Regardless of your choice, pressing `⌘ + Enter` (`Ctrl + Enter` on Windows / Linux) always triggers the other behavior. |
| Debug mode | `Off` (default) / `On`. Enables session log diagnostics, industry workbench debug views, and attachment file location links for troubleshooting. |

!!! note
    Development builds also show a **Developer mode** toggle to expose sidebar developer tools such as the chart playground. Production releases hide this option.

## Backend Logs (Platform Admins Only) { #backend-logs }

Visible only to **platform administrators** (`admin` / `owner`). Changes save to the server automatically and take effect immediately without restarting Archer (click **Retry** if a save fails):

| Setting | Options and Description |
| --- | --- |
| Log level | `Use startup setting (<value>)` (default), `DEBUG`, `INFO`, `WARN`, or `ERROR`. Switch temporarily to `DEBUG` when troubleshooting, then restore the default or `INFO` to limit log volume. |
| Log format | `Use startup setting (<value>)` (default), `Text`, or `JSON`. Choose `JSON` when forwarding logs to a centralized log pipeline. |

## Related Settings { #related }

- Customize keyboard shortcuts: see [Keyboard Shortcuts](settings/shortcuts.md).
- Configure local or server proxies: see [Network](settings/network.md).
- Browse all settings pages: see [Settings Overview](settings/index.md).
