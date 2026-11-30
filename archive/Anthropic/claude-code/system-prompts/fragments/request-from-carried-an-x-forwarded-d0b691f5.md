<!--
source_module: "/$bunfs/root/chunk-41t68zec.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "W"
  - var_1: "i.length===0?\"listen.trusted_proxies is not set\":`${W} is not in listen.trusted_proxies`"
  - var_2: "W"
  - var_3: "W"
-->
request from ${var_0} carried an X-Forwarded-For header, but ${var_1}, so the gateway ignored the header and used ${var_2} as the client address. If ${var_3} is your load balancer or ingress, every developer behind it shares one sign-in rate limit (rate_limits), and access_control and audit events see only that address. List its source range, and nothing wider, in listen.trusted_proxies only if it adds the connecting address to the header itself, or if clients can reach it only through another proxy that does. If it only passes on what clients send, listing it lets them fake their address and get past access_control and rate_limits. Have it add the address before you list it, or raise rate_limits instead. If developers connect to the gateway directly and something on their side adds the header, nothing needs to change. Logged once per start, however many requests are affected.
