#!/usr/bin/env python3
import builtins,hashlib,io,json,os,pathlib,runpy,subprocess,sys,time
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-12')
C=json.loads((B/'EXPECTATIONS_SUPPLEMENTAL.json').read_text())['cases'][int(sys.argv[1])-1]
W=pathlib.Path(sys.argv[2]); code=W/'code'; original_settrace=sys.settrace; original_run=subprocess.run; original_open=builtins.open
active=False; hits=0
binpath=W/'bin';binpath.mkdir(exist_ok=True)
shim=binpath/'git'; shim.write_text('#!/usr/bin/python3\nimport sys,time\nsys.dont_write_bytecode=True\nprint("independent git stall child entered",flush=True)\ntime.sleep(30)\n'); shim.chmod(0o700)

def external(c,*a,**kw):
    if active and c[0]=='git' and C['action']=='real_stall':
        (W/'stall_started.json').write_text(json.dumps({'original_command':c,'actual_dependency_executable':str(shim),'requested_timeout':kw.get('timeout')})+'\n')
        return original_run([str(shim),*c[1:]],*a,**kw)
    if active and c[0]=='git' and C['action']=='unexpected_subprocess_exception': raise RuntimeError('independent unexpected Git subprocess exception')
    return original_run(c,*a,**kw)
subprocess.run=external

def installed(tr):
    global active
    active=True
    if C['action']=='missing_expected': (code/'fixtures/ar_expected.json').unlink()
    if C['action']=='missing_constraint_fields':
        def bad_constraint(p,mode='r',*a,**k):
            if str(p).endswith('anchor_set.json') and mode=='r':return io.StringIO('[{}]')
            return original_open(p,mode,*a,**k)
        builtins.open=bad_constraint
    def trace(f,e,arg):
        global hits
        # Preserve original trace collection before signal injection.
        tr(f,e,arg)
        if C['action']=='mid_interrupt' and pathlib.Path(f.f_code.co_filename)==code/(C['target']+'.py') and e=='line' and f.f_lineno==C['checkpoint_line']:
            hits+=1
            if hits==C['checkpoint_occurrence']:
                (W/'ready').write_text(str(f.f_lineno)); time.sleep(10)
        if C['action']=='partial_callback' and pathlib.Path(f.f_code.co_filename)==code/'anchors.py' and e=='line' and f.f_code.co_name=='rule' and f.f_lineno==33:
            hits+=1
            if hits==2: raise RuntimeError('independent callback failure after first evaluated world')
        return trace
    return original_settrace(trace)
sys.settrace=installed
sys.argv=[str(B/'probes/worker.py'),str(int(C['base_case'].split('-')[1])),str(W)]
runpy.run_path(str(B/'probes/worker.py'),run_name='__main__')
