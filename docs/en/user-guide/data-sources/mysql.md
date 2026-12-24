# MySQL

Connect a MySQL data source to read MySQL databases from business systems such as MES and ERP. The default port is `3306`.

![MySQL form](../../assets/data-access/data-sources/add-datasource-mysql-dialog.png)

**Connection details**:

- **Host / Port / Database** (required): Database connection address, for example `10.20.1.50`, `3306`, and `aps_prod`.
- **Additional databases (comma-separated)**: Other databases on the same instance to read together, for example `aps_bom, aps_inventory`. After saving, the list shows `+N extra DBs`.
- **Username** (required) / **Password**.
- **Quick presets**: `connect_timeout=10`, `charset=utf8mb4`.

MySQL supports semantic modeling, AI modeling, and metric queries.

For setup steps and common fields, see [Databases Overview](index.md#add).
