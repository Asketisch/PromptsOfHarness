<!--
source_module: "/$bunfs/root/chunk-r847a7rs.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "h?'| `\"researcher\"` | An agent of this session, by its name |\\n| `\"main\"` | The main conversation (background subagents "
  - var_1: "h?\"\":\" Messages from teammates are delivered automatically; you don't check an inbox.\""
  - var_2: "R"
  - var_3: "F"
  - var_4: "s&&!h?'\\n\\n## Protocol responses (legacy)\\n\\nIf you receive a JSON message with `type: \"shutdown_request\"` or `type: \"pl"
-->

# SendMessage

Send a message to another agent.

```json
{"to": "researcher", "summary": "assign task 1", "message": "start on task #1"}
```

| `to` | |
|---|---|
${var_0}

Your plain text output is NOT visible to other agents — to communicate, you MUST call this tool.${var_1} Refer to agents by name — names keep working after an agent completes (a send resumes it from its transcript). Use the raw `agentId` (format `a...-...`) from its spawn result only when the agent has no name, or when a newer agent took the name (latest wins). When relaying, don't quote the original — it's already rendered to the user.${var_2}${var_3}${var_4}
