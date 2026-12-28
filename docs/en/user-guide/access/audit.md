# Audit Log

If a member loses workspace access, a platform Owner or Admin can check the audit log. Compare the time of the policy change with the time Archer denied access.

## Query administrative activity { #query }

1. Open **Users & auth → Audit log**. Archer selects **All admin activity** by default. The initial **Category** is `admin.` and **Limit** is 100.
2. Enter the start of an action name in **Category**. For example, enter `admin.auth.policy.` to find sign-in policy events.
3. To see one person’s actions, enter their username in **Actor**. Adjust **Limit** as needed and select **Query**.
4. Select a column heading to sort. Check **Raw time** for the exact time. Then compare **Actor**, **Action**, **Subject** and **Result**.

![Audit records showing alex applying a policy and sam later being denied access to Quality](../../assets/en/user-guide/access/audit-list.png)

## Decide what to check next { #interpret }

In the example, `alex` applied a sign-in policy at 5:43 PM. At 5:50 PM, Archer denied `sam` access to `quality`. Timing alone does not establish the cause. Check the methods the [platform sign-in policy](sign-in-methods.md#policy) allows. Ask Sam to sign in again with a linked, allowed method.

| Activity | Category prefix |
| --- | --- |
| Previewing or applying a sign-in policy, or a denial under that policy | `admin.auth.policy.` |
| Linking or unlinking one's own external identity | `admin.auth.identity.` |
| Creating, updating or deleting a platform user | `admin.user.` |

If a record is missing, clear **Actor**. Select **All admin activity**, increase **Limit** and run the query again. **Actor** identifies who performed the action. **Subject** may identify the affected user. Select **Wiki** to review knowledge base changes.
