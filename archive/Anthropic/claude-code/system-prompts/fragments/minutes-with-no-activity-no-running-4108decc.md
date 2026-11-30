<!--
source_module: "/$bunfs/root/chunk-ftgeank4.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "kc.CONFIG_RELAUNCH_IDLE_MINUTES"
  - var_1: "kc.RELAUNCH_ENFORCEMENT_DEFAULT_HOURS"
  - var_2: "kc.RELAUNCH_ENFORCEMENT_DEFAULT_HOURS"
-->
${var_0} minutes with no activity (no running Claude task and no keyboard or pointer input); the user can also restart right away. Defaults to ${var_1} hours. Set a larger value (up to 336 = 14 days) to give users longer; `0` shows the dialog at the first observation.

A served value is read from the newest served configuration, so tightening or loosening the window takes effect without a restart once two re-checks in a row have served it, and a change to this key alone never asks for one. Like the update keys beside it, a value from a device-management profile that sets only app-behavior keys applies without making the rest of the configuration device-managed, and takes precedence over a served one. Because the key is grouped with the other app-behavior keys, a profile that sets any of them claims the whole group: set this key in the same profile as the update keys you deploy, or a served value is ignored on those devices and the ${var_2}-hour default applies.
