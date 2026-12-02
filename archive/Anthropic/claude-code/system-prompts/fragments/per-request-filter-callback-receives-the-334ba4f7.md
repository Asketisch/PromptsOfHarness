<!--
source_module: "/$bunfs/root/chunk-qjaw0h4x.js"
ccVersion: "2.1.334"
-->
Per-request filter callback. Receives the parsed HTTP request (web-standard Request) and request details, and returns {action, reason?, status?} or, for an allow, header edits (removeHeaders, setHeaders) and an onResponse observer. Denied requests get the status (403 by default) with the reason. If the callback throws, the request is denied. Applies to plain HTTP through the proxy and, when tlsTerminate is configured, to terminated HTTPS. SRT does not provide a policy language; library consumers own matching. This and the five options after it are read when the proxy starts; updateConfig does not change them.
