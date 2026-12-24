# Credentials

Credentials verify identity. A **Login session** represents a user's active sign-in state. An **API Key** is a secret key that programs use to call Archer APIs.

## View credentials

Open **Access & permissions → Credentials**. Search by name, user, or description. Use **User scope** and **Token type** to filter login sessions or API keys. The list shows each credential's status, **Last used** time, and **Expires** time. Click **Refresh** to reload the list.

![Credentials list](../../assets/user-guide/access/credentials-list.png)

## Create an API Key

1. Click **Create API Key**.
2. Enter **Name**, optionally enter **Description**, and choose a **Lifetime**.
3. Click **Create API Key**. Copy and save the key immediately after creation, then click **Done**.

![Create API Key dialog](../../assets/user-guide/access/create-key.png)

!!! note
    Archer shows the secret key only once at creation. A new API Key belongs to the currently signed-in account. Never put API keys in public documents or screenshots.

## Revoke credentials

Find the target login session or API Key in the list and click **Revoke**. Confirm to invalidate the credential immediately. Revoking your current login session signs you out. Revoking an API Key immediately blocks requests that use it, so update clients with a valid credential.
