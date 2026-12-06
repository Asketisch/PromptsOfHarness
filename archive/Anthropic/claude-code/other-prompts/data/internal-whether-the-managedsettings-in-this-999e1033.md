<!--
source_module: "/$bunfs/root/chunk-vh63a1m4.js"
ccVersion: "2.1.337"
-->
@internal Whether the `managedSettings` in this initialize are the ones the process stored at launch under --managed-settings-in-initialize, so a re-sent initialize with the same settings also reads true. True does not say that they are in force: state.parentSettingsIncluded of list_permission_rules says whether they count beside the machine's own managed settings. The request's `managedSettings` field sets nothing after launch. Absent when the request carried none, on CLIs that predate this field (those never read `managedSettings`), and from responders that do not store them. A host that sent them must send no prompt until this is true; the TypeScript SDK holds the prompt, and ends the session on any other answer.
