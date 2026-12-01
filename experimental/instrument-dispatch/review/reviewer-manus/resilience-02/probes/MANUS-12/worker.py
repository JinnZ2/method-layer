#!/usr/bin/env python3
"""Execute one frozen predeclared case in a unique local synthetic world.
Subject files remain byte-identical copies. Fault injections change external inputs/dependencies
or callable arguments, never implementation bytes. Native output is not caught/relabelled.
"""
import atexit, builtins, hashlib, importlib, io, json, os, pathlib, runpy, socket, subprocess, sys, tempfile, time
sys.dont_write_bytecode=True
BASE=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12')
case=json.loads((BASE/'EXPECTATIONS_ORIGINAL.json').read_text())['cases'][int(sys.argv[1])-1]
W=pathlib.Path(sys.argv[2]); CODE=W/'code'; ROOT=W/'input'; ROOT.mkdir(exist_ok=True)
TMP=W/'tmp'; TMP.mkdir(exist_ok=True); tempfile.tempdir=str(TMP)
T,A=case['target'],case['action']; TARGET=CODE/(T+'.py')
sys.path.insert(0,str(CODE))
# deny all Python networking; local git repositories have no network remotes.
def no_net(*a,**k): raise OSError('MANUS-12 synthetic execution: network denied')
socket.create_connection=no_net; socket.socket.connect=no_net; socket.socket.connect_ex=no_net
EVENTS=[]; COVER={}; PREV={}; FN={}; real_run=subprocess.run

def record_run(c,*a,**kw):
    start=time.monotonic(); ev={'command':list(c),'cwd':str(kw.get('cwd','')),'requested_timeout':kw.get('timeout')}
    # An external supervisor bounds duration; do not insert/repair subject timeout parameters.
    try:
        r=real_run(c,*a,**kw); ev.update(returncode=r.returncode,stdout=r.stdout.decode(errors='replace') if isinstance(r.stdout,bytes) else r.stdout,stderr=r.stderr.decode(errors='replace') if isinstance(r.stderr,bytes) else r.stderr); return r
    except BaseException as e: ev.update(exception=type(e).__name__,message=str(e)); raise
    finally: ev['elapsed_seconds']=time.monotonic()-start; EVENTS.append(ev)
subprocess.run=record_run

def dump_evidence():
    (W/'trace.json').write_text(json.dumps({'files':COVER,'functions':FN},indent=2)+'\n')
    (W/'subprocess_events.json').write_text(json.dumps(EVENTS,indent=2)+'\n')
atexit.register(dump_evidence)
ready=False; injected=False

def tracer(f,e,arg):
    global ready,injected
    file=pathlib.Path(f.f_code.co_filename)
    if file.parent!=CODE: return tracer
    key=file.name; cv=COVER.setdefault(key,{'lines':[],'arcs':[],'exceptions':[]}); fid=id(f)
    fn='%s:%s:%d' % (key,f.f_code.co_name,f.f_code.co_firstlineno)
    if e=='call': FN[fn]=FN.get(fn,0)+1; PREV[fid]=-f.f_code.co_firstlineno
    if e=='line':
        n=f.f_lineno
        if n not in cv['lines']: cv['lines'].append(n)
        arc=[PREV.get(fid,-f.f_code.co_firstlineno),n]
        if arc not in cv['arcs']: cv['arcs'].append(arc)
        PREV[fid]=n
        if A=='interrupt' and key==T+'.py' and not ready:
            ready=True; (W/'ready').write_text(str(n)); time.sleep(10)
        if T=='mutation_check' and A=='partial' and key=='mutation_check.py' and n==26 and not injected:
            injected=True; raise RuntimeError('independent interruption after first mutation result')
    if e=='exception':
        ex=[f.f_lineno,arg[0].__name__,str(arg[1])]
        if ex not in cv['exceptions']: cv['exceptions'].append(ex)
    if e=='return':
        arc=[PREV.pop(fid,-f.f_code.co_firstlineno),-f.f_code.co_firstlineno]
        if arc not in cv['arcs']: cv['arcs'].append(arc)
    return tracer

# Independent fixture helpers; all setup commands are retained separately from target calls.
def put(p,x):
    p=pathlib.Path(p); p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(x if isinstance(x,bytes) else x.encode())
