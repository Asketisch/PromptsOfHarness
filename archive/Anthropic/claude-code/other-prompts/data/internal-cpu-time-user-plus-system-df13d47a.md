<!--
source_module: "/$bunfs/root/chunk-xv20h9sv.js"
ccVersion: "2.1.332"
-->
@internal CPU time (user plus system, all threads, without child processes) the CLI process used from the end of its previous turn to this turn's start: mostly what it costs while no turn runs. A turn ends after its last frame and its turn-end hooks. Work it left running in the background counts here, as do this turn's steps ahead of turn start, such as re-reading the tool list. To get CPU time per second, add these up over many results and divide by the sum of their process_wall_ms_between_turns, which always comes with it. Present where process_cpu_ms_turn is, from the process's second turn of any kind on (process_turn_index can still be 0), unless the previous turn was abandoned midway and so never ended.
