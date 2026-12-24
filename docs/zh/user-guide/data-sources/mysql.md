# MySQL

接入 MySQL 数据源，用于读取 MES、ERP 等业务系统的 MySQL 库。默认端口 3306。

![MySQL 表单](../../assets/data-access/data-sources/add-datasource-mysql-dialog.png)

**连接信息**：

- **主机 / 端口 / 数据库**（必填）：数据库的连接地址，例如 `10.20.1.50`、`3306`、`aps_prod`。
- **附加数据库**（逗号分隔）：同一个实例上需要一起读取的其他库，例如 `aps_bom, aps_inventory`。保存后列表中显示「+N 附加库」。
- **用户名**（必填）/ **密码**。
- **快捷参数**：`connect_timeout=10`、`charset=utf8mb4`。

MySQL 支持语义建模、AI 建模和指标查询。

添加步骤和通用字段见[数据库](index.md#add)。
