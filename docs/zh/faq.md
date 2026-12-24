# 平台常见问题 { #faq }

## 桌面版和网页版怎么选？

要在自己的电脑上使用 Archer，可以安装[桌面版](installation/desktop.md)。如果团队已经开通 Archer，用浏览器打开管理员提供的地址并[登录](installation/web.md)。

## 首次登录的初始密码在哪里？

首次部署后，管理员账号为 `admin`，初始密码记录在服务端首次启动的日志中。无法查看日志时，Docker Compose 部署可在 `docker-compose.yml` 所在目录运行 `docker compose exec archer docker-entrypoint.sh agentd bootstrap-password`，独立部署可在部署主机运行 `archer bootstrap-password` 获取。首次登录后需要设置新密码。详见[登录与连接服务器](installation/web.md)。

## 忘记密码怎么办？

联系管理员在「访问与权限 → 用户管理」中重置密码。管理员账号密码丢失时，请联系部署人员。

## 找不到之前的会话怎么办？

先确认进入了正确的工作区，再用侧栏的「搜索」查找。已经归档的会话可以从[恢复中心](user-guide/projects-and-sessions.md#find-and-restore)找回。误移除的项目同样可以在恢复中心恢复，文件和对话历史不会丢失。

## 我可以接入自己的模型吗？

可以。模型服务提供 OpenAI 兼容 API 时，按[接入 OpenAI 兼容模型](user-guide/models.md#openai-compatible)配置并验证连接。

## 找不到模型怎么办？

在当前工作区检查模型是否已添加且验证成功。如果你无法更改共享配置，请联系工作区管理员。详见[选择和配置模型](user-guide/models.md)。

## 模型一直「验证失败」怎么办？

在服务商的「管理」页查看失败原因，或用「测试连接」排查。常见原因是 API Key 无效、账户额度不足或连接地址不可达。详见[选择和配置模型](user-guide/models.md)。

## 对话中切换模型会影响之前的对话吗？

不会。在会话中切换模型只作用于接下来的回复，历史消息保持不变；当前会话会记住你手动选择的模型并在后续轮次沿用，直到你再次切换其他模型或切回「自动」。详见[在会话中切换模型](user-guide/models.md#switch-in-session)。

## Archer 回答失败了怎么办？

失败时回复位置会显示原因卡片（如额度不足、请求过于频繁）。部分错误 Archer 会自动重试；否则按提示处理后重新发送消息。更多排查见[故障排查](troubleshooting.md#models-and-sessions)。
