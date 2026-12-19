---
tool: Artifact
harness: claude-code
source_path: package/sdk-tools.d.ts
schema_origin: sdk-tools-dts
output_contract: structured-output-schema
---

# `Artifact`

## 1. Description（模型可见描述）

Official `@anthropic-ai/claude-code` schema `ArtifactInput` / `ArtifactOutput`.

## 2. Input Schema（入参）

| Parameter | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `file_path` | `string` | No | `-` | Path to the .html file to render. Required to publish (the default action). Use a short, distinctive basename — it is the last-resort title when the HTML has no <title> and no `title` parameter is given. For 'upload_asset', the local image, video, PDF, font, stylesheet (CSS), script (JS), or text (CSV, Markdown, JSON, plain text) file to upload. |
| `favicon` | `string` | No | `-` | Deprecated; omit it. Use `icon`. |
| `icon` | `string` | No | `-` | One short generic word for the artifact's browser-tab icon, such as chart, calendar, recipe, code or map — a plain signifier, not a product or brand name. Include it on every page's first publish; omit when republishing to keep the current icon, and pass a new one only when the user asks. |
| `limit` | `number` | No | `-` | list only: maximum artifacts to return (default 25). |
| `page_token` | `string` | No | `-` | list only: the `next_page_token` a listing of the same scope gave, to list the artifacts after it. |
| `search` | `string` | No | `-` | list only: words to look for. Returns the artifacts whose title has all of them and, where this account can search text, those whose text matches. The default `scope` is then 'all'. Not with `page_token`. |
| `scope` | `"mine" | "shared" | "all"` | No | `-` | list only: 'mine' (default) lists artifacts the user owns; 'shared' lists artifacts other people shared with the user; 'all' lists both. Rows are labeled (mine)/(shared) whenever scope is not 'mine'. |
| `title` | `string` | No | `-` | Title for the artifact — the name shown in the browser tab and gallery. A short, distinctive noun-phrase name, in sentence case unless the user gave it — not a generic label, a summary, or a name with an appended explainer. Prefer a <title> tag at the top of the HTML itself; this parameter fills in only when the file lacks one in the first 8KB of the file, and never overrides the tag. HTML publishes only — Markdown pages keep their filename identity. Content always comes from file_path — there is no inline content parameter. |
| `description` | `string` | No | `-` | One-sentence subtitle shown on the gallery card. Say what the page is or does. |
| `label` | `string` | No | `-` | A short name for this publish, max 60 chars (e.g. "Draft to legal"). Optional — a few words, not a description. |
| `url` | `string` | No | `-` | An existing artifact's claude.ai link (claude.ai/artifact/{id} or claude.ai/code/artifact/{uuid}; a chat, project or session link is not one) to update in place. Pass whenever the user wants to update an artifact this conversation did not publish — "update my artifact", "keep the same link", a pasted artifact URL — and find the URL with action: "list" or ask the user for the link if you don't have it; without this, the publish creates a separate artifact instead of updating the existing one. Omit for new artifacts and same-conversation redeploys. Must be an artifact the user owns or was given edit access to (a read of it says "writer"). Before publishing to an artifact this conversation has neither read nor published, read it (action: "read") and build on what comes back; a publish sent without that read is refused. A refusal that hands you the live version counts as that read: merge your edits into that version and publish that; never resend the refused content unchanged. For 'read' and the other url-addressed actions: the artifact to act on. |
| `prompt` | `string` | No | `-` | read only: what to extract from an artifact shared with the user — its content reaches you as an isolated summary answering this. Ignored for artifacts the user owns and for a page published in this session's own Slack channel (raw content is returned); optional. |
| `force` | `boolean` | No | `-` | Last-resort overwrite that DISCARDS the newer published version's page — another session's publish, or someone's save from a page that can publish new versions of itself. On a conflict the fix is to merge your changes onto the newer content (handed to you in the rejection, or re-read) and publish again — not force. Pass force:true only when the user has explicitly said to discard that specific version; never to get past a conflict on your own judgment. The tracked baseVersion is still sent; with force:true the server treats it as informational and overwrites, unless it refuses force over a version saved from inside the page. Omit (or false) so a concurrent write conflicts instead of being silently clobbered. |
| `pin` | `boolean` | No | `-` | publish only: true also pins the published artifact to the user's claude.ai sidebar once it is published — pass it only when the user asked for that; a pin that fails never fails the publish (the result says so). |
| `out_dir` | `string` | No | `-` | read_asset: directory to save into — default: this artifact’s folder in your scratchpad directory, where saving needs no approval and which you can Read from. read_asset names the file by the asset id plus the extension for its type; saving to any directory other than the default is an ordinary file save the user may be asked to approve. |
| `file_paths` | `[string, ...string[]]` | No | `-` | upload_asset: several local image, video, PDF, font, stylesheet or script files in place of `file_path`, up to 25 in one call, all into the artifact that `url` names; one approval covers the call, and the result lists each file's id and url, or why it was not uploaded. A CSV, Markdown, JSON or plain-text file, a symbolic or hard link, and a file outside the working directory each go in a call of their own with `file_path`. @minItems 1 @maxItems 25 |
| `asset_id` | `string` | No | `-` | read_asset and delete_asset: the asset's id (32 hex characters), from a list_assets or upload_asset result. |
| `after` | `string` | No | `-` | list_assets only: the `next` value from a previous list_assets result, to continue that listing. |
| `origin` | `"person"` | No | `-` | upload_asset only: set to "person" when the file, or every file in `file_paths`, is one the person attached or shared, even if you cut, converted or re-encoded it. Leave it out otherwise. |
| `capabilities` | `{ [k: string]: unknown; }` | No | `-` | Runtime capabilities this page declares, as {name: config}. The control plane is the authority on valid names and config shapes. An empty object clears any previously stored declaration; omit the field on a redeploy to carry the stored declaration forward unchanged. Before declaring any capability, load the `artifact-capabilities` skill for the current contract and per-capability guidance. |
| `contract` | `"latest" | string` | No | `-` | The artifact's runtime version. Omit to keep its current version (the default); 'latest' to upgrade; a specific version to pin or roll back. Changing it changes how the published page behaves — pass only when the author explicitly intends the change, never as a side effect of editing. |

