# Audit Log

The audit log records administrative actions. It helps administrators see who acted, when they acted, which resource they affected, and whether the action succeeded.

## Query audit records

1. Open **Access & permissions → Audit log**. By default, the page queries administrative records in the `admin.` category.
2. Enter **Category** and **Actor** as needed, and set **Limit** for the number of returned records. For example, enter `admin.auth` in **Category** to query authentication actions.
3. Click **Query**. Review **Actor**, **Action**, **Subject**, **Result**, **Raw time**, and relative **Time** in the results. Click a column header to sort by that column.

![Audit log query filters and results](../../assets/user-guide/access/audit-list.png)

**Category** filters a group of actions. **Actor** is the account that ran the action. **Subject** is the affected resource. **Result** shows whether the action succeeded or failed. If no records appear, check your filters, **Limit**, and your account's viewing permissions.
