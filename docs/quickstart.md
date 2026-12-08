# 快速入门 { #archer }

从一个项目开始，发一条消息，让 Archer 帮你整理一则交接班记录。

## 打开一个会话 { #open-session }

1. 打开 [Archer 桌面版](installation/desktop.md)，或[登录团队网页版](installation/web.md)。
2. 在左侧「项目」里打开一个[已有项目](user-guide/projects-and-sessions.md)，或点击「添加项目」并选择文件夹。将鼠标移到项目名称上，点击「+」新建会话。

## 确认有可用模型 { #check-model }

发消息前需要一个可用的模型。看输入框右下角：如果显示了模型名称（如 `k3 · 自动`），说明已有可用模型；如果列表为空，先按[选择和配置模型](user-guide/models.md)添加服务商和模型，或联系工作区管理员帮你配置。

## 发送第一条消息 { #send-message }

在输入框中输入下面的消息，按 `Enter` 发送：

```{ .text .archer-example }
把这条交接班记录整理成「现象、临时处理、下一班待办」三项。
记录：2 号线包装机 14:20 卡料，已清除堵料并恢复。下一班观察是否再次卡料。
```

## 核对回复 { #check-reply }

检查回复是否提到了 14:20 卡料、已恢复运行，以及下一班要观察是否再次卡料。回复下方会显示本次的 token 用量和耗时。

![对话示例](assets/user-guide/chat/reply-done.png)

如果没有得到回复，查看[会话排查](troubleshooting.md#models-and-sessions)。想用文件代替手动粘贴记录，可以继续做[交接班教程](tutorials/shift-handover.md)。
