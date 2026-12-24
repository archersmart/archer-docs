# 接入 Slack

将 Slack 应用接入 Archer 后，可以在私聊或频道中与机器人对话。

## 准备工作

- 已登录 Archer，并有权在当前工作区添加机器人。
- 有权限在目标 Slack 工作区创建、安装应用；如需管理员批准，请先联系管理员。
- Archer 已配置可用模型。

## 创建并安装 Slack 应用

![Slack 接入界面](../../assets/channels/slack-setup.png)

*在 Slack 页面复制应用配置，并在创建应用后填写两个 Token。*

1. 在 Archer 打开**设置 → 消息平台**，选择 **Slack**，页面会直接显示接入说明和 Token 输入框。
2. 点击**复制应用配置**，再点击**创建 Slack 应用**。
3. 在 Slack 创建页面选择 **From a manifest**，选择目标工作区，粘贴刚才复制的配置并完成创建。
4. 在 Slack 应用的 **OAuth & Permissions** 页面，将应用安装到工作区并批准所需权限。
5. 复制 **Bot User OAuth Token**，通常以 `xoxb-` 开头。
6. 在 **Basic Information → App-Level Tokens** 中创建一个具有 `connections:write` 权限的 App Token，复制通常以 `xapp-` 开头的 Token。
7. 回到 Archer，分别填入 **Bot Token** 和 **App Token**，点击**保存并连接**。
8. 确认连接状态为**已连接**。如需在频道中使用，将机器人邀请到目标频道。

两个 Token 都是凭据，请妥善保管。

## 测试机器人

- **私聊**：打开与机器人的对话，发送一条问题。
- **频道**：发送 `@机器人 你好，请介绍一下你能做什么`。

频道内的回答会回到提问所在的线程。命令也通过消息发送，例如在频道输入 `@机器人 /status`。

如果无法收到回复，请检查机器人是否已加入频道、应用权限是否已批准，以及 Archer 中的连接状态。
