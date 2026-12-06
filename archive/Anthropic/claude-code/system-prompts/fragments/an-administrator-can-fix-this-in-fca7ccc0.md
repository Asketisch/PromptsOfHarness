<!--
source_module: "/$bunfs/root/chunk-qkfever7.js"
ccVersion: "2.1.337"
-->
An administrator can fix this in the managed settings that hold the hook or list its plugin: add the server to managedMcpServers (https servers only) or, if a plugin's MCP configuration provides it, list that plugin under enabledPlugins and its marketplace under extraKnownMarketplaces. Otherwise, move the server into such a plugin and set the hook's server field to plugin:plugin-name:server-name. Listing the server in a managed-mcp.json file works too, but most other MCP servers, including plugins' servers and connectors, then stop loading, so other hooks can fail.
