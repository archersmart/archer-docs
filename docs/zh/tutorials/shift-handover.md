# 整理交接班记录

本教程用一份虚构记录，演示如何给 Agent 提供附件，并核对它整理出来的交接班清单。开始前，确认你已经完成[快速入门](../quickstart.md)。

## 准备记录

把以下内容保存为 `shift-notes.txt`：

```{ .text .archer-example }
14:20，2 号线包装机卡料，已清除堵料并恢复运行。
15:05，3 号线传感器偶发误报。已安排检查，负责人还未确认。
```

## 生成并核对清单

在会话中[上传附件](../user-guide/attachments-and-results.md#upload)。确认输入框显示 `shift-notes.txt`，然后发送：

```{ .text .archer-example }
读取 shift-notes.txt，输出 Markdown 交接班清单。
每条包含发生时间、设备、现象、已做处理和下一班待确认事项。
对记录中缺失的信息写「待确认」。
```

检查结果是否包含两条记录，设备和时间是否对应正确，以及 3 号线的负责人是否标为「待确认」。
