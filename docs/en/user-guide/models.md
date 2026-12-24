# Model Configuration { #_1 }

Archer uses a **model-neutral** design. It does not bundle or lock you into one model vendor. In **Settings → Models**, you can connect multiple cloud model providers or on-premises private model services in parallel. You can also switch models inside a session at any time.

![Models settings page](../assets/user-guide/models/models-settings-main.png)

## Model Neutrality and Model Categories { #model-neutrality }

- **Multi-vendor parallel connections**: One workspace can connect DeepSeek, OpenAI, Gemini, Qwen, Kimi, Volcengine Ark, and any `OpenAI-Compatible` private model service at the same time. You can also add multiple connections for the same provider type to separate accounts, proxy addresses, or team quotas.
- **Category-based configuration**: **Settings → Models** provides three tabs at the top to manage models by role:
    - **Chat models (LLM)**: Used for daily sessions, document tasks, data Q&A, semantic modeling, and automation tasks.
    - **Decision models (JEV)**: Used for initial equipment trend screening (for example, TypeSafe). Trends that need review go to the default chat model automatically.
    - **Forecast models**: Used for time-series trend and demand forecasting.
- **Workspace isolation and transparent metering**: Model providers, available model lists, and API keys stay isolated per workspace (namespace). **Price data source** at the bottom of the page syncs unit prices automatically so you can view token counts and costs for each turn.

## Switch Models in a Session { #switch-in-session }

After you configure multiple available models in your workspace, you can switch models inside the current session without starting a new session or restarting work. For example, switch to a strong reasoning model for complex analysis, or switch to a low-latency model for quick follow-ups:

1. Open a session and click the model selector at the bottom right of the input box (for example, `deepseek-v4-pro High` or `k3 · Auto`).
2. In the selector, use the left bar to filter by **Favorites** (star icon), **All models**, or a provider icon. You can also type in **Search models…** at the top. Select **Auto** to follow the workspace default model. Click the star next to a model to add it to favorites.
3. If the selected model supports thinking-depth control, select **Reasoning effort** on the right (`Default` / `Off` / `Low` / `High` / `Max`).
4. Send your next message. Archer uses the selected model immediately and continues the current session context.

![Switch models and reasoning effort in a session](../assets/user-guide/models/model-select-composer.png)

Switching rules:

- **Full context preserved**: Switching models applies only to subsequent replies. It never changes or removes previous messages, and the new model receives the current session context.
- **Session-level persistence**: After you pick a model manually, the session remembers your choice for later turns. It stays active until you pick another model or return to **Auto**.
- **Configure once, reuse everywhere**: Besides daily sessions, [Agent Profiles (AgentProfile)](settings/agent-profiles.md), automation tasks, and Wiki knowledge maintenance can each select their own model.

If the model list is empty, follow the steps below to add a provider and models, or ask your workspace administrator to configure them.

## Add a Model Provider { #add-provider }

1. Open **Settings → Models** (shortcut `⌘ + ,`), switch to the **Chat models (LLM)** tab, and click **Add provider** under **Model providers**.
2. Choose a provider type from the **Provider** dropdown at the top of the dialog. Archer includes presets for DeepSeek, Gemini, OpenAI, OpenAI-Compatible, Qwen, Z.ai, Kimi Coding, Kimi / Moonshot, and Volcengine Ark. You can add multiple connections for the same type.
3. Enter the connection details:
    - **Display name**: Distinguishes multiple connections, such as `DeepSeek` or `Intranet vLLM`.
    - **API Key**: Obtained from the provider console. Archer stores keys encrypted and never displays the full plaintext key after saving.
    - Expand **Advanced settings** as needed:
        - **Base URL**: Leave blank to use the provider default endpoint. Enter the actual endpoint when using a corporate proxy or private model service.
        - **Provider label**: Optional group name shown in the session model selector.

    ![Add provider dialog](../assets/user-guide/models/provider-add-dialog.png)

4. Click **Test connection** to check reachability before saving. When the test passes, select models below and click **Save and verify**.

