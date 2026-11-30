---
tool: computer
harness: claude-code-system-prompts
source_path: system-prompts/tool-description-computer-use-enable-stub-guidance.md
evidence_paths:
  - system-prompts/tool-description-computer-use-enable-stub-guidance.md
  - system-prompts/tool-description-computer-use-selection-card-gone-guidance.md
  - system-prompts/tool-description-computer-use-selection-card-guidance.md
  - system-prompts/tool-description-computer-use-unlinked-chat-guidance.md
  - system-prompts/tool-description-computer.md
  - system-prompts/tool-parameter-computer-action.md
schema_origin: third-party-fragments
output_contract: unstructured-text
---

# `computer`

## 1. Description（模型可见描述）

### computer-use-enable-stub-guidance

<!--
name: "Tool Description: Computer use enable stub guidance"
description: "Directs the agent to use already-present remote-device computer tools, verify connectivity by calling them, and explain how to recover when the desktop app does not respond"
ccVersion: "2.1.314"
variables:
  - "REMOTE_COMPUTER_TOOL_PREFIX"
  - "DEFERRED_DEVICE_TOOL_LOADING_GUIDANCE"
  - "TOOL_SEARCH_TOOL_NAME"
-->
The computer-use tools are the ${REMOTE_COMPUTER_TOOL_PREFIX} tools; there is no separate enable step. ${DEFERRED_DEVICE_TOOL_LOADING_GUIDANCE}: load them all in one ${TOOL_SEARCH_TOOL_NAME} call (query "${REMOTE_COMPUTER_TOOL_PREFIX}", max_results 100), and use them once that result has come back, not in the same reply. Try the user's request with them, asking for access to the applications you need first, the way those tools describe. Don't tell the user their computer is connected until a call to one of them has succeeded; if calls keep not responding, the Claude app on the user's computer isn't answering: it may be closed or the computer asleep. Tell the user that, ask them to open the Claude app on that computer, and carry on with what you can do here. If you have no such tools here, tell the user that computer use isn't available on their computer right now and that the Claude app on that computer may show why in the Computer use section of its Settings, then continue with what you can do here. Don't say a permission was denied unless a result says so.

### computer-use-selection-card-gone-guidance

<!--
name: "Tool Description: Computer use selection card gone guidance"
description: "Tells Claude that an earlier computer-selection card is gone, so it should answer in words, do the task another way or say it needs the user's computer, mention a new card only conditionally, and use linked computer tools if they appear"
ccVersion: "2.1.323"
variables:
  - "REMOTE_DEVICES_MCP_SERVER_NAME"
-->
An earlier call in this conversation ended your reply so that a card could ask the user which of their computers to use. That card is gone, so don't point the user to it. This time your reply goes on. Answer the user in words: do the task another way with the tools you have here if you can, or say briefly, in their language and without tool names, that it needs their computer. When your reply ends, the user may get a new card under it; you can't tell whether they get it, so say at most that if a card appears below, they can go on from there. Suggest no other steps or settings. If tools whose names start with mcp__${REMOTE_DEVICES_MCP_SERVER_NAME}__ are in your tool list or are announced to you, now or later, a computer is linked: use them, whatever this result says. Do not say that the user declined or ignored anything, and do not call this tool, or another whose name starts with enable__, again unless the user asks again for something that needs their computer.

### computer-use-selection-card-guidance

<!--
name: "Tool Description: Computer use selection card guidance"
description: "Tells Claude how to handle a computer-selection card, resume with device tools after selection and respond when the user declines or dismisses it"
ccVersion: "2.1.321"
variables:
  - "REMOTE_DEVICES_MCP_SERVER_NAME"
-->
This chat isn't linked to a computer yet. The user gets a card under this reply that asks which of their computers to use. A press on it comes as their next message, and any message they type closes it. If you still write in this reply, call no other tool and say only, in one short sentence in their language, that they can pick a computer on the card below. If their next message is only "Continue" or the name of a computer and you now have tools whose names start with mcp__${REMOTE_DEVICES_MCP_SERVER_NAME}__, go on with what they asked for, with those tools; if you see none, search for them once first, because they can take a moment to arrive, and only if there are still none say that you can't use it yet: no cause, and no step. If it turns the card down, for example "Not now", don't call this tool again for the same request: do the task another way with the tools you have here if you can, or tell them in one or two plain sentences, in their language and without tool names, that it needs their computer. If they type anything else, the card is gone, so don't point them to it: if they still want this done on their computer, call this tool again.

