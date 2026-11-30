---
tool: bash
harness: zcode
source_path: apps/zcode-cli/packages/core/src/tool/handlers/bash-prompt.ts
evidence_paths:
  - apps/zcode-cli/packages/core/src/tool/handlers/bash-prompt.ts
  - apps/zcode-cli/packages/contracts/src/tools/bash.ts
schema_origin: zod-contract
output_contract: structured-and-rendered
---

# `bash`

## 1. Description（模型可见描述）

*(No static literal description extracted; see upstream source.)*

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | `string` | Yes | `-` | The command to execute |
| `timeout` | `number` | No | `-` |  |
| `description` | `string` | No | `-` |  |
| `run_in_background` | `string` | No | `-` | Set to true to run this command in the background. |
| `dangerouslyDisableSandbox` | `string` | No | `-` |  |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
z.object({
    command: z.string().describe("The command to execute"),
    /**
     * Optional timeout in milliseconds (max 600000 for a foreground command)
     */
    timeout: semanticNumber(z.number())
      .optional()
      .describe(
        `Optional timeout in milliseconds (max ${MAX_BASH_TIMEOUT_MS} for a foreground command)`,
      ),
    /**
     * Clear, concise description of what this command does in active voice.
     * Never use words like "complex" or "risk" in the description - just describe what it does.
     *
     * For simple commands (git, npm, standard CLI tools), keep it brief (5-10 words):
     * - ls → "List files in current directory"
     * - git status → "Show working tree status"
     * - npm install → "Install package dependencies"
     *
     * For commands that are harder to parse at a glance (piped commands, obscure flags, etc.),
     * add enough context to clarify what it does:
     * - find . -name "*.tmp" -exec rm {} \; → "Find and delete all .tmp files recursively"
     * - git reset --hard origin/main → "Discard all local changes and match remote main"
     * - curl -s url | jq '.data[]' → "Fetch JSON from URL and extract data array elements"
     */
    description: z.string().optional().describe(BASH_DESCRIPTION_FIELD_PROMPT),
    /**
     * Set to true to run this command in the background. Use Read to read the output later.
     */
    run_in_background: semanticBoolean()
      .optional()
      .describe("Set to true to run this command in the background."),
    /**
     * Set this to true to dangerously override sandbox mode and run commands without sandboxing.
     */
    dangerouslyDisableSandbox: semanticBoolean()
      .optional()
      .describe(
        "Set this to true to dangerously override sandbox mode and run commands without sandboxing.",
      ),
  })
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed output contract interfaces: `BashOutput`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export interface BashOutput {
  /**
   * The standard output of the command
   */
  stdout: string;
  /**
   * The standard error output of the command
   */
  stderr: string;
  /**
   * Structured execution status
   */
  status?: "completed" | "failed" | "timed_out" | "cancelled" | "spawn_error" | "backgrounded";
  /**
   * Process exit code. Non-zero exits are represented here instead of thrown.
   */
  exitCode?: number;
  /**
   * Process exit signal, when available
   */
  signal?: string;
  /**
   * Whether timeout policy stopped the command
   */
  timedOut?: boolean;
  /**
   * Whether cancellation stopped the command
   */
  cancelled?: boolean;
  /**
   * Whether stdout was truncated for inline return
   */
  stdoutTruncated?: boolean;
  /**
   * Whether stderr was truncated for inline return
   */
  stderrTruncated?: boolean;
  /**
   * Total stdout bytes observed
   */
  stdoutBytes?: number;
  /**
   * Total stderr bytes observed
   */
  stderrBytes?: number;
  /**
   * Path to raw output file for large MCP tool outputs
   */
  rawOutputPath?: string;
  /**
   * Whether the command was interrupted
   */
  interrupted: boolean;
  /**
   * Flag to indicate if stdout contains image data
   */
  isImage?: boolean;
  /**
   * ID of the background task if command is running in background
   */
  backgroundTaskId?: string;
  /**
   * True if the user manually backgrounded the command with Ctrl+B
   */
  backgroundedByUser?: boolean;
  /**
   * True if assistant-mode auto-backgrounded a long-running blocking command
   */
  assistantAutoBackgrounded?: boolean;
  /**
   * 前台命令超过超时时间后被转到后台时，记录当时的超时毫秒数
   */
  timedOutAfterMs?: number;
  /**
   * 转后台的命令会改目录（cd / pushd / popd / chdir）时，记录转后台时的会话 cwd；
   * 模型文案据此说明会话 cwd 不变。
   */
  backgroundSessionCwd?: string;
  /**
   * 后台命令属于同步启动的子代理；模型文案据此说明最终回复之后不会再有通知。
   */
  backgroundInSyncSubagent?: boolean;
  /**
   * Flag to indicate if sandbox mode was overridden
   */
  dangerouslyDisableSandbox?: boolean;
  /**
   * Semantic interpretation for non-error exit codes with special meaning
   */
  returnCodeInterpretation?: string;
  /**
   * Whether the command is expected to produce no output on success
   */
  noOutputExpected?: boolean;
  /**
   * Structured content blocks
   */
  structuredContent?: unknown[];
  /**
   * Path to the persisted full output in tool-results dir (set when output is too large for inline)
   */
  persistedOutputPath?: string;
  /**
   * Path to the persisted stdout stream, when stdout was written to an execution artifact.
   */
  stdoutPersistedOutputPath?: string;
  /**
   * Path to the persisted stderr stream, when stderr was written to an execution artifact.
   */
  stderrPersistedOutputPath?: string;
  /**
   * Total size of the output in bytes (set when output is too large for inline)
   */
  persistedOutputSize?: number;
  /**
   * Persisted stdout artifact bytes, when stdout was written to an execution artifact.
   */
  stdoutPersistedOutputSize?: number;
  /**
   * Persisted stderr artifact bytes, when stderr was written to an execution artifact.
   */
  stderrPersistedOutputSize?: number;
  /**
   * Model-facing note listing readFileState entries whose mtime bumped during this command
   */
  staleReadFileStateHint?: string;
  /**
   * gh 命令触发 GitHub API rate limit 时，追加给模型的 system-reminder。
   */
  ghRateLimitHint?: string;
}
```

</details>
