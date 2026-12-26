# Image Generation { #image-generation }

Use **Image generation models** in a session to generate images directly, iterate with multi-turn edits, or ask your main session to delegate parallel image tasks to Subagents. Generated files are saved under `generated-images/` in your project folder and listed under **Session resources → Outputs** on the right.

!!! note "Current protocol support"
    The current release supports **OpenAI** and **OpenAI-Compatible** image endpoints (`/images/generations` and `/images/edits`), such as `gpt-image-1` and `gpt-image-2`. Native Gemini and Qwen image protocols are not supported yet.

## Prerequisites { #prerequisites }

1. Connect an OpenAI or OpenAI-Compatible provider in **Settings → Models** and add at least one model with **Model purpose** set to **Image** (see [Add and Manage Image Generation Models](models.md#image-models)).
2. To let chat models delegate image work automatically via Subagents, choose a **Default image model** at the top of **Settings → Models → Chat models (LLM)** (see [Set Default Chat and Image Models](models.md#default-model)).
3. Open or create a session in a project with a folder bound and permission to write files inside the project directory.

## Generate an Image in a Session { #generate }

1. Open a session and click the model selector at the bottom right of the input box.
2. Select an **Available** image generation model (filter by provider on the left or search at the top).
3. For models that support generation parameters (such as `gpt-image-*`), the right column of the selector displays **Image options**:

    | Option | Description |
    | --- | --- |
    | Size | Output resolution (**Auto** or a model-supported size) |
    | Quality | **Auto**, **Low**, **Medium**, or **High** |
    | Count | Number of images to generate per turn |
    | Background | **Auto**, **Opaque**, or **Transparent** |

    Click **Reset** to restore default image options.

4. Describe the subject, style, framing, or details in the input box and press `Enter`.
5. Archer displays live generation progress and automatically retries transient network or rate-limit errors with status explanations. When finished, the image renders inline in chat, is saved under `generated-images/`, and appears in **Session resources → Outputs**.

## Multi-Turn Edits and Reference Images { #edit-and-reference }

Follow-up turns with an image generation model keep your creative flow without re-uploading files:

- **Continue editing the previous image by default**: After an image is generated, an **Editing previous image** chip appears above the input box. Send your revision prompt (for example, "Switch to a light gray background and remove the top-right text") to edit that image.
- **Pick a different reference image**: Hover over any earlier generated image in the conversation and click **Use as reference** to switch the reference source. You can also upload a local image via the session attachment picker.
- **Start a fresh image**: Click the close icon (**Stop editing previous image**) on the chip to clear the reference and generate a brand-new image.

![Direct image generation in chat with the Editing previous image chip](../assets/user-guide/chat/image-generation-edit.png)

## Delegate Parallel Image Tasks to Subagents { #delegate }

When a workflow requires planning or analysis first followed by multiple images, stay on a normal chat model (such as **Auto**) and ask Archer in plain language to delegate image tasks to Subagents:

1. Upload any reference images through the session attachment picker first if needed.
2. Send your brief, for example:

```text
Draft two visual directions from the product spec, then launch two Subagents in parallel:
1. Generate a hero banner of the industrial sensor on a light background.
2. Generate a dashboard icon with a transparent background.
Summarize the file paths and composition notes once both finish.
```

3. `lead` launches parallel image Subagents using the workspace **Default image model** and passes authorized parent reference attachments automatically.
4. When each Subagent finishes, its **Settlement notice** in the main timeline includes clickable generated-image chips so you can preview outputs without filename collisions.

![Parallel image Subagent settlement notices with clickable generated image chips](../assets/user-guide/chat/image-subagent-settlement.png)

See [Subagents](subagents.md) for monitoring and control details.

## Stop Generation and Cost Metering { #stop-and-cost }

- **Stop anytime**: Click **Stop** in the bottom right of the input box to cancel an in-flight image request immediately. Archer preserves a neutral stopped notice in the transcript and writes no partial output files.
- **Per-image cost tracking**: When you configure a per-image unit price on the model, both direct turns and delegated Subagent image turns add to the session cost summary in the bottom stats bar and persist across reloads.

## Next Steps { #next-steps }

- Configure image models, test generation, and set the workspace default: [Model Configuration](models.md#image-models)
- Learn how Subagent orchestration and workspace limits work: [Subagents](subagents.md) · [Settings → Subagent](settings/subagents.md)
- Browse, preview, and download generated output files: [Attachments & Outputs](attachments-and-results.md)
