## 描述 1

Optional caller-supplied definition id and revision for run correlation. Requires a writable journal; omit for ordinary workflows.

## 描述 2

Optional structured value bound to the `args` global. Pass actual JSON, not a stringified value.

## 描述 3

Optional. When true, start the workflow under the session and return a run handle immediately. The Background Tasks view can observe, cooperatively pause/resume, or stop it, and completion is delivered to the conversation when the run settles. A headless run waits for it before exiting. Defaults to false.
