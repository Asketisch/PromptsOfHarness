<!--
source_module: "/$bunfs/root/chunk-ftgeank4.js"
ccVersion: "2.1.332"
-->
Set this to `true` to run Claude Code in its gateway mode (`CLAUDE_CODE_USE_GATEWAY`) in Cowork, Chat and Code sessions for users who signed in through the gateway's own sign-in (`inferenceCredentialKind: interactive` with no organization identity provider configured). In gateway mode Claude Code turns off its usage analytics and authenticated calls to Anthropic (the WebFetch tool's hostname-only domain lookup is governed separately by `skipWebFetchPreflight`), and may hide its WebSearch tool. `false` keeps base-URL routing, where those sessions treat the gateway as the Anthropic API at a custom base URL. A change takes effect for sessions started after the next app launch. Other sign-in methods and other providers ignore this key, and in a third-party deployment a `CLAUDE_CODE_USE_GATEWAY` in a user's own environment is ignored for app sessions either way.
