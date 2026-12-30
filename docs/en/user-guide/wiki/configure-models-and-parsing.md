# Models & Parsing { #_1 }

Before importing sources, check which model generates knowledge pages and how Archer extracts text from documents. Platform administrators can set defaults. Administrators can also [customize one knowledge base](#library-settings).

## Check the current settings

Open **Wiki** and click **Runtime** in the upper-right corner to see the default knowledge maintenance model and parsing engine. Built-in parsing runs locally. If you use an external parsing service, a platform administrator can click **Test connection** to check it.

![Wiki runtime showing the configured knowledge maintenance model and built-in parser](../../assets/wiki/runtime-settings.png){ width="420" }

## Set the default model and parser

1. As a platform administrator, open **Settings → Models**. Confirm that the model is enabled and verified. If needed, [add a model provider and model](../models.md) first.
2. Open **Settings → Wiki** and choose a **Knowledge maintenance model**. Archer uses it to generate and maintain knowledge pages. You can choose a different model for chat.
3. Under **Document parsing**, select **Built-in parsing** or an existing [MinerU connection](#mineru).
4. Click **Save general settings**. Return to **Wiki → Runtime** and check that the model and parsing engine match your selections.

![Wiki settings for the model, document parsing, multimodal processing and advanced options](../../assets/wiki/wiki-settings.png)

### Recognize images, charts and scanned pages in PDFs

To read images alongside the text on PDF pages, enable **Multimodal processing** and select a verified **Vision model** that accepts images. In **Recognition focus**, describe what to extract, such as `Keep the date and location of each event in the calendar`. Click **Save general settings**. This option can increase processing time.

### Choose how to process long documents

Expand **Advanced → Knowledge generation mode**. Keep **Server default** to use the server's setting, or choose a mode below and click **Save general settings**.

| Mode | How the model reads long documents |
| --- | --- |
| Full source | Reads the entire document for each batch of knowledge pages. |
| Read relevant passages | Reads the full document first, then selects passages by topic. It returns to the full document if it needs more context. |
| Read relevant passages with lower reasoning effort | Reads passages by topic. When there is enough information and the model supports it, the model uses less reasoning effort to generate new pages. |

## Add a MinerU connection { #mineru }

Archer sends supported documents to the external parsing service. A remote model provider may also receive source content. Check that you can share the material with these services before proceeding.

1. Under **Settings → Wiki → Document parsing**, click **Manage parsing services**, then **Add connection**.
2. Enter a unique **Connection name**, such as `mineru-team`. Use up to 63 lowercase letters, digits or hyphens. Start and end with a letter or digit.
3. Leave **Service address** blank for the official MinerU service, or enter your own service URL. Enter the **API token** from your provider.
4. Click **Test connection**. Once the test succeeds, click **Save connection**.
5. Return to **Document parsing**, select the new connection and click **Save general settings**.

![Connection name, service address and API token fields for MinerU](../../assets/wiki/add-parser.png){ width="680" }

## Customize one knowledge base { #library-settings }

1. As a platform or workspace administrator, find the knowledge base in **Wiki** and select **… → Knowledge base settings** on its card. Inside the knowledge base, select **… → Knowledge base settings → Wiki settings** in the upper-right corner.
2. Compare **General settings** with **This knowledge base**. Click **Customize** next to a setting and choose a value. Settings you leave at their defaults continue to follow the general settings.
3. Click the save button that includes the knowledge base name. Reopen the settings and check the **This knowledge base** column.

![Custom document parsing settings for the Book Club Wiki](../../assets/wiki/library-settings.png)

To use the general settings again, click **Restore default** on a row or **Restore all defaults**, then save.

You can now [import sources](import-and-manage-sources.md). To apply the new settings to a document already processed, open **Resources** and [rebuild its knowledge](tasks-and-troubleshooting.md).
