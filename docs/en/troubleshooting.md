# Troubleshooting

## Cannot Open the Web App or Sign In { #web-access }

- If the page does not load, check the full URL from your administrator. If your team requires an intranet or VPN connection, connect first and retry.
- If you see an invalid username or password error, verify your credentials with your administrator. If you forgot your password, ask your administrator to reset it. See [Sign In & Connect to Server](installation/web.md).
- If the page loads over HTTPS or WireGuard but clicking **Sign in** returns `403`, ask your administrator to check the trusted hosts setting. See [HTTPS & Reverse Proxy](installation/https-and-proxy.md#trusted-hosts).
- If you cannot see team projects after signing in, check the active workspace first. Then ask your administrator to verify your access permissions.

## Model Verification Fails or Sessions Do Not Reply { #models-and-sessions }

1. Check that the session uses an available model in the current workspace.
2. If you see "Model usage quota is exhausted" or "Too many requests", switch to another available model or try again later.
3. For a model you added yourself, open **Settings → Models**, click **Manage** on the provider under **Model providers**, review the failure reason, and verify the endpoint URL and credentials. For team-managed models, ask your administrator to check them.

## Replies Do Not Use My Attached File

1. Check whether the attachment filename appears on your sent message. If the file only sits in the **Session attachments** list, select **Use for next message** and send again.
2. Mention the filename and the exact pages, sheets, or columns to read in your message. If a scanned PDF contains only images, replace it with a version that has selectable text when possible.

## Cannot Connect to a SQLite Data Source { #sqlite }

If the connection test fails, check the file path, parent directory, and whether you restarted Archer or the server. Follow the step-by-step checklist in [Troubleshoot Opening SQLite Files](user-guide/data-sources/sqlite.md#troubleshoot).

## Reporting an Issue { #reporting }

When contacting your team administrator, include your Archer version, whether you use the desktop app or web app, the time of the issue, steps to reproduce it, and the exact error message. Mask passwords, API keys, and business data before sharing screenshots.
