def reference(tree,ticks):
    state, frames = {}, []
    for bb in ticks:
        bb=list(bb)
        trace=[]
        def visit(node,i):
            k=node["kind"]; a=node.get("arg",0)
            if k in ("sequence","fallback"):
                l,r=node["children"]
                s=visit(l,2*i+1)
                if s==(1 if k=="sequence" else 2): s=visit(r,2*i+2)
            elif k=="condition": s=1 if bb[a] else 2
            elif k=="action":
                state[i]=(state.get(i) or a)-1
                s=3 if state[i] else 1
            elif k=="set": bb[a]=1; s=1
            else: s=1 if k=="success" else 2
            trace.append((i,s))
            return s
        visit(tree,0)
        frames.append({"trace":trace,"blackboard":bb})
    return frames
