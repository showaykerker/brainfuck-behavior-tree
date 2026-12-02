# brainfuck-behavior-tree

Four years of AI progress, zero improvement in the choice of programming language.

In late 2022, an engineer on a business trip to Australia asked ChatGPT to implement a behavior tree in Brainfuck. Four years later, neither had developed better judgment.

## Build and run

Requires Node.js for generation and Python 3.10+ for execution. No third-party packages.

```sh
mkdir -p src
node tools/generate.js > src/runtime.bf
python bt.py examples/countdown.json
python visualizer.py examples/countdown.json trace.html
python -m unittest discover -s tests -v
```

Open trace.html in a browser. Generated runtime is not tracked; CI publishes it with the HTML trace and test log.

## Architecture

One fixed pure Brainfuck program dynamically loads a tree. The generator emits a scheduler, not a tree-specific compilation: each heap-indexed slot has a node kind, argument, action state, result, activation flag and continuation phase. A sweep loop activates children and resumes parents until the root returns. All traversal, decisions and state updates execute in Brainfuck. Python only validates and serializes the input, interprets the eight instructions, and decodes output. The recursive Python oracle is test-only.

Capacity: 31 nodes, five levels, binary reactive Sequence/Fallback; Condition, countdown Action, Set, Clear, Success and Failure leaves. Statuses: success (1), failure (2), running (3). Countdown state persists when skipped and restarts after success. Four persistent boolean blackboard cells can be overridden at each tick. No external callbacks, decorators, memory composites or automatic halt/reset semantics. Bounded educational interpreter, not a production robotics runtime.

Wire format: 62 bytes of heap-ordered kind/argument pairs (0 unused, 1 sequence, 2 fallback, 3 condition, 4 countdown, 5 set, 6 failure, 7 success, 8 clear); one tick-count byte (1–255); four bytes per tick (0/1 override, 2 retain). Output: one-based node ID/status pairs in completion order, zero terminator, four blackboard bytes per tick.

CI verifies deterministic generation, unit and randomized differential tests, full-depth execution and visualization. The interpreter coalesces contiguous pointer/arithmetic instructions but has no BT-specific opcodes.

MIT license.
