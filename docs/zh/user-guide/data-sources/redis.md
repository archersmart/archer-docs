# Redis

接入 Redis，用于读取缓存中的业务数据。默认端口 6379。

![Redis 表单](../../assets/data-access/data-sources/add-datasource-redis-dialog.png)

**连接信息**：

- **主机 / 端口**（必填）。
- **Redis 数据库编号**（必填）：要读取的库编号，默认为 `0`。
- **用户名 / 密码**：实例未开启认证时留空。

Redis 数据源目前只能浏览数据结构和读取数据，暂不支持语义建模、AI 建模或指标查询。

添加步骤和通用字段见[数据库](index.md#add)。
