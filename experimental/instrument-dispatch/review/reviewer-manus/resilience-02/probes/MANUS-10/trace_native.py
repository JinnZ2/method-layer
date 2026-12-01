#!/usr/bin/env python3
"""Trace an unchanged local subject script; preserve native output separately."""
import json, os, pathlib, runpy, sys
sys.dont_write_bytecode=True
root=pathlib.Path(sys.argv[1]).resolve();dest=pathlib.Path(sys.argv[2]).resolve();target=pathlib.Path(sys.argv[3]).resolve();args=sys.argv[4:]
allowed=pathlib.Path(__file__).resolve().parents[1]
assert root.is_relative_to(allowed) and dest.is_relative_to(allowed) and target.is_relative_to(root)
def audit(event,args):
    if event.startswith('socket.') and event!='socket.__new__':raise RuntimeError('network denied')
sys.addaudithook(audit)
seen={};edges={};calls={};prev={}
def trace(frame,event,arg):
    p=pathlib.Path(frame.f_code.co_filename)
    try:rel=str(p.relative_to(root))
    except ValueError:return None
    if event=='call':
        k=rel+'::'+frame.f_code.co_name;calls[k]=calls.get(k,0)+1;prev[id(frame)]=None
    elif event=='line':
        seen.setdefault(rel,set()).add(frame.f_lineno);old=prev.get(id(frame))
        if old is not None:edges.setdefault(rel,set()).add((old,frame.f_lineno))
        prev[id(frame)]=frame.f_lineno
    elif event=='return':prev.pop(id(frame),None)
    return trace
sys.argv=[str(target)]+args;sys.path.insert(0,str(target.parent));sys.settrace(trace)
rc=0
try:runpy.run_path(str(target),run_name='__main__')
except SystemExit as exc:rc=exc.code if isinstance(exc.code,int) else 1
finally:
    sys.settrace(None)
    dest.write_text(json.dumps({'command_target':str(target),'argv':args,'exit':rc,'lines':{f:sorted(v) for f,v in seen.items()},'calls':calls,'edges':{f:[list(e) for e in sorted(v)] for f,v in edges.items()}},indent=2,sort_keys=True)+'\n')
raise SystemExit(rc)
