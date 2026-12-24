# Models & Parsing { #_1 }

Before you import sources, set up a working model provider and choose a knowledge maintenance model in Wiki settings. For document parsing, you can start with built-in parsing or add a MinerU connection as needed.

## 1. Add and verify a model

If you already have an enabled and verified model, skip to the next section.

1. Open **Settings → Models** in Archer.
2. Click **Add provider** in the **Model providers** section.
3. Choose a provider and enter a **Display name**. Enter the **API Key** as required by the provider. If you use a custom endpoint, enter the **Base URL**. Otherwise, follow the on-screen default endpoint hint.
4. Under **Choose Models**, click **Refresh model list** and select the models you need. You can also enter a provider model ID and click **Add ID**.
5. Click **Test connection** to check the service. Then click **Save and verify**. Wait for model verification to finish and confirm that the model is enabled.

![Model settings](../../assets/wiki/model-settings.png)

![Add model provider](../../assets/wiki/add-model-provider.png)

Your model provider issues the API Key. Keep it secure. If verification fails, check the endpoint URL, API key, model ID, network connection, and provider account quota.

## 2. Select the Wiki knowledge maintenance model

1. Select **Wiki** in the Settings sidebar.
2. Under **Knowledge maintenance model**, select an enabled and verified model and its provider.
3. Click **Save general settings** at the bottom of the page.

![Wiki settings](../../assets/wiki/wiki-settings.png)

Archer uses this model to generate and update Wiki knowledge pages. You can choose a different model for chat conversations separately. Confirm that the Wiki knowledge maintenance model is configured before you import sources.

## 3. Choose a document parsing method

Choose a parsing method in **Settings → Wiki → Document parsing → Parsing method**:

| Method | Best for | Requirements |
| --- | --- | --- |
| Built-in parsing | Getting started quickly or keeping document parsing local | Select **Built-in parsing** and save |
| MinerU | Parsing supported documents with a configured MinerU service | Service address and a valid MinerU API token |

When you choose an external parsing service, Archer sends supported file types to that service and uses built-in parsing for other formats. If an external service returns an error, check the error details and retry.

### Add a MinerU connection

1. In the **Document parsing** section, click **Add connection**.
2. Enter a **Connection name**, such as `mineru-team`. Use up to 63 lowercase letters, numbers, or hyphens. Start and end with a letter or number.
3. Enter the **API token**. Leave the service address blank to use the official MinerU service, or enter the URL of a compatible private service.
4. Click **Test connection** to verify the setup. After the check passes, select this connection under **Parsing method** and click **Save general settings**.
5. Return to the settings page. Confirm that the connection is selected and that its token is configured.

![Add parsing connection](../../assets/wiki/add-parser.png)

The screenshot shows an example without a token, which triggers the **Token missing** notice. Enter your own valid token and save to use the connection. When you change the parsing method, new parsing tasks use the new setting. Tasks already accepted and their retries keep their original configuration.

> When you use an external parsing service, Archer sends supported files to that service. When you use a remote model to generate knowledge, the model provider may also receive source content. Confirm that your sources are approved for these services before you import them.

## 4. Check runtime configuration

Open the **Wiki** list and expand **Runtime configuration**. You can view the current knowledge maintenance model and parsing engine. Administrators can click **Test connection** to check the configuration. Model tests send a real request and may incur a small usage charge. Built-in parsing runs locally and needs no remote connection test.

![Runtime configuration](../../assets/wiki/runtime-settings.png)

Next: [Create & Find](create-and-find.md).
