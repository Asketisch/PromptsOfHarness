<!--
source_module: "/$bunfs/root/chunk-xv20h9sv.js"
ccVersion: "2.1.332"
-->
@internal Whether Remote Control can be offered at all in this deployment (isRemoteControlDeploymentAvailable: not hard-disabled by managed settings, not nested in a remote environment, first-party provider). Only host-lifetime-stable conditions; transient ones (auth state, the GrowthBook rollout gate, the async org-compliance verdict) are deliberately excluded since hosts latch this from one initialize response — see the helper docstring. Lets IDE hosts hide their Remote Control affordance where it can never work. Absent (older CLI) → treat as available.
