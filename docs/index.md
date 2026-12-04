# Archer 用户文档

Archer 是面向制造业的 AI 工作助手。你可以把工作放在一个项目里，在会话中提问或上传资料，让 Archer 帮你整理交接班记录、汇总表格或起草报告。

| 我想做什么 | 从这里开始 |
| --- | --- |
| 打开 Archer | [安装桌面版](installation/desktop.md) · [登录团队网页版](installation/web.md) |
| 配置模型或更换模型 | [选择和配置模型](user-guide/models.md) |
| 发出第一条消息 | [第一次使用 Archer](quickstart.md) |
| 发送消息、使用指令和查看回复 | [发送消息和查看回复](user-guide/messages-and-replies.md) |
| 继续上次的工作 | [查找或恢复会话](user-guide/projects-and-sessions.md#find-and-restore) |
| 给 Archer 一份文件并查看结果 | [上传附件和查看结果](user-guide/attachments-and-results.md) |
| 调整语言、外观和快捷键 | [调整界面和快捷键](user-guide/preferences.md) |
| 跟着示例做一个完整任务 | [整理交接班记录](tutorials/shift-handover.md) |
| 解决登录、模型或附件问题 | [故障排查](troubleshooting.md) |

## 核心概念

| 概念 | 说明 |
| --- | --- |
| 项目（Project） | 一个文件夹，用来组织相关的会话和文件。 |
| 会话（Session） | 项目里的一段对话，是 Archer 的核心工作单元。界面中也可能称为「任务」。 |
| 模型服务商（Provider） | 大模型的接入连接，如 DeepSeek、OpenAI。 |
| 模型（Model） | 服务商连接下具体可用的模型，对话时实际调用的对象。 |
| 权限模式 | 控制 Archer 在对话中可以执行的操作范围：只读 / 工作区写入 / 完全访问。 |

!!! note
    新会话在发送第一条消息前处于草稿状态，发送后才真正创建并出现在会话列表中。
