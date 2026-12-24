# SQLite

Connect a SQLite file database to read single-file databases exported from equipment or business systems.

Archer opens SQLite files only inside one designated directory and always opens them in read-only mode. It never writes to or modifies data in the file. The operator who runs Archer sets this directory with the `ARCHER_SQLITE_DATASOURCE_DIR` environment variable. Archer does not read any file outside this directory.

## Prepare the SQLite data file { #prepare }

Configure the directory and place your files in it first. Then return to [Add the data source](#add-datasource) to enter the absolute file path.

### Desktop app { #desktop }

The desktop app runs on your own computer, so you configure the directory yourself.

1. Choose a dedicated directory for SQLite files, such as `~/Documents/archer-sqlite`, and place your `.sqlite` files inside it.
2. Make this environment variable available to the Archer process:
    - macOS: Run `launchctl setenv ARCHER_SQLITE_DATASOURCE_DIR ~/Documents/archer-sqlite` in Terminal, then quit Archer completely and reopen it. Archer instances launched from the Dock, Launchpad, or Finder read this value.
    - Windows and Linux: Set `ARCHER_SQLITE_DATASOURCE_DIR` as a user or login session environment variable, then restart Archer.
3. Open [Data Ingestion](index.md#open) and click **Add data source**. Select **SQLite** as the type, enter the absolute file path (for example `/Users/you/Documents/archer-sqlite/orders.sqlite`), and click **Test connection**.
4. Save after the test passes, then click **Browse schema** on the row. If you see the tables and columns, Archer can read the file.

If you start Archer by running its executable directly from a terminal, export this variable in the same terminal before launching. `launchctl setenv` does not apply to that launch method.

!!! note
    `launchctl setenv` applies only to the current login session. Run it again after you sign in again or restart your computer.

!!! note
    `~/.archersmart/archer/` is Archer's own data directory. Do not place business files in it, and do not use a folder inside it as your shared SQLite directory.

### Team web app { #web }

The team web app runs on a server, so the administrator who deploys Archer configures the directory.

1. Choose a directory on the deployment host, such as `/srv/archer-sqlite`, and place the `.sqlite` files inside it.
2. Point the server's `ARCHER_SQLITE_DATASOURCE_DIR` variable to that directory. For container deployments, add the variable to `environment` in your Compose file (or `.env`) and mount the host directory into the container as read-only.
3. Restart the service so the new environment variable takes effect.
4. Add a SQLite data source in [Data Ingestion](index.md#open), enter the path **inside the container** (for example `/srv/archer-sqlite/orders.sqlite`), and click **Test connection**.

Make sure the user running Archer inside the container has read permission on the mounted directory. Otherwise Archer cannot open the file.

## Add the data source { #add-datasource }

The SQLite form has no host, port, or credential fields. Enter only the file path:

![SQLite form](../../assets/data-access/data-sources/add-datasource-sqlite-dialog.png)

- **Absolute SQLite file path on the server** (required): For example `/srv/archer-sqlite/orders.sqlite`. Enter the path on the machine that runs Archer. For the team web app, enter the path inside the container.

SQLite supports semantic modeling, AI modeling, and metric queries.

For setup steps and common fields, see [Databases Overview](index.md#add).

## Troubleshoot connection failures { #troubleshoot }

When **Test connection** fails, check these three items first:

- The path is the absolute path on the **machine that runs Archer**. For the team web app, use the path inside the container, not a path on your local computer.
- The file is inside the directory set by `ARCHER_SQLITE_DATASOURCE_DIR` and is a valid SQLite database file.
- You restarted Archer (or the web service) after changing the environment variable.

If the connection still fails, share the error message and the directory configuration with your administrator.
