#!/usr/bin/env python3
import sys
sys.dont_write_bytecode=True
import runpy
import json
import hashlib
import datetime
import resource
import dis
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
freeze=json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text())
assert hashlib.sha256((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==freeze['sha256']
subject=Path(sys.argv[1]).resolve()
resource.setrlimit(resource.RLIMIT_CPU,(60,60))
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
def audit(event,args):
    if event.startswith(('socket.','http.','urllib.')): raise RuntimeError('network disabled: '+event)
sys.addaudithook(audit)
lines=Counter(); edges=Counter(); last={}; branch_cache={}
key_cache={}
def code_key(code):
    if code in key_cache: return key_cache[code]
    cols=[col for ln,endln,col,endcol in code.co_positions() if ln==code.co_firstlineno and col not in (None,0)]
    key_cache[code]=(code.co_qualname,code.co_firstlineno,min(cols) if cols else 0)
    return key_cache[code]
def trace(frame,event,arg):
    if frame.f_code.co_filename!=str(subject): return None
    code=frame.f_code; key=code_key(code)
    if event=='call':
        frame.f_trace_opcodes=True; last.pop(id(frame),None)
        if code not in branch_cache:
            ins=list(dis.get_instructions(code)); branch_cache[code]={}
            line=code.co_firstlineno
            for i,x in enumerate(ins):
                if x.starts_line is not None: line=x.starts_line
                if x.opname=='FOR_ITER' or ('JUMP' in x.opname and 'IF' in x.opname):
                    branch_cache[code][x.offset]=(x.argval,ins[i+1].offset if i+1<len(ins) else None,line,x.opname)
    elif event=='line': lines[(*key,frame.f_lineno)]+=1
    elif event=='opcode':
        prior=last.get(id(frame)); b=branch_cache[code].get(prior)
        if b:
            edge='taken' if frame.f_lasti==b[0] else ('fallthrough' if frame.f_lasti==b[1] else 'other')
            edges[(*key,prior,b[2],b[3],edge,frame.f_lasti)]+=1
        last[id(frame)]=frame.f_lasti
    elif event=='return': last.pop(id(frame),None)
    return trace
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
exit_code=0
sys.argv=[str(subject)]
sys._getframe().f_trace_opcodes=True  # Prime the available Python 3.12 tracer.
sys.settrace(trace)
try:
    runpy.run_path(str(subject),run_name='__main__')
except SystemExit as e:
    exit_code=e.code if isinstance(e.code,int) else (0 if e.code is None else 1)
    raise
finally:
    sys.settrace(None)
    result=dict(started_at=started,completed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),subject=str(subject),subject_sha256=hashlib.sha256(subject.read_bytes()).hexdigest(),native_exit=exit_code,wrapper='runpy __main__ with no-network Python audit hook and resource limits; no subject repair',lines=[dict(function=q,first_line=f,source_column=col,source_line=l,count=n) for (q,f,col,l),n in lines.items()],branches=[dict(id=f'MANUS-04-B:{q}:L{f}:C{col}:O{o}',function=q,first_line=f,source_column=col,offset=o,source_line=l,opcode=op,edge=edge,next_opcode=nxt,count=n) for (q,f,col,o,l,op,edge,nxt),n in edges.items()])
    (ROOT/'raw/native_trace.json').write_text(json.dumps(result,indent=2)+'\n')
