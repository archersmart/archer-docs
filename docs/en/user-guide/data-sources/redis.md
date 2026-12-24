# Redis

Connect Redis to read business data stored in cache. The default port is `6379`.

![Redis form](../../assets/data-access/data-sources/add-datasource-redis-dialog.png)

**Connection details**:

- **Host / Port** (required).
- **Redis database index** (required): Index of the database to read. The default is `0`.
- **Username / Password**: Leave blank if authentication is disabled on the instance.

Redis data sources currently support browsing data structures and reading data only. Semantic modeling, AI modeling, and metric queries are not supported yet.

For setup steps and common fields, see [Databases Overview](index.md#add).