def jd(p,x): put(p,json.dumps(x,sort_keys=True))
def git(*a,cwd=ROOT):
    r=record_run(['git','-C',str(cwd),*a],capture_output=True,text=True,timeout=5)
    if r.returncode: raise RuntimeError('fixture setup failed: '+r.stderr)
    return r.stdout.strip()
def init_repo(root=ROOT):
    git('init','-q',cwd=root); git('config','user.email','manus12@example.invalid',cwd=root); git('config','user.name','MANUS-12 synthetic',cwd=root)
def commit(root=ROOT):
    git('add','-A',cwd=root); git('commit','-qm','independent fixture',cwd=root); return git('rev-parse','HEAD',cwd=root)

entry={'minimum_acquisition_set':['e.txt'],'expected_checksums_at_draft':{'e.txt':hashlib.sha256(b'one\n').hexdigest()},'manifests':{}}
if T=='check_entry':
    put(ROOT/'e.txt','one\n'); jd(ROOT/'experimental/instrument-dispatch/ai_entry.json',entry)
    p=ROOT/'experimental/instrument-dispatch/ai_entry.json'
    if A=='malformed': put(p,'{broken')
    if A=='missing_fields': jd(p,{})
    if A=='empty': jd(p,{'minimum_acquisition_set':[],'expected_checksums_at_draft':{},'manifests':{}})
    if A in ['invalid_reference','nonzero']: jd(p,dict(entry,minimum_acquisition_set=['absent']))
    if A=='partial': jd(p,dict(entry,expected_checksums_at_draft={'e.txt':entry['expected_checksums_at_draft']['e.txt'],'zdir': '0'*64})); (ROOT/'zdir').mkdir()
    if A=='unexpected_exception': jd(p,dict(entry,minimum_acquisition_set=[17]))
if T=='deps':
    graph={'nodes':{'A':{'type':'ANCHOR','requires':['O']},'O':{'type':'OBSERVATION'}}}
    if A=='malformed': put(ROOT/'g.json','{broken')
    else:
        if A=='missing_fields': graph={}
        if A=='empty': graph={'nodes':{}}
        if A=='invalid_reference': graph={'nodes':{'A':{'type':'ANCHOR','requires':[{}]}}}
        if A=='missing_node': graph={'nodes':{'A':{'type':'ANCHOR','requires':['absent']}}}
        if A=='partial': graph={'nodes':{'A':{'type':'ANCHOR','requires':['O']},'O':{'type':'OBSERVATION'},'Z':{'type':'ANCHOR','requires':[{}]}}}
        if A=='unexpected_exception': graph={'nodes':{'A':{'type':'ANCHOR','requires':None}}}
        if A=='nonzero': graph={'nodes':{'A':{'type':'ANCHOR','requires':['A']}}}
        jd(ROOT/'g.json',graph)
PIN=None
if T=='provenance':
    init_repo(); put(ROOT/'e.txt','one\n'); PIN=commit(); put(ROOT/'copies/e.txt','one\n'); jd(ROOT/'MANIFEST.json',{'files':{'e.txt':hashlib.sha256(b'one\n').hexdigest()}})
    p=ROOT/'MANIFEST.json'
    if A=='malformed': put(p,'{broken')
    if A=='missing_fields': jd(p,{})
    if A=='empty': jd(p,{'files':{}})
    if A=='invalid_reference': jd(p,{'files':[]})
    if A=='unexpected_exception': jd(p,[])
    if A=='partial': put(ROOT/'copies/a.txt','first\n'); jd(p,{'files':{'a.txt':hashlib.sha256(b'first\n').hexdigest(),'e.txt':entry['expected_checksums_at_draft']['e.txt']}})
    if A=='no_manifest': p.unlink()
    if A=='missing_copy': (ROOT/'copies/e.txt').unlink()
    if A in ['wrong_pin','nonzero']: PIN='f'*40
