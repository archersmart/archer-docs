# Attachments & Outputs { #_1 }

**Project files** are files stored in the current session's project folder. **Session attachments** are files added to a session for Archer to read. **Outputs** are result files created while Archer processes your session. Open the right panel of a session to view each category.

## Send Files to Archer { #upload }

1. Open a session, click the folder icon beside the input box to open **Session attachments**, then click **Upload** and choose a file.
2. Confirm that the filename appears in the input box. State which file to use, the scope to process, and the expected output format. For example, write "Read only the 'November' sheet and list equipment IDs, fault descriptions, and items to confirm".
3. Send the message. To reuse the file in a later message, find it under **Session attachments** and click **Use for next message**. You can also click **Add existing** to reuse accessible attachments from other sessions in the same project.

## View Outputs { #view-outputs }

Review the reply in the conversation first. When Archer creates files or images (such as images saved under `generated-images/`), open **Session resources → Outputs** on the right to preview them and inspect their versions. To inspect the original source files, open **Session resources → Attachments**.

## Browse and Search Project Files

1. Open an existing session and click **Open sidebar** in the top-right corner. If the right panel is already open, use it directly.
2. Under **Guide**, select **Workspace files**. If another tab is open, click `+` at the top of the panel to open **Guide**.
3. Expand folders and click a file to inspect it. You can also type a filename at the top of the file list to filter entries.
4. To search by filename or file content, select **Search files** under **Guide**, enter your keywords, and open a match.
5. In the file preview, click **Download** to save the file locally. Supported file types also let you switch preview modes.

![Right panel entry points for files and session resources](../assets/user-guide/basics/right-panel-guide.jpg)

## View Session Resources

1. Select **Session resources** under **Guide** in the right panel.
2. Switch between categories as needed:

    ![Session resources categories](../assets/user-guide/basics/session-resources.jpg)

    | Category | Contents |
    | --- | --- |
    | Todos | Action items and execution steps maintained by Archer while running the current task. |
    | Outputs | Result files and generated images created by the session. Preview, inspect versions, or download them. |
    | References | Reference sources used during the session. |
    | Attachments | Files added to the session. You can select them for your next message. |
    | Wiki sources | Wiki knowledge sources cited in the conversation. |
    | Background jobs | Detached shell processes launched by the session (such as `nohup` jobs), showing PID with **Check status** and **Stop** controls. |

3. Use the filter box below the category tabs to search resources, or click the refresh button to update the list. Open any item to preview or download it.

If a category displays **No resources yet**, the current session does not contain any items of that type.

To walk through a complete example, try the sample records in the [Shift Handover Walkthrough](../tutorials/shift-handover.md).