<details>
<summary>Raw Input Schema / Source Contract</summary>

```ts
export interface ArtifactInput {
  /**
   * Omit (or 'publish') to publish file_path. 'list' enumerates artifacts — the user's own by default, see `scope`; only `limit`, `scope`, `search` and `page_token` may accompany it. 'read' returns the content of the published artifact at `url` (raw HTML for the user's own; an isolated summary, steered by the optional `prompt`, for one someone else owns, though a page published in this session's own Slack channel can come back in full as untrusted content) — see **Calls**. 'watch', 'unwatch', and 'status' manage live-update subscriptions through which a session keeps track of new versions of an artifact published elsewhere, and those aren't available in this session: 'watch' only reports that — this session does not keep track of new versions — and 'status' lists this session's artifact watches (pass `url` to check one). 'upload_asset' adds one local media, PDF, font, or text file to an existing artifact — pass `url` and `file_path` (or `file_paths` for several in one call). 'list_assets' lists the files in an artifact's asset store (pass `url`; `after` continues a listing), 'read_asset' saves one of them to a local file named by its id (pass `url` and `asset_id`, optionally `out_dir`), and 'delete_asset' permanently removes one (pass `url` and `asset_id`). See **Artifact assets** above. 'pin' adds the artifact at `url` to the user's pinned list in their claude.ai sidebar and 'unpin' removes it (nothing else may accompany either) — private to the user, reversible, and no change to who can see the artifact.
   */
  action?:
    | "publish"
    | "list"
    | "read"
    | "list_types"
    | "watch"
    | "unwatch"
    | "status"
    | "upload_asset"
    | "list_assets"
    | "read_asset"
    | "delete_asset"
    | "pin"
    | "unpin";
  /**
   * Path to the .html file to render. Required to publish (the default action). Use a short, distinctive basename — it is the last-resort title when the HTML has no <title> and no `title` parameter is given. For 'upload_asset', the local image, video, PDF, font, stylesheet (CSS), script (JS), or text (CSV, Markdown, JSON, plain text) file to upload.
   */
  file_path?: string;
  /**
   * Deprecated; omit it. Use `icon`.
   */
  favicon?: string;
  /**
   * One short generic word for the artifact's browser-tab icon, such as chart, calendar, recipe, code or map — a plain signifier, not a product or brand name. Include it on every page's first publish; omit when republishing to keep the current icon, and pass a new one only when the user asks.
   */
  icon?: string;
  /**
   * list only: maximum artifacts to return (default 25).
   */
  limit?: number;
  /**
   * list only: the `next_page_token` a listing of the same scope gave, to list the artifacts after it.
   */
  page_token?: string;
  /**
   * list only: words to look for. Returns the artifacts whose title has all of them and, where this account can search text, those whose text matches. The default `scope` is then 'all'. Not with `page_token`.
   */
  search?: string;
  /**
   * list only: 'mine' (default) lists artifacts the user owns; 'shared' lists artifacts other people shared with the user; 'all' lists both. Rows are labeled (mine)/(shared) whenever scope is not 'mine'.
   */
  scope?: "mine" | "shared" | "all";
  /**
   * Title for the artifact — the name shown in the browser tab and gallery. A short, distinctive noun-phrase name, in sentence case unless the user gave it — not a generic label, a summary, or a name with an appended explainer. Prefer a <title> tag at the top of the HTML itself; this parameter fills in only when the file lacks one in the first 8KB of the file, and never overrides the tag. HTML publishes only — Markdown pages keep their filename identity. Content always comes from file_path — there is no inline content parameter.
   */
  title?: string;
  /**
   * One-sentence subtitle shown on the gallery card. Say what the page is or does.
   */
  description?: string;
  /**
   * A short name for this publish, max 60 chars (e.g. "Draft to legal"). Optional — a few words, not a description.
   */
  label?: string;
  /**
   * An existing artifact's claude.ai link (claude.ai/artifact/{id} or claude.ai/code/artifact/{uuid}; a chat, project or session link is not one) to update in place. Pass whenever the user wants to update an artifact this conversation did not publish — "update my artifact", "keep the same link", a pasted artifact URL — and find the URL with action: "list" or ask the user for the link if you don't have it; without this, the publish creates a separate artifact instead of updating the existing one. Omit for new artifacts and same-conversation redeploys. Must be an artifact the user owns or was given edit access to (a read of it says "writer"). Before publishing to an artifact this conversation has neither read nor published, read it (action: "read") and build on what comes back; a publish sent without that read is refused. A refusal that hands you the live version counts as that read: merge your edits into that version and publish that; never resend the refused content unchanged. For 'read' and the other url-addressed actions: the artifact to act on.
   */
  url?: string;
  /**
   * read only: what to extract from an artifact shared with the user — its content reaches you as an isolated summary answering this. Ignored for artifacts the user owns and for a page published in this session's own Slack channel (raw content is returned); optional.
   */
  prompt?: string;
  /**
   * Last-resort overwrite that DISCARDS the newer published version's page — another session's publish, or someone's save from a page that can publish new versions of itself. On a conflict the fix is to merge your changes onto the newer content (handed to you in the rejection, or re-read) and publish again — not force. Pass force:true only when the user has explicitly said to discard that specific version; never to get past a conflict on your own judgment. The tracked baseVersion is still sent; with force:true the server treats it as informational and overwrites, unless it refuses force over a version saved from inside the page. Omit (or false) so a concurrent write conflicts instead of being silently clobbered.
   */
  force?: boolean;
  /**
   * publish only: true also pins the published artifact to the user's claude.ai sidebar once it is published — pass it only when the user asked for that; a pin that fails never fails the publish (the result says so).
   */
  pin?: boolean;
  /**
   * read_asset: directory to save into — default: this artifact’s folder in your scratchpad directory, where saving needs no approval and which you can Read from. read_asset names the file by the asset id plus the extension for its type; saving to any directory other than the default is an ordinary file save the user may be asked to approve.
   */
  out_dir?: string;
  /**
   * upload_asset: several local image, video, PDF, font, stylesheet or script files in place of `file_path`, up to 25 in one call, all into the artifact that `url` names; one approval covers the call, and the result lists each file's id and url, or why it was not uploaded. A CSV, Markdown, JSON or plain-text file, a symbolic or hard link, and a file outside the working directory each go in a call of their own with `file_path`.
   *
   * @minItems 1
   * @maxItems 25
   */
  file_paths?: [string, ...string[]];
  /**
   * read_asset and delete_asset: the asset's id (32 hex characters), from a list_assets or upload_asset result.
   */
  asset_id?: string;
  /**
   * list_assets only: the `next` value from a previous list_assets result, to continue that listing.
   */
  after?: string;
  /**
   * upload_asset only: set to "person" when the file, or every file in `file_paths`, is one the person attached or shared, even if you cut, converted or re-encoded it. Leave it out otherwise.
   */
  origin?: "person";
  /**
   * Runtime capabilities this page declares, as {name: config}. The control plane is the authority on valid names and config shapes. An empty object clears any previously stored declaration; omit the field on a redeploy to carry the stored declaration forward unchanged. Before declaring any capability, load the `artifact-capabilities` skill for the current contract and per-capability guidance.
   */
  capabilities?: {
    [k: string]: unknown;
  };
  /**
   * The artifact's runtime version. Omit to keep its current version (the default); 'latest' to upgrade; a specific version to pin or roll back. Changing it changes how the published page behaves — pass only when the author explicitly intends the change, never as a side effect of editing.
   */
  contract?: "latest" | string;
}
```

