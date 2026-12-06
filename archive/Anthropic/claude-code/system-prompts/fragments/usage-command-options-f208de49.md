<!--
source_module: "/$bunfs/root/chunk-amnw5phc.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "v"
  - var_1: "_e"
  - var_2: "me"
  - var_3: "C7t"
  - var_4: "xMs"
  - var_5: "Svr"
-->
Usage: ${var_0} <command> [options]

Runs the self-hosted agent proxy at the version this Claude Code pins, as if
it came with Claude Code, on its own Linux machine or in a container. The
self-hosted agent proxy setup guide says how to set it up, update it and roll
it back. Nothing switches back by itself.

Commands:
  run         Run the pinned version in place of this process: from
              ~/.local/share/${var_1} ($XDG_DATA_HOME) when it
              is there and matches the sha256 this Claude Code carries for
              it, else downloaded there first with the key. Exits
              ${var_2} on a refusal no retry fixes (a missing or
              refused key, a version no longer supported, no pin, this
              platform, a usage error) and 1, after a wait, on anything
              worth retrying.
  download    Download the pinned version into that cache, as run would,
              and exit, so a restart has nothing left to fetch.
  status      Show the pin, the cached versions, the key, the proxy's
              service, a running proxy and whether it reports ready.
  doctor      Check them, the API, the update host and the service's
              settings. From another login than the proxy's account, that
              account's cache, key, and Claude settings are left to its own
              doctor:
              sudo -u agent-proxy -H <its claude> self-hosted-agent-proxy doctor

Options:
  --key-file <path>     The agent proxy key (${var_3}),
                        default ${var_4}.
  --api-url <url>       The Anthropic API (${var_5}).
  -h, --help            Show this help.

Behind an egress proxy, set HTTPS_PROXY (and NO_PROXY) for run, download and
doctor, and in the proxy's service: the proxy does not read ALL_PROXY.
These commands are Linux only and need no Claude login.
