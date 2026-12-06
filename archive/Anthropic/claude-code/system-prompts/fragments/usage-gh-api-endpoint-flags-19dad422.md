<!--
source_module: "/$bunfs/root/chunk-mbvpnpt7.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "Ae"
  - var_1: "He"
  - var_2: "t?`It makes GitHub REST API requests to ${Er}, or to the GitHub Enterprise\nhost of this checkout's remote (or --hostname"
  - var_3: "o?`\n      --hostname <host>     GitHub host of the request${t?\"\":\", as GH_HOST\"} (default ${Er}, or the\n                "
  - var_4: "o&&!t?\"remotes on those hosts\":`${Er} remotes`"
  - var_5: "t?`\nA repository with no ${Er} remote is read for its other remotes the same\nway, and the remote chosen names the host t"
  - var_6: "Z"
-->
Usage: gh api <endpoint> [flags]

This gh is ${var_0}:
${var_1}.
${var_2}
A GitHub CLI installed during the session takes this one's place once it is on
PATH. On a self-hosted runner that one has only the GitHub credentials the
runner's operator provides and does not go through this session's GitHub proxy.

Flags:${var_3}
  -X, --method <method>     HTTP method (default GET, or POST with parameters or --input)
  -f, --raw-field key=value String parameter
  -F, --field key=value     Typed parameter: true, false, null and integers become JSON
                            values, {owner} {repo} {branch} are filled in, @file reads a
                            file, @- reads standard input
  -H, --header 'Name: v'    Request header
      --input <file>        File to send as the request body (- for standard input)
  -i, --include             Print the response status line and headers
      --paginate            Follow the response's rel="next" links (GET only)
  -q, --jq <expression>     Filter the response with jq (needs jq on PATH; without it, pipe the
                            output to a JSON tool that is installed)
      --silent              Do not print the response body

{owner}, {repo} and {branch} (or :owner, :repo, :branch) in the endpoint and in
-F values are filled in from GH_REPO, else from the ${var_4} of the
current repository: upstream, github, origin, then the others by name.${var_5}

Example: gh api repos/{owner}/{repo}/pulls -F title=@<title-file> -f head='my-branch' -f base='main'
${var_6}
