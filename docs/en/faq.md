# General FAQ { #faq }

## Should I choose the desktop app or the web app?

Install the [desktop app](installation/desktop.md) to run Archer on your own computer. If your team already hosts an Archer server, open the URL from your administrator in a browser and [sign in](installation/web.md).

## Where do I find the initial password for first sign-in?

After initial deployment, the built-in administrator username is `admin`. The initial password appears in the server's first-start logs. If you cannot view those logs, run `docker compose exec archer docker-entrypoint.sh agentd bootstrap-password` in the directory containing `docker-compose.yml` for Docker Compose deployments. For standalone deployments, run `archer bootstrap-password` on the host. You must set a new password after signing in. See [Sign In & Connect to Server](installation/web.md).

## What if I forget my password?

Ask your administrator to reset your password in **Access & permissions → Users**. If the administrator password is lost, contact your deployment operator.

## What if I cannot find a previous session?

First check that you are in the right workspace, then use **Search** in the sidebar. You can restore archived sessions from [Recovery](user-guide/projects-and-sessions.md#find-and-restore). Archived projects can also be restored from Recovery without losing files or conversation history.

## Can I connect my own model?

Yes. If your model service exposes an OpenAI-compatible API, follow [Connect an OpenAI-Compatible Model](user-guide/models.md#openai-compatible) to configure and verify the connection.

## What if I cannot find a model?

Check that the model has been added and verified in the current workspace. If you do not have permission to edit shared settings, contact your workspace administrator. See [Model Configuration](user-guide/models.md).

## What if a model stays in "Verification failed"?

Open **Manage** on the provider card to inspect the error, or run **Test connection** to diagnose it. Common causes include an invalid API key, insufficient account quota, or an unreachable endpoint URL. See [Model Configuration](user-guide/models.md).

## Does switching models mid-session affect earlier messages?

No. Switching models applies only to future replies, and earlier messages stay unchanged. The session remembers your manual selection for subsequent turns until you pick another model or switch back to **Auto**. See [Switch Models in a Session](user-guide/models.md#switch-in-session).

## What if an Archer reply fails?

When a reply fails, an error card appears in place of the response (for example, quota exhausted or too many requests). Archer retries some transient errors automatically. For other errors, follow the on-screen guidance and send your message again. See [Troubleshooting](troubleshooting.md#models-and-sessions) for more steps.
