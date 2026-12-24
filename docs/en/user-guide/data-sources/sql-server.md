# SQL Server

Connect a SQL Server data source. The default port is `1433`.

![SQL Server form](../../assets/data-access/data-sources/add-datasource-sqlserver-dialog.png)

**Connection details**:

- **Host / Port / Database** (required).
- **Username** (required) / **Password**.
- **Additional parameters (JSON)**: Enter `{"encrypt": "true"}` when you need an encrypted connection.

**Version requirement**: Browsing table schemas requires SQL Server 2022 or later with database compatibility level 160 or higher.

SQL Server supports semantic modeling, AI modeling, and metric queries.

For setup steps and common fields, see [Databases Overview](index.md#add).
