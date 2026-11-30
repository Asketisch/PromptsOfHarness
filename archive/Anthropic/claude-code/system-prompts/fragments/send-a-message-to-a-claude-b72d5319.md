<!--
source_module: "/$bunfs/root/chunk-8sampadn.js"
ccVersion: "2.1.332"
expressions:
  - var_0: "_ue"
  - var_1: "Eo"
  - var_2: "_ue"
  - var_3: "o"
  - var_4: "s"
-->
# Send a message to a Claude Project

The user ran /send-to-project in this session and chose the project. The command posts one message in that project as the user. The project is also told which session this is, so it can read this conversation when it needs detail.

If `${var_0}` is not in your tool list yet, load it first with `${var_1} select:${var_2}`. Then call it once, with these inputs and nothing before the call:

${var_3}

The tool’s confirmation pane shows the user the message and asks them, so do not paste the message into your reply and do not ask for a go-ahead first. If the user declines the pane, nothing was created or sent. A decline can carry what they want changed, which arrives with the rejection: write the message with that change in `proposal.summary` and call the tool again with the other inputs as they were. A bare decline means stop. Once a call has gone through, never call it again in this run.

After a call goes through, reply with the lines the tool’s result gives, as it says: one fact per line, names as the markdown links it wrote, never an id or a bare URL.
${var_4}
