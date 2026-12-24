# General Settings { #_1 }

Open **Settings → General** (shortcut `⌘ + ,`) to configure default session permissions, interface language, appearance theme, conversation layout, Enter-key behavior while busy, and debug options. All options save as local client preferences and apply immediately.

![General settings](../assets/user-guide/preferences/general-settings.png)

## Settings Reference { #options }

| Setting | Options and Description |
| --- | --- |
| Permission | Sets the default permission preset for new sessions (such as `Read Only` or `Workspace Write`). See [Session Permissions & Approvals](session-permissions.md) for permission boundaries. |
| Language | `中文` / `English`. You can also switch languages at the bottom of the sign-in page. |
| Appearance | `Light` / `Dark` / `System`. You can also switch themes at the bottom left of the sign-in page. |
| Font size | Adjusts message text size in the conversation area only. |
| Home title | Customizes the heading displayed above the Home task input box. Changes save automatically. |
| Conversation display | `Normal` / `Compact`. **Compact** collapses intermediate process steps for completed turns, which makes long sessions easier to scan. |
| Enter key when busy | Controls what pressing `Enter` does while the agent is generating a reply: `Queue` (sends automatically after the current turn ends) or `Send immediately`. Regardless of your choice, pressing `⌘ + Enter` (`Ctrl + Enter` on Windows / Linux) always triggers the other behavior. |
| Debug mode | `Off` / `On`. Enables session log diagnostics, industry workbench debug views, and attachment file location links for troubleshooting. |

!!! note
    Development builds also show a **Developer mode** toggle to expose sidebar developer tools such as the chart playground. Production releases hide this option.

## Related Settings { #related }

- Customize keyboard shortcuts: see [Keyboard Shortcuts](settings/shortcuts.md).
- Configure local or server proxies: see [Network](settings/network.md).
- Browse all settings pages: see [Settings Overview](settings/index.md).
