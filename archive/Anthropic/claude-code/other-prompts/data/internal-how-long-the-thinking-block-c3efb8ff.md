<!--
source_module: "/$bunfs/root/chunk-xv20h9sv.js"
ccVersion: "2.1.332"
-->
@internal How long the thinking block in this frame took to stream, in whole milliseconds (at least 1): from its content_block_start to its content_block_stop, or to the interrupt that cut it, so the wait for the response's first token is not counted. For display only. Sent only on a frame whose one content block is a thinking block that was streamed. Older CLI versions never send it, and a CLI that rebuilt its history from SDK frames does not send it when it replays that history, so be ready to show the block without a duration. Wrapper-level sibling — never inside `message.content` — so it is not replayed to the model.
