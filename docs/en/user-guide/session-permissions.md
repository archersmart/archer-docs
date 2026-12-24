# Session Permissions & Approvals

Session permissions control how Archer accesses files and runs actions during a session. Pick the right preset before starting work. If an approval prompt or question appears during execution, respond to continue.

## Choose Session Permissions

In a new or existing session, click the current permission label below the input box and select a preset:

![Choose session permissions](../assets/user-guide/basics/permission-presets.jpg)

| Permission Preset | When to Use |
| --- | --- |
| Read Only | Inspect and analyze materials without modifying files. |
| Workspace Write | Create or modify files inside the current project folder, such as drafting a report. Sensitive actions still require approval. |
| Full access | Access broader files and run more actions directly. Use this only when you understand and trust the task. |

When you select **Full access**, read the warning prompt and confirm before Archer enables it. In this mode, tools that require approval are rejected automatically instead of prompting you.

You can also type `/` in the input box, select **Permission**, and pick a preset. To change the default preset for new sessions, open **Settings → General → Permission**.

!!! note
    Session permissions govern what Archer can do inside a session. Tenant member permissions are managed by administrators and control a separate scope.

## Handle Action Approvals

An **approval** asks you to confirm before Archer runs a sensitive operation. When you see **Waiting for approval**:

1. Expand the approval card and inspect the requested action and its scope.
2. Click **Approve** if the action matches your goal, or click **Reject** to block it.
3. Follow any subsequent prompts to review the task result.

## Answer Questions from Archer

When you see **Waiting for your answer**, expand the prompt, choose an option or enter a custom answer, and click **Continue** or **Submit**. If there are multiple questions, answer them one by one as shown. When a **Skip** button is available, you can also skip that question. Archer resumes processing once you respond.
