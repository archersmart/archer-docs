# API

The **API** data source option under **Data Management > Data Ingestion** connects internal or third-party REST / Swagger (OpenAPI) services to Archer. Once connected, Archer reads the API specification, checks endpoint connectivity, and builds semantic models for endpoints so AI can query and call business APIs in chats and workbenches.

Main capabilities:

- View and filter connected API data sources and their Swagger specification check status
- Add, edit, and test API data source connections and authentication settings
- Browse API endpoints, request parameters, and response row fields, and test live endpoints
- Run specification checks, assign workbenches, disable or enable sources, and delete sources

## View and filter API data sources { #list }

Open **Data Management > Data Ingestion** from the left navigation sidebar, then click the **API** tab in the filter bar to show only API data sources.

![API data sources list](../../assets/data-access/api/api-sources-list-page.png)

- **Data source info**: Shows each source's name, service URL, discovered API endpoints, semantic models, assigned workbenches, and last Swagger specification check result with duration. Click the copy icon next to a URL to copy it.
- **Filter and search**: Enter a name or URL keyword in the search box, or switch type tabs such as **All**, **MySQL**, and **API** at the top.
- **Quick actions**: Click **Browse API** on a row to inspect endpoints. Click **Model tables** to jump directly to [API Semantic Modeling](semantic-modeling.md) for that source. Click **Refresh all** in the top-right corner to reload the status of all data sources.

## Add or edit an API data source { #add }

1. Click **Add data source** above the top-left of the list and select **API** in the **Type** dropdown.
2. Fill in basic info, connection and network settings, and credentials.
3. Click **Test Swagger specification** at the bottom to verify that Archer can fetch the API document, then click **Save**. You can still save if the test fails and troubleshoot later.

![Add API data source dialog](../../assets/data-access/api/add-api-datasource-dialog.png)

**API data source fields**:

- **Type** (required): Select **API**. You cannot change the type after creation.
- **Name** (required): Display name of the data source, for example `APS scheduling API`.
- **Service URL** (required): Root URL of the target service, for example `https://api.example.com`.
- **Swagger URL**: JSON URL of the OpenAPI / Swagger specification. Leave blank to request `<service URL>/swagger/doc.json` by default.
- **Auth platform URL**: Address of `admin-platform` for per-user login identity. Leave blank if no user identity should be injected.
- **Static headers**: Click **Add header** to attach fixed key-value headers (such as a tenant identifier) to every request.
- **Authentication**: Supports **No authentication**, **Bearer token**, **API key** (with a custom **Key header** name and key value), and **Basic (username + password)**. In Bearer token mode, you can enable **Renew the token automatically** so Archer logs in with your username and password to renew expiring tokens.
- **Advanced options**: Expand to enter optional fields such as a description.

## Browse API endpoints and verify live endpoints { #browse }

Inspect all declared endpoints and test live connectivity inside Archer without switching to an external API client.

1. Click **Browse API** on an API data source row to open the **API endpoints** dialog.
2. Switch between **Flat** and **Grouped** (grouped by path prefix) views on the left, and filter by endpoint name or path in the search box.
3. Click any endpoint on the left to view its HTTP method, path, description, request parameters (name, location, required flag, type, description), and declared row fields on the right.
4. To check live availability, enter any required query or path parameters on the right and click **Verify endpoint**. Archer sends a `GET` request with the saved credentials and shows the HTTP result.

![Browse API endpoints dialog](../../assets/data-access/api/browse-api-endpoints-dialog.png)

## Routine maintenance and workbench assignment { #maintain }

Click **⋯** at the end of an API data source row to open the more actions menu:

![API data source more actions menu](../../assets/data-access/api/api-more-actions-menu.png)

- **Test Swagger specification**: Re-fetch and validate the service's Swagger / OpenAPI specification immediately. The result and duration update in the **Last test result** column.
- **Edit**: Open the same form as **Add data source** to update the service URL, Swagger URL, headers, or credentials. Leave credential fields blank to keep the saved values.
- **Assign workbench**: Open the **Industry workbench** dialog and select one or more workbenches, such as **APS collaboration** or **Smart supply chain**. After saving, sessions in those workbenches can call this API data source.
- **Disable / Enable**: Temporarily disable the data source without deleting its configuration.
- **Delete**: Open a confirmation dialog, then remove the data source and its saved credentials.

![Assign industry workbench dialog](../../assets/data-access/api/api-assign-workspace-dialog.png)

## Next steps { #next }

After connecting and verifying the API data source, click **Model tables** on the row or open the **Semantic models** tab to configure business semantics for its endpoints. See [API Semantic Modeling](semantic-modeling.md).