if T=='pr50_probes':
    init_repo(); D=ROOT/'experimental/instrument-dispatch'; FILE=D/'anchors/9bdf54c/files/experimental/instrument-dispatch/dispatcher.py.anchor'; put(FILE,'# independent synthetic dispatcher fixture\n')
    jd(D/'anchors/9bdf54c/MANIFEST.json',{'files':{'experimental/instrument-dispatch/dispatcher.py':hashlib.sha256(FILE.read_bytes()).hexdigest()}})
    # Dependency stub, not a frozen implementation repair. Exits are independent input stimuli.
    stub='import sys\nprint("baseline source: SYNTHETIC_DEPENDENCY_STUB")\nprint("cases: synthetic; NOT A REAL BASELINE CHECK")\n'
    if A=='nonzero': stub+='sys.exit(23)\n'
    if A=='partial': stub+='print("unfiltered diagnostic ignored by bc")\nprint("BASELINE_UNRESOLVED: deliberately partial")\nsys.exit(3)\n'
    if A=='unexpected_exception': stub+='raise RuntimeError("independent child exception")\n'
    if A=='subprocess_partial': stub='print("baseline source: SYNTHETIC truncated")\n'
    put(D/'baseline_check.py',stub)
    if A=='malformed': put(D/'anchors/9bdf54c/MANIFEST.json','{bad')
    if A=='missing_fields': jd(D/'anchors/9bdf54c/MANIFEST.json',{})
    if A=='empty': jd(D/'anchors/9bdf54c/MANIFEST.json',{'files':{}})
    commit()
    if A=='invalid_reference': ROOT=ROOT/'does-not-exist'
if T=='resilience_tests':
    jd(CODE/'fixtures/ar_expected.json',{'M12-independent':{'required_field':True}})
    jd(CODE/'fixtures/ar_expected_corrections.json',{'corrections':[]})
    if A=='malformed': put(CODE/'fixtures/ar_expected.json','{bad')
    if A=='missing_fields': jd(CODE/'fixtures/ar_expected.json',{'AR-12':None})
    if A in ['empty','empty_compare']: jd(CODE/'fixtures/ar_expected.json',{})
    if A=='native_control': jd(CODE/'fixtures/ar_expected.json',{'H-1':{'comparator_flags_wrong_expectation':True},'H-2':{'anchors_py_rc':0}})

# Missing dependencies: actual linked local module removal; artificial stdlib import refusal where no local dependency exists.
if A=='missing_dependency':
    if T in ['mutation_check','pr50_probes','resilience_tests']:
        (CODE/'provenance.py').unlink()
    else:
        name={'anchors':'itertools','reconstruct':'itertools','check_entry':'json','deps':'json','provenance':'subprocess'}[T]
        orig_import=builtins.__import__
        def imp(n,*a,**k):
            if n==name: raise ModuleNotFoundError('independent fixture: interpreter component '+name+' unavailable')
            return orig_import(n,*a,**k)
        builtins.__import__=imp
# Subprocess faults only affect Git, except PR50 timeout/partial baseline where explicitly stated.
if A in ['subprocess_oserror','subprocess_timeout','subprocess_rc128'] or (A=='nonzero' and T in ['mutation_check','resilience_tests']):
    def fault(c,*args,**kw):
        if c[0]=='git':
            ev={'command':list(c),'injection':A,'requested_timeout':kw.get('timeout')}; EVENTS.append(ev)
            if A=='subprocess_oserror': raise FileNotFoundError('independent fixture: git executable missing')
            if A=='subprocess_timeout': raise subprocess.TimeoutExpired(c,0.05,output='partial child stdout',stderr='independent timeout')
            return subprocess.CompletedProcess(c,128,'','independent git failure\n')
        return record_run(c,*args,**kw)
    subprocess.run=fault
if A=='subprocess_partial' and T in ['provenance','mutation_check','resilience_tests']:
    def truncated(c,*args,**kw):
        if c[0]=='git' and ('rev-parse' in c or 'show' in c):
            EVENTS.append({'command':list(c),'injection':'successful truncated stdout','returncode':0,'stdout':'{'})
            return subprocess.CompletedProcess(c,0,'{','')
        return record_run(c,*args,**kw)
    subprocess.run=truncated
# Read fault after first successful input in provenance; directory would be excluded by isfile so inject PermissionError.
if T=='provenance' and A=='partial':
    orig_open=builtins.open
    def denied(p,*a,**k):
        if str(p)==str(ROOT/'copies/e.txt'): raise PermissionError('independent fixture: second evidence file inaccessible')
        return orig_open(p,*a,**k)
    builtins.open=denied
