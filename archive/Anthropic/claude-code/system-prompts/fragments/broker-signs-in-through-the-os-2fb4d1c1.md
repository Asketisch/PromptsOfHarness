<!--
source_module: "/$bunfs/root/chunk-ftgeank4.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "e.idp"
  - var_1: "e.oidcKey"
-->
- **`broker`** — signs in through the OS identity broker (Web Account Manager on Windows, Company Portal on macOS). Requires the ${var_0} to be **Microsoft Entra ID** — the `issuer` on `${var_1}` must be `https://login.microsoftonline.com/{tenant-id}/v2.0`. The broker satisfies Conditional Access policies that require a compliant/managed device or token protection, and needs no loopback redirect. The Entra app registration must include the broker redirect URIs `ms-appx-web://Microsoft.AAD.BrokerPlugin/{client-id}` (Windows) and `msauth.com.anthropic.claudefordesktop://auth` (macOS) under the **Mobile and desktop applications** platform. Not supported on Linux.
