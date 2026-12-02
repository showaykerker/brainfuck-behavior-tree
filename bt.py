"""Generic byte-cell Brainfuck interpreter and BT wire format."""
from pathlib import Path
import json
import sys

RUNTIME = Path(__file__).parent / "src" / "runtime.bf"
KINDS = {"sequence": 1, "fallback": 2, "condition": 3, "action": 4, "set": 5, "failure": 6, "success": 7, "clear": 8}

from functools import lru_cache
from itertools import groupby

@lru_cache(maxsize=2)
def compile_bf(code):
    ops, stack = [], []
    for c, group in groupby(c for c in code if c in '><+-.,[]'):
        count = sum(1 for _ in group)
        if c in '><+-':
            ops.append((c,count))
            continue
        for _ in range(count):
            i = len(ops)
            ops.append((c,0))
            if c == '[': stack.append(i)
            elif c == ']':
                if not stack: raise ValueError("unbalanced brackets")
                j = stack.pop()
                ops[i],ops[j] = (c,j),('[',i)
    if stack: raise ValueError("unbalanced brackets")
    return tuple(ops)

def run(code, data, limit=30_000_000):
    ops = compile_bf(code)
    tape = bytearray(30000)
    p = ip = steps = 0
    src = iter(data)
    out = bytearray()
    while ip < len(ops):
        steps += 1
        if steps > limit: raise RuntimeError("operation budget exhausted")
        c,v = ops[ip]
        if c == '>': p += v
        elif c == '<': p -= v
        elif c == '+': tape[p] = (tape[p]+v)%256
        elif c == '-': tape[p] = (tape[p]-v)%256
        elif c == ',': tape[p] = next(src,0)
        elif c == '.': out.append(tape[p])
        elif c == '[' and not tape[p]: ip = v
        elif c == ']' and tape[p]: ip = v
        if not 0 <= p < len(tape): raise RuntimeError("tape bounds")
        ip += 1
    return bytes(out)

def encode(tree, ticks):
    slots = [(0,0)]*31
    def visit(node, i):
        if i >= 31: raise ValueError("maximum tree depth is 5")
        kind = KINDS[node["kind"]]
        arg = node.get("arg", 0)
        children = node.get("children", [])
        if kind in (1,2):
            if len(children) != 2: raise ValueError("binary composites required")
        elif children: raise ValueError("leaf cannot have children")
        if not isinstance(arg,int) or not 0 <= arg <= 255: raise ValueError("byte argument required")
        if kind in (3,5,8) and arg >= 4: raise ValueError("blackboard index")
        if kind == 4 and arg == 0: raise ValueError("positive action duration required")
        slots[i] = kind,arg
        for j, child in enumerate(children): visit(child,2*i+1+j)
    visit(tree,0)
    if not 1 <= len(ticks) <= 255 or any(len(t)!=4 or any(v not in (0,1,2) for v in t) for t in ticks):
        raise ValueError("1..255 ticks, each four bytes (0/1 override, 2 retain)")
    return bytes([v for slot in slots for v in slot]+[len(ticks)]+[v for t in ticks for v in t])

def decode(raw):
    result=[]
    i=0
    while i<len(raw):
        trace=[]
        while raw[i]:
            trace.append((raw[i]-1,raw[i+1]))
            i+=2
        i+=1
        result.append({"trace":trace,"blackboard":list(raw[i:i+4])})
        i+=4
    return result

@lru_cache(maxsize=1)
def runtime_code():
    return RUNTIME.read_text()

def execute(tree,ticks):
    return decode(run(runtime_code(),encode(tree,ticks)))

if __name__ == "__main__":
    doc=json.loads(Path(sys.argv[1]).read_text())
    print(json.dumps(execute(doc["tree"],doc["ticks"]),indent=2))