if T=='mutation_check' and A in ['malformed','missing_fields','empty','invalid_reference','unexpected_exception']:
    orig_open=builtins.open
    def bad_manifest(p,mode='r',*a,**k):
        if str(p).endswith('MANIFEST.json') and mode=='r':
            payload={'malformed':'{bad','missing_fields':'{}','empty':'','invalid_reference':'{"files": []}','unexpected_exception':'[]'}[A]
            return io.StringIO(payload)
        return orig_open(p,mode,*a,**k)
    builtins.open=bad_manifest

# Fixtures are complete; trace only subject execution, not fixture setup.
sys.settrace(tracer)
if T in ['anchors','reconstruct'] and A not in ['native_control','no_args','missing_dependency','interrupt']:
    mod=importlib.import_module(T)
    def boom(s): raise RuntimeError('independent predicate failure')
    if T=='anchors':
        if A=='api_control': result=mod.rule({'q':(0,1)},[],lambda s:s['q']==1,lambda s:s['q']==0)
        elif A=='empty': result=mod.rule({'q':()},[],lambda s:True,lambda s:False)
        elif A=='invalid_reference': result=mod.rule({'q':(0,1)},[],lambda s:s['absent'],lambda s:True)
        elif A=='partial':
            def values():
                yield 0
                raise RuntimeError('independent domain iterator interrupted after first state')
            result=list(mod.worlds({'q':values()},[]))
        elif A=='nonzero':
            # source-byte-preserving in-memory fixture mismatch, not implementation repair
            mod.ANCHORS[0]['fixtures'][0]=('independent wrong expectation',lambda s:True,lambda s:True,'UNSOUND')
            b=mod.run(); print('independent mismatches',b); sys.exit(1 if b else 0)
        else: result=mod.rule({'q':(0,1)},[],lambda s:True,boom)
    else:
        if A=='api_control': result=mod.reconstruct({'q':(0,1)},[('one',['q'],lambda s:s['q']==1)])
        elif A=='empty': result=mod.reconstruct({},[])
        elif A=='invalid_reference': result=mod.reconstruct({'q':(0,1)},[('absent',['absent'],lambda s:True)])
        elif A=='partial':
            def pred(s):
                if s['q']==1: raise RuntimeError('independent predicate interrupted after first admissible state')
                return True
            result=mod.reconstruct({'q':(0,1)},[('partial',['q'],pred)])
        else: result=mod.reconstruct({'q':(0,1)},[('boom',['q'],boom)])
    print(json.dumps(result,sort_keys=True))
elif T=='resilience_tests' and A in ['invalid_reference','partial','unexpected_exception','compare_partial','empty_history']:
    mod=importlib.import_module(T)
    if A=='compare_partial':
        b,lines=mod.compare('independent',{'x':1,'y':2},{'x':1}); print(json.dumps({'bad':b,'lines':lines}))
    else:
        w,p=mod.build(history_state={} if A=='empty_history' else None)
        if A=='empty_history': print((pathlib.Path(w)/'evidence/state.json').read_text())
        else:
            path=pathlib.Path(w)/'anchors/anchor_set.json'
            if A=='invalid_reference': jd(path,[{'id':'U','kind':'sum_eq','vars':['absent'],'value':1}])
            if A=='unexpected_exception': jd(path,[{'id':'U','kind':'unknown','vars':['x']}])
            if A=='partial':
                # Commit malformed history after valid evidence/anchors; use new independent pin.
                put(pathlib.Path(w)/'evidence/state.json','{bad'); p=commit(pathlib.Path(w))
            print(json.dumps(mod.investigate(w,p),sort_keys=True))
else:
    argv=[str(TARGET)]
    if A!='no_args':
        if T=='check_entry': argv+=[str(ROOT)]
        if T=='deps': argv+=[str(ROOT/'g.json')]
        if T=='provenance': argv+=['--repo',str(ROOT),'--files-root',str(ROOT/'copies'),'--manifest','MANIFEST.json','--pin',PIN]
        if T=='pr50_probes': argv+=[str(ROOT)]
    sys.argv=argv
    runpy.run_path(str(TARGET),run_name='__main__')
