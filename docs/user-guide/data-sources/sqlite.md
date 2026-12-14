# SQLite

接入 SQLite 文件数据库，适合读取随设备或系统导出的单文件库。

Archer 只会打开一个指定目录里的 SQLite 文件，并且以只读方式打开，不会写入或修改文件里的数据。这个目录由运行 Archer 的人通过环境变量 `ARCHER_SQLITE_DATASOURCE_DIR` 指定，目录之外的文件一律不读。

## 准备 SQLite 数据文件 { #prepare }

先配好目录、把文件放进去，再回到[添加数据源](#add-datasource)里填写文件的绝对路径。

### 桌面版 { #desktop }

桌面版的 Archer 就跑在自己的电脑上，目录由自己指定。

1. 选一个专门存放 SQLite 文件的目录，例如 `~/Documents/archer-sqlite`，把 `.sqlite` 文件放进去。
2. 让启动 Archer 的进程带上这个目录：
    - macOS：在终端执行 `launchctl setenv ARCHER_SQLITE_DATASOURCE_DIR ~/Documents/archer-sqlite`，然后完全退出 Archer 再重新打开。从 Dock、启动台或访达打开的 Archer 读取的是这个值。
    - Windows 和 Linux：把 `ARCHER_SQLITE_DATASOURCE_DIR` 设成用户环境变量或登录会话里的环境变量，再重新启动 Archer。
3. 打开[数据接入](index.md#open)，点「添加数据源」，类型选 SQLite，填文件的绝对路径，例如 `/Users/you/Documents/archer-sqlite/orders.sqlite`，点「测试连接」。
4. 测试通过后保存，在数据源行内点「浏览表结构」，能看到表和字段就说明文件读到了。

如果是从终端里直接运行 Archer 的可执行文件启动的，请先在同一个终端 export 这个变量再启动；`launchctl setenv` 对这种启动方式不生效。

!!! note
    `launchctl setenv` 只在当前登录会话里有效，重新登录或重启后要再执行一次。

!!! note
    `~/.archersmart/archer/` 是 Archer 自己的数据目录，业务文件不要放进去，也不要放在这个目录下来充当共享数据目录。

### 团队网页版 { #web }

网页版的 Archer 跑在服务器上，目录由部署 Archer 的人配置。

1. 在部署主机上选一个目录，例如 `/srv/archer-sqlite`，把 `.sqlite` 文件放进去。
2. 让服务端的 `ARCHER_SQLITE_DATASOURCE_DIR` 指向这个目录。容器部署时，把这个变量写进 compose 的 `environment`（或 `.env`），并把宿主机的目录只读挂载到容器内。
3. 重启服务，让新的环境变量生效。
4. 在[数据接入](index.md#open)里添加 SQLite 数据源，填**容器内**的路径，例如 `/srv/archer-sqlite/orders.sqlite`，点「测试连接」。

挂载的目录要让容器里运行 Archer 的用户读得到，否则文件打不开。

## 添加数据源 { #add-datasource }

SQLite 的表单中没有主机、端口和身份凭证，只需填写：

![SQLite 表单](../../assets/data-access/data-sources/add-datasource-sqlite-dialog.png)

- **SQLite 文件的服务器绝对路径**（必填）：例如 `/srv/archer-sqlite/orders.sqlite`。填的是运行 Archer 的那台机器上的路径，网页版填容器内的路径。

SQLite 支持语义建模、AI 建模和指标查询。

添加步骤和通用字段见[数据库](index.md#add)。

## 排查打不开的情况 { #troubleshoot }

测试连接失败时，先核对这三件事：

- 填的是**运行 Archer 的那台机器**上的绝对路径。网页版填容器内的路径，不是自己电脑上的路径。
- 文件在 `ARCHER_SQLITE_DATASOURCE_DIR` 指向的目录里，并且是一个 SQLite 数据库文件。
- 改过这个环境变量之后重启过 Archer（网页版是重启服务）。

仍然连不上时，把失败原因连同目录配置一起交给管理员。
