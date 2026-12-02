<!--
source_module: "/$bunfs/root/chunk-asg9a95p.js"
ccVersion: "2.1.334"
-->
s own store if the system trust install already added the CA there,
  otherwise ${r}/java-truststore.p12 (password "changeit"). Confirm
  that JAVA_TOOL_OPTIONS sets a trustStore before pointing a build at either:
  where it sets none, set-up was skipped, has not finished or has failed. If
  the image or the build sets its own trustStore, that one wins — import the
  proxy CA into it with
  keytool -importcert -noprompt -alias ccr-agent-proxy -file ${r}/agent-proxy-ca.crt -keystore <their store>
  or point the build at the ready-made one. Bazel reads the managed block in
  /etc/bazel.bazelrc rather than JAVA_TOOL_OPTIONS.

### "405 Method Not Allowed" from the proxy

The tool sent a plain-HTTP (non-CONNECT) request: usually axios older than
1.16.1 (upgrade it) or a tool configured with HTTP_PROXY (unset HTTP_PROXY for
that tool — only HTTPS_PROXY is supported).

### 403 / 407 from the proxy

Most often the destination host is not allowed for this session. Do not retry
or route around it — report the blocked host.
Note: curl hides response bodies on failed CONNECTs; the [agent-proxy] lines
give the host and, where the egress proxy answered one, the HTTP status.

### 429 / 503 from the proxy

Too many connections or requests went through the proxy, or the egress proxy
was busy. The proxy can hold a connection for about a minute before it refuses
it, so a tool with a short timeout of its own may report only a timeout. Run
fewer downloads or requests at once, then retry.

The proxy also answers 429 immediately when too many connections to it are open,
idle ones included (too_many_connections in the [agent-proxy] lines under a
failed command). Look for a program that opens connections and never closes
them. New connections work again once some have closed.

### 408 from the proxy

The tool opened a connection to the proxy and sent no complete request within 30
seconds, so the proxy closed it. Retry once. If it happens again, the tool opens
connections before it has a request to send, it is paused or short of CPU, or its
request never ends with an empty line in CRLF form (bare LF line ends, or another
protocol such as SOCKS).

### "connection reset" / "unexpected disconnect" / "RPC failed" mid-transfer

Once a tunnel is up the proxy cannot send an error response, so a connection
it aborts (tunnel to the egress proxy lost, or an upload the tunnel stopped
accepting) reaches the tool as a bare reset. The [agent-proxy] lines name the
host and reason; look for them before concluding the remote service refused the
operation.

### Tool ignores the proxy entirely (timeouts with no proxy error)

Some clients do not read HTTPS_PROXY: Node
