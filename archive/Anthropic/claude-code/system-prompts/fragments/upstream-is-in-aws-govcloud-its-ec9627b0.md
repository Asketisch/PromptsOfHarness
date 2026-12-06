<!--
source_module: "/$bunfs/root/chunk-s9am54pk.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "g.name"
  - var_1: "E.map((S)=>`'${S.name}'`).join(\", \")"
  - var_2: "g.name"
-->
upstream '${var_0}' is in AWS GovCloud (its region starts with us-gov-), but developers it serves can also use these upstreams outside GovCloud: ${var_1}. Their whole conversation can go there without notice, for example when they pick a model served there, or when a request or token count for a model both serve fails and the gateway fails over. To keep each developer on one side, set groups on '${var_2}' and on each upstream named here, so that no group is listed on both sides and no developer belongs to groups on both sides.
