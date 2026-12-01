#!/usr/bin/env python3
"""One isolated subject call. No original expectations/history/vault read during reconstruction."""
import sys
sys.dont_write_bytecode = True
import collections, hashlib, importlib.util, json, os, pathlib, resource, socket, subprocess, time
MODE, ACTIVE, PIN, LABEL = sys.argv[1:5]
ACTIVE = pathlib.Path(ACTIVE).resolve()
ROOT = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-11').resolve()
os.chdir(ACTIVE)
resource.setrlimit(resource.RLIMIT_CPU, (10, 10))
resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
resource.setrlimit(resource.RLIMIT_FSIZE, (16*1024**2, 16*1024**2))
def deny_socket(*a, **k): raise PermissionError('MANUS-11 synthetic test: network denied')
socket.socket = deny_socket
socket.create_connection = deny_socket
socket.getaddrinfo = deny_socket
audit_events = collections.Counter()
def audit(event, args):
    if event.startswith('socket.'):
        raise PermissionError('MANUS-11 synthetic test: socket audit denied')
    if event == 'open':
        path = args[0]
        if isinstance(path, (str, bytes, os.PathLike)):
            p = pathlib.Path(os.fsdecode(path)).absolute()
            # No reading of the containing workspace, histories or expectations outside active.
            if p.is_relative_to(ROOT) and not p.is_relative_to(ACTIVE):
                raise PermissionError('MANUS-11 worker outside-active access denied: '+str(p))
    if event == 'subprocess.Popen':
        executable, args_, cwd, env = args
        if pathlib.Path(str(executable)).name != 'git' or args_[1:3] != ['-C', str(ACTIVE)]:
            raise PermissionError('Only local git -C active allowed in worker')
    if event.startswith(('open','subprocess','socket')): audit_events[event] += 1
sys.addaudithook(audit)
# Imports here are the first subject execution in this process, always after frozen expectations.
modname = 'provenance' if MODE == 'provenance' else 'reconstruct'
subject = ACTIVE/'modules'/(modname+'.py')
spec = importlib.util.spec_from_file_location('manus11_subject_'+modname, subject)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
lines = collections.Counter()
arcs = collections.Counter()
frames = {}
functions = collections.Counter()
def tracer(frame, event, arg):
    if frame.f_code.co_filename != str(subject): return tracer
    fid = id(frame)
    name = frame.f_code.co_name
    if event == 'call':
        frames[fid] = -frame.f_code.co_firstlineno
        functions[name] += 1
    elif event == 'line':
        line = frame.f_lineno
        lines[line] += 1
        previous = frames.get(fid)
        if previous is not None: arcs[(name,previous,line)] += 1
        frames[fid] = line
    elif event == 'return':
        if fid in frames:
            arcs[(name,frames[fid],-frame.f_code.co_firstlineno)] += 1
            frames.pop(fid,None)
    return tracer
predicate_calls = []
def evaluate(r,s):
    if r['op']=='eq': out = s[r['vars'][0]] == r['value']
    elif r['op']=='sum': out = sum(s[v] for v in r['vars']) == r['value']
    elif r['op']=='diff': out = s[r['vars'][0]]-s[r['vars'][1]] == r['value']
    elif r['op']=='member': out = s[r['vars'][0]] in r['value']
    else: raise ValueError(r['op'])
    predicate_calls.append({'constraint':r['name'],'state':dict(s),'result':out})
    return out
case = json.loads((ACTIVE/'spec.json').read_text())
started = time.time()
sys.settrace(tracer)
try:
    if MODE in ('reconstruct','discriminate'):
        rules = case['rules'] if MODE == 'reconstruct' else case['investigate_rules']
        constraints = [(r['name'],r['vars'],lambda s,r=r:evaluate(r,s)) for r in rules]
        result = module.reconstruct(case['domains'],constraints)
    elif MODE == 'closure':
        reconstruction = json.loads((ACTIVE/'pre_return_reconstruction.json').read_text())
        history = json.loads((ACTIVE/'returned_history.json').read_text()) if (ACTIVE/'returned_history.json').is_file() else None
        result = module.closure(reconstruction,history)
    elif MODE == 'provenance':
        result = module.assess(str(ACTIVE),str(ACTIVE),'MANIFEST.json',PIN)
    else: raise ValueError(MODE)
finally:
    sys.settrace(None)
trace = {'mode':MODE,'label':LABEL,'source_sha256':hashlib.sha256(subject.read_bytes()).hexdigest(),'source_path':str(subject),'functions':dict(functions),'executed_lines':dict(sorted(lines.items())),'arcs':[{'function':fn,'from':a,'to':b,'count':count} for (fn,a,b),count in sorted(arcs.items())],'predicate_calls':predicate_calls,'audit_event_counts':dict(audit_events),'network_controls':'Python sockets denied; only local git -C active subprocess allowed, no Git remotes, no global Git configuration','read_isolation':'Worker audit denies workspace file opens outside active, including vault and expectations. This is process-level Python isolation, not OS/container isolation. Git reads only local active objects.','resource_limits':{'cpu_seconds':10,'address_space_bytes':1024**3,'file_size_bytes':16*1024**2},'elapsed_seconds':time.time()-started}
with (ACTIVE/(LABEL+'.trace.json')).open('x') as f: json.dump(trace,f,indent=2,sort_keys=True); f.write('\n')
print(json.dumps(result,indent=2,sort_keys=True))