</details>

## 3. Output / Return Contract（出参 / 返回语义）

- Typed contract `ArtifactOutput` defined in official `@anthropic-ai/claude-code` `sdk-tools.d.ts`.

<details>
<summary>Raw Output Schema / Return Definition</summary>

```ts
export type ArtifactOutput =
  | {
      url: string;
      path: string;
      artifact_id?: string;
      title?: string;
      version?: string;
      capabilities?: unknown;
      stored?: {
        contract: string;
        preferredContract?: string;
        capabilities?: {
          [k: string]: unknown;
        };
        carried?: boolean;
        read?: string;
      };
      warnings?: string[];
      publishesRemaining?: number;
      publishesResetAt?: number;
      contract?: string;
      updated?: boolean;
      owned?: boolean;
      icon?: string;
      faviconSent?: true;
      iconDropped?: true;
      audience?: string;
      folder_audience?: "others" | "unknown";
      outsiders_invited?: true;
      created_this_turn?: true;
      seq?: number;
      unchanged?: true;
      liveSubscription?: string;
      pinned?: boolean;
    }
  | {
      artifacts: {
        title: string;
        url: string;
        favicon?: string;
        updatedAt?: string;
        lastViewedAt?: string;
        rel?: "mine" | "shared";
        external?: true;
        role?: "editor" | "commenter" | "reader" | "viewer";
        outsidersMayHaveWritten?: true;
        listedKind?: string;
        pinned?: boolean;
      }[];
      truncated?: boolean;
      total?: number;
      total_at_least?: true;
      next_page_token?: string;
      pins_enabled?: boolean;
      scope?: "shared" | "all";
      external_listed?: true;
      search?: {
        text?: string;
        foreign?: true;
      };
    }
  | {
      read: {
        url: string;
        bytes: number;
        code: number;
        codeText: string;
        result: string;
        durationMs: number;
        title?: string;
      };
      owned?: boolean;
      artifactRead?: {
        slug: string;
        ver?: string;
        seeded?: false;
      };
    }
  | {
      watch: {
        url: string;
        watching: boolean;
        outcome: string;
        reason?: string;
        durable_skip_reason?: string;
        task_id?: string;
        since?: number;
        token_expires_at?: number;
        rail?: string;
        trigger_id?: string;
        durable_since?: string;
        status?: number;
        detail?: string;
        note?: string;
        events?: string[];
      };
    }
  | {
      unwatch: {
        url: string;
        was_watching: boolean;
      };
    }
  | {
      watches: (
        | {
            url: string;
            task_id: string;
            since: number;
            explicit: boolean;
            connected: boolean;
            connecting?: boolean;
            token_expires_at: number;
            armed_via?: string;
          }
        | {
            url: string;
            rail: "durable_wake";
            trigger_id: string;
            since: string;
            events?: string[];
            restored?: boolean;
          }
        | {
            url: string;
            rail: "live_stopped";
            since?: number;
            explicit?: boolean;
            armed_via?: string;
            stop_kind: string;
          }
      )[];
      filter_url?: string;
      arms?: {
        url: string;
        rail?: string;
        state: string;
        reconnect?: boolean;
        failures?: number;
        max_failures?: number;
        next_in_s?: number;
        last_failure?: string;
        reason?: string;
        detail?: string;
        server_message?: string;
        at?: number;
      }[];
    }
  | {
      written?: {
        url: string;
      };
      owned?: boolean;
      asset_upload: {
        id: string;
        url: string;
        size_bytes: number;
        content_type: string;
        sha256?: string;
        file_name: string;
      };
    }
  | {
      written?: {
        url: string;
      };
      owned?: boolean;
      asset_uploads: {
        url: string;
        /**
         * @minItems 1
         * @maxItems 25
         */
        results: [
          (
            | {
                file_path: string;
                status: "uploaded";
                id: string;
                url: string;
                size_bytes: number;
                content_type: string;
                sha256?: string;
                file_name: string;
              }
            | {
                file_path: string;
                status: "failed" | "not_attempted";
                reason: string;
                message: string;
                may_be_stored?: true;
              }
          ),
          ...(
            | {
                file_path: string;
                status: "uploaded";
                id: string;
                url: string;
                size_bytes: number;
                content_type: string;
                sha256?: string;
                file_name: string;
              }
            | {
                file_path: string;
                status: "failed" | "not_attempted";
                reason: string;
                message: string;
                may_be_stored?: true;
              }
          )[]
        ];
      };
    }
  | {
      asset_list: {
        url: string;
        /**
         * @maxItems 1000
         */
        assets: {
          id: string;
          url: string;
          content_type: string;
          size_bytes: number;
          sha256?: string;
          created_at: string;
        }[];
        usage: {
          files: number;
          bytes: number;
          max_files: number;
          max_bytes: number;
        };
        next?: string;
        cowritten?: true;
        outside_writer?: true;
      };
    }
  | {
      asset_read: {
        id: string;
        path: string;
        size_bytes: number;
        content_type: string;
        sha256: string;
        cowritten?: true;
        outside_writer?: true;
        public_read?: true;
        foreign?: true;
      };
    }
  | {
      written?: {
        url: string;
      };
      owned?: boolean;
      asset_delete: {
        id: string;
        deleted: boolean;
      };
    }
  | {
      pin: {
        action: "pin" | "unpin";
        url: string;
        pinned: boolean;
        title?: string;
      };
    };
```

</details>
