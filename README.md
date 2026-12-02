# brainfuck-behavior-tree

Four years of AI progress, zero improvement in the choice of programming language.

A request from late 2022, finally revisited in 2026: implement a behavior tree in Brainfuck.

## Run

```sh
python bt.py examples/countdown.json
python visualizer.py examples/countdown.json trace.html
python -m unittest discover -s tests
```

Open trace.html in a browser. The visualizer displays the actual Brainfuck output, not a simulated Python tree.

## Runtime

The checked-in src/runtime.bf uses only the eight Brainfuck instructions. tools/generate.js generates the same fixed runtime independently of any input tree. Python only serializes input, interprets Brainfuck and decodes output.

This first implementation is bounded: seven heap-indexed slots, maximum depth three, binary Sequence and Fallback, boolean Condition, countdown Action, Set, Success and Failure leaves. Reactive composites restart from the first child on every tick; countdown state persists even when a leaf is skipped and resets after success. The four boolean blackboard cells are supplied afresh at each tick and may be modified within that tick. No arbitrary action callbacks, memory composites or automatic halt/reset semantics yet.

Input: fourteen bytes of node kind and argument pairs in heap order, one tick-count byte, then four blackboard bytes per tick. Node kinds: 0 unused, 1 sequence, 2 fallback, 3 condition, 4 countdown action, 5 set, 6 failure, 7 success. Status: 1 success, 2 failure, 3 running. Output for each tick: pairs of one-based node ID and status in completion order, zero delimiter, then four blackboard bytes.

Regenerate: node tools/generate.js > src/runtime.bf

MIT license.
