# Troubleshooting

## Cannot Open the Web App or Sign In { #web-access }

- Missing a provider button, unable to enter after authorization, or signed in to the wrong account? See [Troubleshoot external sign-in](user-guide/settings/account.md#sign-in-help).
- If the page does not load, check the full URL from your administrator. If your team requires an intranet or VPN connection, connect first and retry.
- If you see an invalid username or password error, verify your credentials with your administrator. If you forgot your password, ask your administrator to reset it. See [Sign In & Connect to Server](installation/web.md).
- If the page loads over HTTPS or WireGuard but clicking **Sign in** returns `403`, ask your administrator to check the trusted hosts setting. See [HTTPS & Reverse Proxy](installation/https-and-proxy.md#trusted-hosts).
- If the desktop app starts slowly or fails to connect to a remote server with a TLS or certificate error, use the **Retry** button or open the startup diagnostics panel to inspect the error; self-signed corporate certificates must be trusted by your operating system certificate store.
- If you cannot see team projects after signing in, check the active workspace first. Then ask your administrator to verify your access permissions.

## Model Verification Fails or Sessions Do Not Reply { #models-and-sessions }

1. Check that the session uses an available model in the current workspace.
2. If you see "Model usage quota is exhausted" or "Too many requests", check **Quota & balance** on the provider in **Settings → Models** (for supported providers), or switch to another available model and try again later.
3. If you see "The model ended before producing a reply (the stream may have been interrupted). Try again.", the upstream model disconnected mid-stream or returned only reasoning text. Archer retries recoverable drops automatically; resend your message or switch models to continue.
4. For a model you added yourself, open **Settings → Models**, click **Manage** on the provider under **Model providers**, review the failure reason, and verify the endpoint URL and credentials. For team-managed models, ask your administrator to check them.

## Replies Do Not Use My Attached File

1. Check whether the attachment filename appears on your sent message. If the file only sits in the **Session attachments** list, select **Use for next message** and send again.
2. Mention the filename and the exact pages, sheets, or columns to read in your message. If a scanned PDF contains only images, replace it with a version that has selectable text when possible.

## Cannot Connect to a SQLite Data Source { #sqlite }

If the connection test fails, check the file path, parent directory, and whether you restarted Archer or the server. Follow the step-by-step checklist in [Troubleshoot Opening SQLite Files](user-guide/data-sources/sqlite.md#troubleshoot).

## Reporting an Issue { #reporting }

When contacting your team administrator, include your Archer version, whether you use the desktop app or web app, the time of the issue, steps to reproduce it, and the exact error message. Mask passwords, API keys, and business data before sharing screenshots.
