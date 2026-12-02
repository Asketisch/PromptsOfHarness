<!--
source_module: "/$bunfs/root/chunk-shv653jw.js"
ccVersion: "2.1.334"
-->
@internal On a turn that the session's client handed over (turn_start_resume_kind is turn_handoff), how long its turn_handoff control request waited from its arrival on the session server's SSE stream (--sdk-url) until the input loop read it, in integer ms on the monotonic clock, split into parts that frame_intake_phases_ms explains: startup_wait, control_requests_ahead and user_frames_ahead, each absent when 0, and before_read (the rest), always present. The values sum to the wait. Present only on results that carry turn_start_resume_kind. Absent on a claude-code-server tenant, when the host had handled too much since the arrival to say what the request waited behind, and from older producers.
