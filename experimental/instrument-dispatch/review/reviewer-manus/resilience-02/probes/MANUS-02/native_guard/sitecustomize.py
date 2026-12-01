"""MANUS-02 direct CLI guard, injected solely through investigator PYTHONPATH.
No subject mutation, no output transformation, no tracer. Stdlib only.
"""
import atexit
import json
import os
import pathlib
import resource
import sys
sys.dont_write_bytecode=True
resource.setrlimit(resource.RLIMIT_CPU,(15,15))
resource.setrlimit(resource.RLIMIT_AS,(512*1024*1024,512*1024*1024))
resource.setrlimit(resource.RLIMIT_FSIZE,(32*1024*1024,32*1024*1024))
events=[]
def audit(event,args):
    if event.startswith('socket.') or event.startswith('urllib.'):
        events.append({'event':event,'denied':True})
        raise RuntimeError('MANUS-02 no-network native guard')
    if event=='subprocess.Popen':
        argv=args[1]
        allowed=isinstance(argv,(list,tuple)) and len(argv)>=5 and argv[0]=='git' and argv[1]=='-C' and argv[3] in ('cat-file','rev-parse','ls-tree')
        events.append({'event':event,'argv':list(argv),'allowed_local_git':allowed})
        if not allowed:raise RuntimeError('MANUS-02 local object-read commands only')
sys.addaudithook(audit)
@atexit.register
def save_audit():
    p=os.environ.get('MANUS02_NATIVE_AUDIT_PATH')
    if p:pathlib.Path(p).write_text(json.dumps({'guard_loaded':True,'network_denial':'Python socket/urllib and non-object Git subprocess audit; not an OS namespace','events':events},indent=2)+'\n')
