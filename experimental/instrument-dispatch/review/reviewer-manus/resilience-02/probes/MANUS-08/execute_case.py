#!/usr/bin/env python3
"""Standard-library-only execution adapter; all runtime writes confined to MANUS-08."""
import sys
sys.dont_write_bytecode = True
import os, json, pathlib, runpy, subprocess, hashlib, traceback, itertools
COPY = pathlib.Path(sys.argv[1]).resolve()
MODE = sys.argv[2]
RAW = pathlib.Path(sys.argv[3]).resolve()
BASE = pathlib.Path(__file__).resolve().parents[1]
assert COPY.is_relative_to(BASE / 'scratch') and RAW.is_relative_to(BASE / 'raw')
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
os.environ['TMPDIR'] = str(COPY / 'tmp')
(COPY / 'tmp').mkdir(exist_ok=True)
os.environ['GIT_CONFIG_GLOBAL'] = '/dev/null'
os.environ['GIT_CONFIG_NOSYSTEM'] = '1'
sys.path.insert(0, str(COPY))
# Deny Python network primitives. No synthetic code requests network; git operations are allowlisted.
def audit(event, args):
    if event in ('socket.connect', 'socket.connect_ex', 'socket.getaddrinfo', 'socket.bind'):
        raise PermissionError('MANUS-08 synthetic tests deny network')
sys.addaudithook(audit)
real_run = subprocess.run
commands = []
def logged_run(argv, *args, **kw):
    cmd = list(argv)
    exe = pathlib.Path(str(cmd[0])).name
    if exe not in ('git', 'python3', 'python3.12'):
        raise PermissionError('nonallowlisted subprocess: ' + str(cmd))
    if exe == 'git':
        if any(x in cmd for x in ('fetch', 'push', 'ls-remote', 'pull')):
            raise PermissionError('network git forbidden')
        if 'clone' in cmd:
            # Native clone argv has source and destination as its final arguments.
            if not pathlib.Path(str(cmd[-2])).is_dir():
                raise PermissionError('clone source must be existing local directory')
    rec = {'argv': [str(a) for a in cmd], 'cwd': str(kw.get('cwd', os.getcwd()))}
    try:
        r = real_run(argv, *args, **kw)
        rec.update(exit=r.returncode,
                   stdout=r.stdout.decode(errors='replace') if isinstance(r.stdout, bytes) else r.stdout,
                   stderr=r.stderr.decode(errors='replace') if isinstance(r.stderr, bytes) else r.stderr)
        return r
    except Exception as e:
        rec['exception'] = repr(e)
        raise
    finally:
        commands.append(rec)
subprocess.run = logged_run
lines, arcs, calls, last = {}, {}, {}, {}
def trace(frame, event, arg):
    filename = frame.f_code.co_filename
    prefix = str(COPY) + os.sep
    if not filename.startswith(prefix): return trace
    rel = filename[len(prefix):]
    if not rel.endswith('.py') or rel.startswith('tmp/') or rel.startswith('pr50-world/'):
        return trace
    key = id(frame)
    if event == 'call':
        calls.setdefault(rel, set()).add((frame.f_code.co_name, frame.f_code.co_firstlineno))
        last.pop(key, None)
    elif event == 'line':
        n = frame.f_lineno
        lines.setdefault(rel, set()).add(n)
        if key in last: arcs.setdefault(rel, set()).add((last[key], n))
        last[key] = n
    elif event == 'return': last.pop(key, None)
    return trace
sys.settrace(trace)

def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value)