## Add and Manage Models { #add-model }

1. In the **Choose Models** section of the add-provider dialog, add models in either way:
    - Click **Refresh model list** to discover models from the provider API. Search and check the models you need. The list shows context length, max output, and image input support.
    - Enter the exact model ID in the bottom input box (for example, `deepseek-chat`) and click **Add ID**.
2. Click **Save and verify**. Archer verifies each selected model automatically.

    ![Refresh model list and select models](../assets/user-guide/models/provider-select-models.png)

3. To update a connection or its models later, click **Manage** on the provider card. You can edit the display name, replace the API Key, or expand **Advanced settings** to update the Base URL and provider label. Below, you can check each model's verification status, supported reasoning levels, context length, and synced prices. You can also enable or disable models, or click **Add Model** to add more.

    ![Manage provider and verified models](../assets/user-guide/models/provider-manage-models.png)

Model statuses:

| Status | Meaning |
| --- | --- |
| Available | Verification passed. You can use the model in sessions and tasks. |
| Verifying | Archer is checking connectivity and model permissions automatically. |
| Verification failed | Check the error message, verify your API Key, quota, or network, and run **Test connection** to troubleshoot. |
| Disabled | Manually disabled. The model does not appear in the session model selector. |

To connect a self-hosted enterprise or open-source inference service, see [Connect an OpenAI-Compatible Private Model](#openai-compatible).

## Connect an OpenAI-Compatible Private Model { #openai-compatible }

Use an on-premises model service to keep data inside your corporate network. Supported services include vLLM, SGLang, [GPUStack](https://gpustack.ai/){ target="_blank" rel="noopener noreferrer" }, and other OpenAI-compatible gateways. Add a provider with the **OpenAI-Compatible** type and note these points:

- **Base URL**: Enter the full API endpoint from your service. Keep any required path prefix such as `/v1`.
- **API Key**: Leave this blank if your private intranet endpoint does not require authentication. The interface labels it **Private connection · No key**. If the gateway requires a key, enter it as usual.
- **Adding models**: If automatic discovery fails because the private gateway does not expose a model list endpoint, add models manually by model ID.
- **Network reachability**: In the team web app, the Archer server sends model requests. Confirm that the deployment host can reach the model endpoint.

## Use Models with Agent Profiles (AgentProfile) { #agent-profile-binding }

In **Settings → Profiles**, administrators or members can define dedicated [Agent Profiles (AgentProfile)](settings/agent-profiles.md) for different business roles. Each profile combines a system prompt, tool allowlist, skill mounts, and guardrail rules, and can set a **Default model (optional)**:

- **Bind a dedicated chat model**: Assign any verified **Chat models (LLM)** entry in the current workspace. For example, bind a strong reasoning model to a deep-analysis agent and a low-latency model to a daily-summary agent.
- **Follow your active configuration**: If you do not bind a model, select **Follow your active configuration**. The profile uses the current workspace's **Default chat model**.
- **Precedence across projects and sessions**: In **Auto** mode, Archer uses the default model bound to the session's active agent profile. Projects can set a [default agent profile](projects-and-sessions.md). If you pick a specific model manually, **your manual choice overrides the agent profile and workspace default** until you return to **Auto**.

## Set the Default Chat Model { #default-model }

The **Default chat model** is used automatically for new sessions and whenever the model selector is set to **Auto**.

1. At the top of **Settings → Models → Chat models (LLM)**, open the **Default chat model** dropdown and choose a model with the **Available** status.
2. During re-verification, Archer retains your default selection and marks it **Temporarily unavailable**. It returns to normal automatically after verification succeeds.

!!! note
    - After you switch workspaces (namespaces), configure the default model separately for each workspace.
    - If the current workspace has no available model, the home page displays **No chat model available**. Click **Configure chat model** to open this settings page directly.
    - In team deployments, only administrators can set the **Server default model**. It acts as a fallback when no model is specified and does not override a model chosen manually in a session.
