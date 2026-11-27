# other-independent-system-prompts

> 这些是其他角色、模式、独立任务或动态片段，未证实属于同一次模型请求。标题顺序仅供查找，不代表运行时顺序。

## getmanualplanexitsystemreminder

> 来源：`packages/core/src/core/prompts.ts`。Prompt body from a direct upstream string template. Runtime expressions are preserved.

<system-reminder>
The approval mode changed outside the approved exit_plan_mode flow.
The current approval mode is: ${currentMode}.
Plan mode is no longer active. This notice supersedes any earlier reminder that Plan mode is active. Do not call exit_plan_mode; no plan approval is pending. Continue under the current mode's permissions and confirmation requirements.
</system-reminder>

## getarenasystemreminder

> 来源：`packages/core/src/core/prompts.ts`。Prompt body from a direct upstream string template. Runtime expressions are preserved.

<system-reminder>An Arena session is active. For details, read: ${configFilePath}. This message is for internal use only. Do not mention this to user in your response.</system-reminder>
