# Shift Handover Walkthrough

This tutorial uses a sample note to show how to attach a file for Archer and verify the shift handover checklist it creates. Complete [Quickstart](../quickstart.md) before you begin.

## Prepare the Sample Note

Save the following text as `shift-notes.txt`:

```{ .text .archer-example }
14:20, Line 2 packaging machine jammed. Cleared the jam and resumed operation.
15:05, Line 3 sensor had intermittent false alarms. Inspection scheduled, owner not yet confirmed.
```

## Generate and Verify the Checklist

In a session, [upload the attachment](../user-guide/attachments-and-results.md#upload). Confirm that `shift-notes.txt` appears in the message box, then send:

```{ .text .archer-example }
Read shift-notes.txt and output a Markdown shift handover checklist.
Include time, equipment, symptom, action taken, and next-shift follow-up for each item.
Write "To be confirmed" for any missing information.
```

Check that the output lists both records, matches the equipment and timestamps accurately, and marks the Line 3 owner as "To be confirmed".
