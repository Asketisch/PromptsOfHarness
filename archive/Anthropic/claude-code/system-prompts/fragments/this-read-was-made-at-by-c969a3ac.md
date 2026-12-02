<!--
source_module: "/$bunfs/root/chunk-a8q11wvs.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "new Date(l).toISOString()"
  - var_1: "ie"
  - var_2: "ie"
-->
 This read was made at ${var_0} by this machine's clock. A time that a body tells you to treat as current is when that notification fired, which is earlier than now by however long it waited. In each header, "queued at" is when the server queued the notification, by the server's clock, and "reached this session" is how long before this read it arrived here. Where its queued-at time is more than ${var_1} minutes before its arrival here, the header also gives the whole wait, which compares the two clocks and can be off by their difference. Where the header gives no whole wait, count the notification as having waited only the time since it reached this session: a gap of up to ${var_2} minutes between its queued-at time and its arrival here may be just the two clocks.
