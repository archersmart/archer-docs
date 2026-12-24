# Processing Status { #_1 }

## View processing status

Open **Overview → Source processing** in your knowledge base. Archer processes submitted sources in the background. Click a source processing record or **View task details** to inspect progress, completed stages, duration, model usage, and error messages. Exact fields depend on the task record.

Common stages are: **Source accepted → Document parsing → Knowledge generation → Knowledge publication → Search indexing**. Large files and complex documents can take longer to process.

Source processing pages display the following statuses:

| Status | Recommended action |
| --- | --- |
| **Queued**, **Parsing**, **Generating knowledge** | Wait for processing to finish, or open task details to check progress. |
| **Completed** | Open the source and knowledge pages to verify the results. |
| **Interrupted**, **Cancelled** | Open task details and follow the recovery prompts. |
| **Parsing failed**, **Knowledge generation failed** | Check the error details, resolve the cause, and retry as prompted. |

Each stage shows its latest execution record. Usage numbers reflect data reported by the model provider. Stage durations in task details help you identify slow steps.

For processing errors and troubleshooting steps, see [Wiki FAQ](../../help/wiki-faq.md).
