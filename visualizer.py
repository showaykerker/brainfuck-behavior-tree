"""Self-contained HTML visualizer; no dependencies or runtime decisions."""
import json
import html
import sys
from pathlib import Path
from bt import execute

def render(tree, frames):
    names={1:"SUCCESS",2:"FAILURE",3:"RUNNING"}
    colors={1:"#b8e6c1",2:"#fac4c4",3:"#ffe4a3"}
    def draw(node,i,states):
        status=states.get(i)
        label=html.escape(node["kind"] + (" "+str(node["arg"]) if "arg" in node else ""))
        body=f'<span style="background:{colors.get(status,"#eee")}">{i}: {label} — {names.get(status,"NOT TICKED")}</span>'
        children=node.get("children",[])
        if children: body += "<ul>"+"".join(draw(c,2*i+1+j,states) for j,c in enumerate(children))+"</ul>"
        return "<li>"+body+"</li>"
    sections=[]
    for i,frame in enumerate(frames):
        trace=frame["trace"]
        order=" → ".join(f"{n}:{names[s]}" for n,s in trace)
        sections.append(f'<details {"open" if i==0 else ""}><summary>Tick {i+1}: {names[trace[-1][1]]}</summary><ul>{draw(tree,0,dict(trace))}</ul><p>Completion order: {order}</p><p>Blackboard: {frame["blackboard"]}</p></details>')
    return '<!doctype html><meta charset="utf-8"><title>Brainfuck BT trace</title><style>body{font:16px system-ui;max-width:900px;margin:40px auto;padding:20px}li{margin:12px 0}span{padding:5px 9px;border-radius:5px}details{border:1px solid #ccc;padding:16px;margin:12px 0}summary{cursor:pointer;font-weight:bold}</style><h1>Brainfuck Behavior Tree</h1><p>Actual Brainfuck runtime trace</p>'+''.join(sections)

if __name__=="__main__":
    doc=json.loads(Path(sys.argv[1]).read_text())
    Path(sys.argv[2] if len(sys.argv)>2 else "trace.html").write_text(render(doc["tree"],execute(doc["tree"],doc["ticks"])),encoding="utf-8")
