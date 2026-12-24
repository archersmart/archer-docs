# Databases Overview { #_1 }

The **Data Ingestion** page under **Data Management > Data Ingestion** connects your business databases to Archer. Archer accesses these databases in read-only mode. It reads table schemas, builds semantic models, and answers data questions without writing to or changing your business data.

Main capabilities:

- View the data source list and connection health status
- Add, edit, test, and delete data sources
- Browse physical tables and column structures
- Assign data sources to Industry Workbenches

## Open the page { #open }

1. Click **⋯** in the left navigation sidebar to open **More**, then click **Data Sources** under **Data Management**. If **Data Sources** is pinned to the sidebar, click it directly.
2. The page opens on the **Data Ingestion** tab by default. For the adjacent **Semantic models** tab, see [Semantic Modeling Overview](../semantic-modeling/index.md).

![Data Ingestion main page](../../assets/data-access/data-sources/sidebar-entry-to-data-management.png)

Data sources are isolated by workspace. Switch workspaces in the top-right corner of the page.

## View data source status { #list }

The page shows four overview cards at the top and the data source list below them.

![Data sources list](../../assets/data-access/data-sources/data-access-overview-page.png)

- **Overview cards**: Show four totals: connected sources, connection health (sources awaiting verification or with issues), discovered physical tables, and query protection (read-only SQL validation blocking non-SELECT requests).
- **List rows**: Show each source's name, connection string, extra databases, physical tables, semantic models, assigned workbenches, and last test result with duration. Click the copy icon next to a connection string to copy it. Failed rows show the failure reason directly. For example, an invalid credential prompts you to enter the credentials again and save.
- **Find data sources**: Filter by name, host, or database in the search box. Use type tabs such as **All** and **MySQL** to filter by database type.
- **Refresh**: Click **Refresh all** in the top-right corner to reload the status and table statistics of all data sources.
- **Model tables**: Click **Model tables** on a row to open [Semantic Modeling](../semantic-modeling/index.md) for that data source.

## Add a data source { #add }

1. Click **Add data source** above the top-left of the list to open the form dialog.
2. Select the database type. The form adapts to the selected type and fills in its default port, which you can change.
3. Enter the connection details and credentials for the selected type. Required fields vary by type and are listed in the database guides below.
4. Expand **Advanced options** if you need to add connection parameters or a description.
5. Click **Test connection** to check connectivity, then click **Save**. You can still save the data source if the test fails and troubleshoot it later.

![Add data source dialog](../../assets/data-access/data-sources/add-datasource-dialog.png)

**Common fields for all types**:

- **Type** (required): Supports MySQL, PostgreSQL, SQL Server, SQLite, ClickHouse, MongoDB, and Redis. You cannot change the type after creation.
- **Name** (required): Display name of the data source, for example `Production orders MySQL read-only DB`.
- **Username / Password**: Connection credentials. When editing an existing data source, leave both blank to keep the saved credentials. Enter either field to replace its saved value.
- **Additional parameters (JSON)**: Connection parameters formatted as a JSON object with string values. Some types show quick preset buttons below the input box so you can add common parameters with one click.
- **Description**: Purpose of the data source so teammates can identify it.

**Connection details by database type**:

- [MySQL](mysql.md)
- [PostgreSQL](postgresql.md)
- [SQL Server](sql-server.md)
- [SQLite](sqlite.md)
- [ClickHouse](clickhouse.md)
- [MongoDB](mongodb.md)
- [Redis](redis.md)

## Browse table schemas { #browse }

Inspect the tables and columns in a data source without leaving Archer.

1. Click **Browse schema** on a data source row to open the schema dialog.
2. The left panel lists all tables and shows the total table count. Search by table name or click the refresh icon to reload. Tables with a semantic model display a **Modeled** badge.
3. Click a table to view its column names, database types, nullable flags, constraints such as primary keys, and column comments on the right.

![Browse schema dialog](../../assets/data-access/data-sources/browse-table-structure-dialog.png)

## Routine maintenance { #maintain }

Click **⋯** at the end of a data source row to open the more actions menu.

![More actions menu](../../assets/data-access/data-sources/datasource-more-actions-menu.png)

- **Test connection**: Run a connection test immediately. The result and duration appear in the **Last test result** column.
- **Refresh table statistics**: Recount the physical tables in this data source. Use this when the overview card shows catalogs that need refresh.
- **Edit**: Open the same form as **Add data source** to update connection details or credentials.
- **Assign workbench**: See the next section.
- **Delete**: Open a confirmation dialog, then delete the data source and its saved credentials.

## Assign workbenches { #workbench }

Industry Workbenches (such as Smart supply chain and Equipment management) read business data through data sources. After you assign a data source to a workbench, sessions in that workbench can query the database.

1. Click **Assign workbench** in the **⋯** menu to open the dialog.
2. Select one or more workbenches that should use this data source. One data source can serve multiple workbenches at the same time.
3. Click **Save**. The workbench count badge on the list row updates automatically. Click the badge to view the assigned workbenches.

![Assign workbench dialog](../../assets/data-access/data-sources/assign-workspace-dialog.png)

## Next steps { #next }

After you connect a data source, build semantic models for it. Click **Model tables** on the row, or open the **Semantic models** tab. See [Semantic Modeling Overview](../semantic-modeling/index.md).
