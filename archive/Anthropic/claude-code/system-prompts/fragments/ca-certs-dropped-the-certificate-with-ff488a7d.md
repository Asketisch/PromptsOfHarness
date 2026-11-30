<!--
source_module: "/$bunfs/root/chunk-d84w1afg.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "L"
  - var_1: "JSON.stringify(B??\"\")"
  - var_2: "k.unconfirmed"
-->
CA certs: Dropped the certificate with SHA-256 fingerprint ${var_0} and subject ${var_1}: it names itself as its issuer, but ${var_2}, and no CA that chains to a root in the CA list signed it. If another root certificate of the same CA signed it, this one stays once this list holds that root certificate too. Only the lists for Claude Code's own connections take certificates from the NODE_EXTRA_CA_CERTS file. If you add that root and connections still fail, take it out again: while this list holds it, the variable below changes nothing. CLAUDE_CODE_DISABLE_SELF_NAMED_CERT_DROP=1 keeps every such certificate, whoever signed it, and can break connections that work without it.
