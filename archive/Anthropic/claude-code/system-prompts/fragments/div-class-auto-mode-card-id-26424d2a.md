<!--
source_module: "/$bunfs/root/chunk-5mcw2myq.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "Qe(s.estimatedPrompts).toLocaleString()"
  - var_1: "s.nonAutoSessions.toLocaleString()"
  - var_2: "s.destructiveCommands>0?`<div class=\"auto-mode-note\">It stays careful: ${s.destructiveCommands.toLocaleString()} of thos"
-->

    <div class="auto-mode-card" id="section-auto-mode">
      <div class="auto-mode-title">Auto mode could have handled up to ~${var_0} permission prompts for you</div>
      <div class="auto-mode-desc">Across ${var_1} recent sessions, roughly that many tool calls fell outside Claude Code's always-safe set — each one a potential "can I run this?" interruption. Auto mode approves routine actions automatically and only checks in on risky ones. Press <code>Shift+Tab</code> in any session until the mode indicator shows auto.</div>
      ${var_2}
      <div class="auto-mode-fineprint">Estimated from your local session history; the actual number depends on your allowlist rules.</div>
    </div>
