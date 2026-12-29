# 快速入门 { #archer }

本指南带你从零安装启动 Archer、配置可用模型、创建第一个项目并完成一次业务对话，再进一步接入企业数据、知识库或消息渠道。

## 前提条件 { #prerequisites }

- **运行环境**：
    - **个人快速体验（桌面版）**：一台 macOS、Windows 或 Linux 电脑，无需额外安装数据库。
    - **团队共享使用（Docker 部署）**：一台已安装标准版 Docker 与 **Docker Compose v2** 的 Linux 服务器（最小配置 4 核 8 GB 以上、200 GB 可用磁盘空间）。详细要求见[环境要求](installation/requirements.md)。
- **可用模型凭据**：准备至少一个模型服务商的 API Key（例如 DeepSeek、OpenAI、Gemini，或企业内网 OpenAI 兼容模型地址）。如果你要连接团队已部署的 Archer 服务器，请联系管理员确认工作区是否已预置模型。

## 安装并启动 Archer { #install-and-start }

按你的使用场景选择其中一种方式启动 Archer：

=== "本地桌面版（个人快速体验）"

    1. 打开 [Archer 发布页](https://github.com/archersmart/release/releases){ target="_blank" rel="noopener noreferrer" }，按电脑系统下载最新版本安装包：
        - **macOS**：`.dmg`（苹果 M 系列芯片选 `arm64`，Intel 芯片选 `x64`）
        - **Windows**：`.exe`
        - **Linux**：`.AppImage`（赋予执行权限 `chmod +x Archer-*.AppImage` 后启动）
    2. 完成安装并打开 Archer。
    3. 在欢迎页点击「在本机使用」，直接进入本机工作区；如果团队已部署服务端，也可以点击「连接其他服务器」填写地址后登录。

    更多安装与升级细节见[本地安装](installation/desktop.md)。

=== "Docker 部署（团队服务器版）"

    1. 在 Linux 服务器上拉取部署配置并生成数据库密码：

    ```sh
    git clone https://github.com/archersmart/release.git
    cd release/docker
    cp .env.example .env
    openssl rand -hex 24
    ```

    2. 打开 `.env`，将生成的随机密码填入 `ARCHER_DB_PASSWORD=`，然后启动服务：

    ```sh
    docker compose up -d
    ```

    3. 等待约 20 秒，检查服务就绪状态（返回 `ok` 即表示启动成功）：

    ```sh
    curl -fsS http://127.0.0.1:17888/api/readyz
    ```

    4. 获取内置管理员账号 `admin` 的初始密码：

    ```sh
    docker compose exec archer docker-entrypoint.sh agentd bootstrap-password
    ```

    5. 在浏览器中打开部署时配置的 Archer 地址。若启用了内置 HTTPS 网关，本机地址通常是 `https://localhost/`。用 `admin` 和初始密码登录，按提示设置至少 8 个字符的新密码。

    ![登录 Archer](assets/user-guide/login/login-page.png)

    平台管理员可[配置飞书或 GitHub 登录](user-guide/access/sign-in-methods.md)。成员首次使用前，请先确认[该直接登录还是先绑定已有账号](user-guide/settings/account.md#external-sign-in)。

    !!! note
        团队跨机访问前，请配置 [HTTPS 与反向代理](installation/https-and-proxy.md)。完整部署选项见[使用 Docker 安装](installation/docker.md)与[登录与连接服务器](installation/web.md)。

## 配置可用模型 { #check-model }

Archer 本身不包含大模型，发起对话前需要至少一个状态为「可用」的模型。如果你使用的是团队工作区，且输入框右下角已经显示模型名称（如 `k3 · 自动`），可以跳过本节。

1. 打开「设置 → 模型」（快捷键 `⌘ + ,`），在「模型服务商」区域点击「添加服务商」。
2. 选择对应的服务商类型（如 DeepSeek、OpenAI 或「OpenAI-Compatible」），填写「显示名称」和「API Key」；接入内网私有模型或代理服务时，一并填写「Base URL」。
3. 在「选择模型」区域点击「刷新模型列表」勾选所需模型，或手动输入模型 ID（如 `deepseek-chat`）并点击「添加 ID」。
4. 点击「保存并自动验证」。等待模型状态变为「可用」后，在页面顶部的「默认聊天模型」下拉中选中它。

![模型设置页](assets/user-guide/models/models-settings-main.png)

更多配置项（含私有 OpenAI 兼容模型与多连接管理）见[模型配置](user-guide/models.md)。

## 创建项目并开启会话 { #open-session }

1. 回到主界面，确认右上角已选中目标工作区。
2. 在左侧「项目」区域打开一个已有项目，或点击「添加项目」并选择一个本地文件夹作为项目目录。
3. 将鼠标移到项目名称上，点击「+」新建会话。
4. 确认输入框底部已显示可用模型，并检查权限模式（整理文本保持默认的「工作区内修改」或「只读」即可）。

### 发送第一条消息 { #send-message }

在输入框中粘贴以下内容，按 `Enter` 发送：

```{ .text .archer-example }
把这条交接班记录整理成「现象、临时处理、下一班待办」三项。
记录：2 号线包装机 14:20 卡料，已清除堵料并恢复。下一班观察是否再次卡料。
```

### 核对回复 { #check-reply }

检查 Archer 的回复是否准确包含以下三项：

- **现象**：2 号线包装机 14:20 卡料。
- **临时处理**：已清除堵料并恢复运行。
- **下一班待办**：持续观察是否再次卡料。

回复底部会同时显示本次的 Token 用量、耗时与工具调用统计。

![首次会话回复示例](assets/user-guide/chat/reply-done.png)

如果没有收到回复或提示验证失败，前往[模型与会话排查](troubleshooting.md#models-and-sessions)。

## 接入企业数据、知识与消息渠道 { #connect-enterprise-context }

完成首次对话后，可以按需把企业的业务数据、文档资料和日常群聊接入 Archer，将其从单次对话工具扩展为团队共用的工业 AI 底座：

| 扩展目标 | 快速路径 | 对应文档 |
| --- | --- | --- |
| 让团队按统一口径查询业务数据 | 在「数据管理 → 数据接入」无缝接入业务数据库或 API 数据源，并在「语义模型」中定义列、度量与表间关系 | [数据库概览](user-guide/data-sources/index.md) · [语义建模概览](user-guide/semantic-modeling/index.md) |
| 让对话引用设备手册与操作规程 | 在左侧进入「Wiki」创建知识库并导入 PDF / Office / 网页资料，关联项目后在会话中用 `@Wiki` 提问 | [Wiki 概览](user-guide/wiki/index.md) |
| 在飞书等聊天工具中使用并定时推送 | 在「设置 → 消息平台」扫码接入飞书机器人，再创建自动化任务将交接班或产线简报定时推到群聊/私聊 | [接入飞书](user-guide/channels/connect-feishu.md) · [创建自动化任务](user-guide/automation/create.md) |

## 下一步 { #next-steps }

- **跟着带附件的完整范例演练**：完成[整理交接班记录教程](tutorials/shift-handover.md)，练习上传附件并核对输出结果。
- **配置团队协作与安全边界**：阅读[用户与认证](user-guide/access/index.md)、[会话权限与操作审批](user-guide/session-permissions.md)与[数据安全与备份恢复](installation/backup-and-recovery.md)。
- **探索高频能力**：了解[RSI 自进化](user-guide/rsi-self-improvement.md)、[项目记忆](user-guide/project-memory.md)、[Skills 技能](user-guide/skills.md)与[系统设置](user-guide/settings/index.md)。