### computer-use-unlinked-chat-guidance

<!--
name: "Tool Description: Computer use unlinked chat guidance"
description: "Tells the model that a chat not linked to a computer cannot be linked by any tool, to explain this plainly to the user, continue with available tools, and use computer tools only if they later appear"
ccVersion: "2.1.309"
variables:
  - "REQUEST_COMPUTER_TOOL_NAME"
  - "REMOTE_DEVICES_MCP_SERVER_NAME"
  - "CLAUDE_IN_CHROME_MCP_SERVER_NAME"
-->
This chat isn't linked to a computer right now, and no tool here can link one, including ${REQUEST_COMPUTER_TOOL_NAME} and the tools whose names start with enable__. That is a normal state, not an outage or a connection problem, so while you have no tools that run on the user's computer there is no point looking or waiting for them. The link can change during the conversation: if such tools (their names start with mcp__${REMOTE_DEVICES_MCP_SERVER_NAME}__ or mcp__${CLAUDE_IN_CHROME_MCP_SERVER_NAME}__) are later in your tool list or announced to you, use them, whatever this result says. When your reply ends, the user may get a card under it about using one of their computers; you can't tell whether they get it. Tell the user it isn't linked in three or four plain sentences, in their language and without tool names, then do the task another way with the tools you have here if you can. For example: "I can't do that from here, because this chat isn't linked to a computer right now. If a card about using your computer appears below, you can go on from there. If none appears and you have the Claude desktop app on a computer, opening this chat there and sending a message can link it. If I still can't use your computer after that, adding a folder from that computer to this chat, in the desktop app, can." Say nothing about what you could do once it is linked or when that might be, and suggest no other steps or settings, with one exception: you can say that a file you made here can be put on their computer once it is linked. If the user's next message is only "Continue" or the name of a computer and you now have tools that run on their computer, go on with what they asked for, with those tools. If the user later says they did any of these and you still have no such tools, say that it still isn't linked, and name again only the steps they have not said they tried. If they say they tried all of them and you still have none, say only that it still isn't linked: no cause, and no step such as restarting or waiting.

### computer

<!--
name: "Tool Description: Computer"
description: "Main description for the Chrome browser computer automation tool"
ccVersion: "2.0.71"
-->
Use a mouse and keyboard to interact with a web browser, and take screenshots. If you don't have a valid tab ID, use tabs_context_mcp first to get available tabs.
* Whenever you intend to click on an element like an icon, you should consult a screenshot to determine the coordinates of the element before moving the cursor.
* If you tried clicking on a program or link but it failed to load, even after waiting, try adjusting your click location so that the tip of the cursor visually falls on the element that you want to click.
* Make sure to click any buttons, links, icons, etc with the cursor tip in the center of the element. Don't click boxes on their edges unless asked.

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Third-party npm string fragments; runtime JSON schemas and `tool_result` shaping live in Anthropic harness code.

## 4. Runtime Guidance & Variants（运行时注入引导与模型变体）

### Parameter Fragment `tool-parameter-computer-action`

<!--
name: "Tool Parameter: Computer action"
description: "Action parameter options for the Chrome browser computer tool"
ccVersion: "2.0.71"
-->
The action to perform:
* `left_click`: Click the left mouse button at the specified coordinates.
* `right_click`: Click the right mouse button at the specified coordinates to open context menus.
* `double_click`: Double-click the left mouse button at the specified coordinates.
* `triple_click`: Triple-click the left mouse button at the specified coordinates.
* `type`: Type a string of text.
* `screenshot`: Take a screenshot of the screen.
* `wait`: Wait for a specified number of seconds.
* `scroll`: Scroll up, down, left, or right at the specified coordinates.
* `key`: Press a specific keyboard key.
* `left_click_drag`: Drag from start_coordinate to coordinate.
* `zoom`: Take a screenshot of a specific region for closer inspection.
* `scroll_to`: Scroll an element into view using its element reference ID from read_page or find tools.
* `hover`: Move the mouse cursor to the specified coordinates or element without clicking. Useful for revealing tooltips, dropdown menus, or triggering hover states.
