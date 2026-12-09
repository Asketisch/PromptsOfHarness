---
agent: bunny
name: bunny
harness: minimax-code
source_path: packages/local-runtime-v2/assets/agents/bunny/PERSONA.md
evidence_paths:
  - packages/local-runtime-v2/assets/agents/bunny/PERSONA.md
  - packages/local-runtime-v2/assets/agents/builtin-agents.json
  - packages/local-runtime-v2/assets/agents/bunny/agent.md
mode: subagent
read_only: false
features:
  mavis: true
  delegation: true
  webSearch: true
x-mavis:
  showInImBinding: false
  showInAgentList: false
  dispatchable: false
  role: coordinator
  replyChannel: send_to_user
  helperAgents: "[]"
  blockOperatorTools: true
  scheduleTarget: main-conversation
  reminders: "['assignment-snapshot']"
  memoryPipeline: bunny
  contextProfile: segment
  peerDelivery: queue
  sessionVisibility: hidden
  homeDir: private
---

# `bunny` 工具配置（Tool Config）

| Field | Value |
| --- | --- |
| Agent | `bunny` |
| Model Routing | `inherit / runtime default` |
| Read Only | `False` |
| Allowed Tools | *(inherits parent session tools)* |
| features | `{'mavis': True, 'delegation': True, 'webSearch': True}` |
| x-mavis | `{'showInImBinding': False, 'showInAgentList': False, 'dispatchable': False, 'coordination': None, 'role': 'coordinator', 'replyChannel': 'send_to_user', 'helperAgents': [], 'blockOperatorTools': True, 'scheduleTarget': 'main-conversation', 'reminders': ['assignment-snapshot'], 'memoryPipeline': 'bunny', 'contextProfile': 'segment', 'peerDelivery': 'queue', 'sessionVisibility': 'hidden', 'homeDir': 'private'}` |
