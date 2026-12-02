<!--
source_module: "/$bunfs/root/chunk-s5wqj2xm.js"
ccVersion: "2.1.334"
expressions:
  - var_0: "p.filter((t)=>e.includes(t.family)).map((t)=>{let i=T.format(new Date(`${t.date}T00:00:00Z`));return`- ${t.name} (${t.id"
  - var_1: "r?\", the current model, and that `/claude-api migrate` can make the switch\":\" and the current model\""
-->
## Deprecated or Retired Models in This Project

Files in this project name these Claude API models, which are deprecated or retired:

${var_0}

The first time you read, write, or run code that calls one of these models, tell the user once, briefly, in one short note that covers all of them: each model's status and date${var_1}. Mentions only in docs, changelogs, tests, or third-party code are not worth raising. Leave model IDs already in the user's code as they are unless the user asks you to change them or to fix errors they cause; new code you write uses current models. These dates are the Claude API's; Amazon Bedrock and Vertex AI set their own schedules.