def independent():
    import provenance as P, deps as D, reconstruct as R, resilience_tests as T
    from independent_world import build_world
    expected = json.loads((BASE / 'EXPECTATIONS_ORIGINAL.json').read_text())['independent_direct_cases']
    observations, comparisons = {}, []
    def fields(name, obs):
        observations[name] = obs
        for k,v in expected[name].items():
            actual = bool(obs.get('cycle')) if k == 'cycle_nonempty' else obs.get(k)
            comparisons.append({'case':name, 'field':k, 'expected':v, 'actual':actual, 'match':actual == v})
    w,p = build_world()
    f = pathlib.Path(w) / 'anchors' / p[:7] / 'files/evidence/e1.txt.anchor'
    mp = pathlib.Path(w) / 'anchors' / p[:7] / 'MANIFEST.json'
    f.write_bytes(b'alpha (edited)\n'); m = json.loads(mp.read_text()); m['files']['evidence/e1.txt'] = hashlib.sha256(f.read_bytes()).hexdigest(); mp.write_text(json.dumps(m))
    fields('tamper', P.assess(w, str(f.parents[1]), str(mp.relative_to(w)), pin=p, suffix='.anchor'))
    # A second world with a distinct external commit; archive remains at H0 while caller pins changed bytes.
    w,p = build_world()
    evidence = pathlib.Path(w) / 'evidence/e1.txt'; evidence.write_bytes(b'gamma\n')
    T.g(w, 'add', '-A'); T.g(w, 'commit', '-q', '-m', 'H2 distinct external bytes')
    wrong = T.g(w,'rev-parse','HEAD')[1]
    root = pathlib.Path(w) / 'anchors' / p[:7]
    fields('external_wrong_pin', P.assess(w,str(root/'files'),str((root/'MANIFEST.json').relative_to(w)),pin=wrong,suffix='.anchor'))
    w,p = build_world(); root = pathlib.Path(w)/'anchors'/p[:7]
    (root/'files/evidence/e1.txt.anchor').unlink()
    fields('missing_copy', P.assess(w,str(root/'files'),str((root/'MANIFEST.json').relative_to(w)),pin=p,suffix='.anchor'))
    cyc={'nodes':{'A':{'type':'ANCHOR','requires':['B']},'B':{'type':'DERIVATION','requires':['A','O']},'O':{'type':'OBSERVATION'}}}
    fields('cycle',D.trace(cyc,'A'))
    sh={'nodes':{'A':{'type':'ANCHOR','support_paths':[['P1'],['P2']]},'P1':{'type':'DERIVATION','requires':['Q']},'P2':{'type':'DERIVATION','requires':['Q']},'Q':{'type':'ASSUMPTION'}}}
    fields('shared',D.trace(sh,'A')); fields('unresolved',D.trace(sh,'A'))
    # Reference enumerator is independent of reconstruct and of resilience constraint conversion.
    refs=[dict(x=x,y=y,z=z) for x,y,z in itertools.product(range(3),repeat=3) if x+y==2 and y>=1 and z==x]
    assert refs == expected['reconstruct']['admissible']
    constraints=[('sum',['x','y'],lambda s:s['x']+s['y']==2),('bound',['y'],lambda s:s['y']>=1),('identity',['z','x'],lambda s:s['z']==s['x'])]
    fields('reconstruct',R.reconstruct({'x':range(3),'y':range(3),'z':range(3)},constraints))
    b,l=T.compare('independent_wrong',{'historical_continuity':'CONTRADICTED'},{'historical_continuity':'ESTABLISHED'})
    fields('wrong_comparison',{'mismatch_count':b,'lines':l})
    b,l=T.compare('independent_omitted',{'unresolved_region':['z']},{'unresolved_region':[]})
    fields('omitted_comparison',{'mismatch_count':b,'lines':l})
    result={'observations':observations,'comparisons':comparisons,'mismatch_count':sum(not c['match'] for c in comparisons),'reference_full_states':refs}
    (RAW.with_suffix('.result.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return 1 if result['mismatch_count'] else 0

exit_code = 0
try:
    if MODE == 'independent': exit_code = independent()
    elif MODE in ('resilience','mutation'):
        script='resilience_tests.py' if MODE=='resilience' else 'mutation_check.py'
        sys.argv=[str(COPY/script)]
        runpy.run_path(str(COPY/script),run_name='__main__')
    elif MODE == 'pr50':
        sys.argv=[str(COPY/'pr50_probes.py'),str(COPY/'pr50-world')]
        runpy.run_path(str(COPY/'pr50_probes.py'),run_name='__main__')
    else: raise ValueError(MODE)
except SystemExit as e:
    exit_code = e.code if isinstance(e.code,int) else (0 if e.code is None else 1)
except BaseException:
    traceback.print_exc(); exit_code = 70
finally:
    sys.settrace(None)
    (RAW.with_suffix('.commands.json')).write_text(json.dumps(commands,indent=2)+'\n')
    ev={'lines':{p:sorted(v) for p,v in lines.items()},'line_arcs':{p:sorted(v) for p,v in arcs.items()},'calls':{p:sorted(v) for p,v in calls.items()},'note':'Actual line-to-line arcs; not a claim of all semantic branches or correctness. Native mutations alter source line maps.'}
    (RAW.with_suffix('.trace.json')).write_text(json.dumps(ev,indent=2)+'\n')
sys.exit(exit_code)
