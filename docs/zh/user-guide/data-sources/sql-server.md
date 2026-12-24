# SQL Server

接入 SQL Server 数据源。默认端口 1433。

![SQL Server 表单](../../assets/data-access/data-sources/add-datasource-sqlserver-dialog.png)

**连接信息**：

- **主机 / 端口 / 数据库**（必填）。
- **用户名**（必填）/ **密码**。
- **额外参数**：需要加密连接时填 `{"encrypt": "true"}`。

**版本要求**：浏览表结构要求 SQL Server 2022 或更新版本，并将数据库兼容级别设为 160 或更高。

SQL Server 支持语义建模、AI 建模和指标查询。

添加步骤和通用字段见[数据库](index.md#add)。
