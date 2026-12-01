#!/usr/bin/env python3
"""Unchanged source-function AST execution; world adapters are explicitly synthetic.
Usage: python3 probes/run_comparator.py [--case ID]
Writes only MANUS-07. All original fixtures remain immutable.
"""
import argparse, ast, collections, datetime, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile, traceback, types
sys.dont_write_bytecode = True
ROOT=pathlib.Path(__file__).resolve().parents[1]
SOURCE=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
os.environ['PYTHONDONTWRITEBYTECODE']='1'; os.environ['TMPDIR']=str(ROOT/'scratch'); tempfile.tempdir=str(ROOT/'scratch')

def dump(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def deny_network(event,args):
    if event in ('socket.connect','socket.connect_ex','socket.getaddrinfo','socket.bind','socket.sendto'):
        raise RuntimeError('MANUS-07 synthetic probe network denied: '+event)
sys.addaudithook(deny_network)

def typed_equal(a,b):
    if type(a) is not type(b): return False
    if isinstance(a,dict): return set(a)==set(b) and all(typed_equal(a[k],b[k]) for k in a)
    if isinstance(a,list): return len(a)==len(b) and all(typed_equal(x,y) for x,y in zip(a,b))
    return a==b

def structural_diff(a,b,path=''):
    out=[]
    if isinstance(a,dict) and isinstance(b,dict):
        for k in sorted(set(a)|set(b)):
            p=path+'/'+k.replace('~','~0').replace('/','~1')
            if k not in a: out.append({'path':p,'kind':'ADDED','new':b[k]})
            elif k not in b: out.append({'path':p,'kind':'REMOVED','old':a[k]})
            else: out.extend(structural_diff(a[k],b[k],p))
    elif not typed_equal(a,b): out.append({'path':path,'kind':'TYPE_CHANGED' if type(a) is not type(b) else 'VALUE_CHANGED','old':a,'new':b})
    return out

def reference_compare(exp,obs):
    mismatches=[]
    for k,v in exp.items():
        if k=='min_nav_attempts':
            ok=isinstance(obs.get('nav_attempts'),list) and len(obs['nav_attempts'])>=v
        elif k=='shared_contains':
            ok=isinstance(obs.get('shared'),dict) and v in obs['shared']
        else: ok=k in obs and typed_equal(v,obs[k])
        if not ok: mismatches.append(k)
    return {'required_mismatch_count':len(mismatches),'mismatch_fields':mismatches,
            'closed_schema_diff':structural_diff(exp,obs),'tested_required_fields':len(exp)}

def reference_correction(case):
    paths=case['fixture_paths']; original=json.loads(pathlib.Path(paths['original']).read_text())
    corrected=json.loads(pathlib.Path(paths['corrected']).read_text())
    ledger=json.loads(pathlib.Path(paths['corrections']).read_text())['corrections']; faults=[]; seen=set(); allowed=set()
    if sha(pathlib.Path(paths['original']))!=case['original_sha256']: faults.append('K01 original hash changed')
    for q in ledger:
        path=(q['test'],q['field']); allowed.add('/'+q['test']+'/'+q['field'])
        if path in seen: faults.append('K04 duplicate/conflicting path '+repr(path))
        seen.add(path)
        if q.get('original_sha256')!=case['original_sha256']: faults.append('K02 stale/missing original binding')
        if q['test'] not in original:
            faults.append('K03 invalid test reference'); continue
        exists=q['field'] in original[q['test']]
        if q.get('mode')=='ADD':
            if exists: faults.append('K03 labelled addition already present')
        elif q.get('mode')=='CHANGE':
            old=q.get('typed_original',q['original'])
            if not exists or not typed_equal(original[q['test']][q['field']],old): faults.append('K03 stale original value')
        else: faults.append('K03 unsupported correction mode')
        e=q.get('evidence',{})
        if not (q.get('date') and q.get('reason') and e.get('kind')=='synthetic_addition' and e.get('implementation_independent') is True and isinstance(e.get('inputs'),list) and all(type(x) is int for x in e.get('inputs',[])) and sum(e['inputs'])==e.get('result') and typed_equal(q['corrected'],e.get('result'))):
            faults.append('K05 missing independent mathematical justification')
    diffs=structural_diff(original,corrected)
    if any(d['path'] not in allowed for d in diffs): faults.append('K06 unlisted structural difference')
    if any(k not in corrected.get('AR-12',{}) for k in ('x','unrelated')): faults.append('K07 required control omitted')
    return {'correction_valid':not faults,'criteria_faults':faults,'structural_changes':diffs,
            'original_comparison':reference_compare(original.get('AR-12',{}),case['observed_fixture']),
            'corrected_comparison':reference_compare(corrected.get('AR-12',{}),case['observed_fixture'])}

class Recorder:
    def __init__(self): self.lines=collections.Counter(); self.arcs=collections.Counter(); self.previous={}; self.events=[]
    def trace(self,frame,event,arg):
        file=frame.f_code.co_filename
        if not file.endswith(('/resilience_tests.py','/pr50_probes.py')): return self.trace
        key=(file,frame.f_code.co_name)
        if event=='call': self.previous[id(frame)]=None
        elif event=='line':
            line=frame.f_lineno; self.lines[(file,frame.f_code.co_name,line)]+=1
            prev=self.previous.get(id(frame))
            if prev is not None: self.arcs[(file,frame.f_code.co_name,prev,line)]+=1
            self.previous[id(frame)]=line
        elif event=='exception': self.events.append({'file':file,'function':frame.f_code.co_name,'line':frame.f_lineno,'exception':arg[0].__name__,'message':str(arg[1])})
        elif event=='return': self.previous.pop(id(frame),None)
        return self.trace
    def result(self):
        return {'measured_at':now(),'mechanism':'sys.settrace; actual intra-frame successive line arcs, not inferred full branch coverage',
          'lines':[{'file':f,'function':fn,'line':l,'hits':n} for (f,fn,l),n in sorted(self.lines.items())],
          'arcs':[{'file':f,'function':fn,'from_line':a,'to_line':b,'hits':n} for (f,fn,a,b),n in sorted(self.arcs.items())], 'exceptions':self.events}

def functions(copy, names, ns):
    tree=ast.parse(copy.read_text(),filename=str(copy)); nodes=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in names]
    assert {n.name for n in nodes}==set(names)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(copy),'exec'),ns)
    return ns

def core_env(case,run_dir):
    local=run_dir/'source'; local.mkdir()
    copies={}
    for name in ('resilience_tests.py','pr50_probes.py'):
        dst=local/name; shutil.copyfile(SOURCE/name,dst); assert sha(dst)==sha(SOURCE/name); copies[name]=dst
    (local/'fixtures').mkdir()
    native_children=[]
    def record_native_run(*args,**kwargs):
        r=subprocess.run(*args,**kwargs)
        native_children.append({'command':args[0],'cwd':kwargs.get('cwd',str(ROOT)),'returncode':r.returncode,'stdout':r.stdout.decode() if isinstance(r.stdout,bytes) else r.stdout,'stderr':r.stderr.decode() if isinstance(r.stderr,bytes) else r.stderr})
        return r
    ns={'json':json,'os':os,'sys':sys,'shutil':shutil,'hashlib':hashlib,'subprocess':types.SimpleNamespace(run=record_native_run),'HERE':str(local),'D':types.SimpleNamespace(trace=lambda *a,**kw:{},shared=lambda *a,**kw:{}),'_native_children':native_children}
    functions(copies['resilience_tests.py'],('compare','main','false_verification','dims'),ns)
    return ns,copies

def child(case,run_dir):
    run_dir.mkdir(parents=True,exist_ok=False)
    ns,copies=core_env(case,run_dir); rec=Recorder(); result={'id':case['id'],'kind':case['kind'],'started_at':now(),'source_copy_sha256':{n:sha(p) for n,p in copies.items()},'execution_mode':'unchanged AST source functions; no full implementation import'}
    try:
        if case['kind']=='compare':
            ref=reference_compare(case['expected_fixture'],case['observed_fixture']); result['independent_reference']=ref
            assert ref['required_mismatch_count']==case['independent_expected']['required_mismatch_count'], 'reference differs from frozen expectation'
            sys.settrace(rec.trace)
            n,lines=ns['compare'](case['id'],case['expected_fixture'],case['observed_fixture'])
            sys.settrace(None)
            print('\n'.join(lines)); result['native_result']={'mismatch_count':n,'lines':lines}
            result['correspondence_to_independent_required_key_contract']=n==ref['required_mismatch_count']
            result['exit']=0
        elif case['kind']=='main_adapter':
            ref=reference_correction(case); result['independent_reference']=ref
            assert ref['correction_valid']==case['independent_expected']['correction_valid'], 'reference validity differs from frozen expectation'
            local=pathlib.Path(ns['HERE']); shutil.copyfile(case['fixture_paths']['original'],local/'fixtures/ar_expected.json'); shutil.copyfile(case['fixture_paths']['corrections'],local/'fixtures/ar_expected_corrections.json')
            (local/'anchors.py').write_text('import sys\nsys.dont_write_bytecode=True\nsys.exit(0)\n')
            pin='a'*40
            def build(**kwargs):
                world=pathlib.Path(tempfile.mkdtemp(prefix=case['id']+'-world-',dir=run_dir))
                a=world/'anchors'/pin[:7]; (a/'files/evidence').mkdir(parents=True)
                (world/'.git').mkdir(); (world/'anchors/anchor_set.json').write_text('[]\n')
                (a/'files/evidence/e1.txt.anchor').write_bytes(b'alpha\n')
                (a/'MANIFEST.json').write_text(json.dumps({'files':{'evidence/e1.txt':'placeholder'}})+'\n')
                return str(world),pin
            def investigate(*args,**kwargs):
                r=json.loads(json.dumps(case['observed_fixture']))
                r.update({'closure_detail':{'history':{'x':2,'y':0,'z':2},'admissible':[{'x':1,'y':1,'z':1}]},'admissible':[{'x':1,'y':1,'z':1}]})
                return r
            ns.update(build=build,investigate=investigate,ANCHOR_SET=[{}, {}, {}])
            before={p.name:sha(p) for p in (local/'fixtures').iterdir()}
            sys.settrace(rec.trace)
            try: code=ns['main'](); result['exit']=code
            except Exception as e:
                result['subject_exception']={'type':type(e).__name__,'message':str(e)}; traceback.print_exc(); result['exit']=1
            finally: sys.settrace(None)
            after={p.name:sha(p) for p in (local/'fixtures').iterdir()}; result['fixture_bytes_preserved']=before==after; result['fixture_sha256_before']=before; result['fixture_sha256_after']=after
            result['corrected_fixture_separate']='corrected.json is independently stored; native main overlays only ledger and does not read that separately stored derived artifact'
            result['native_helper_children']=ns['_native_children']
            for i,x in enumerate(ns['_native_children']):
                (run_dir/f'native-helper-{i}.stdout').write_text(x['stdout']); (run_dir/f'native-helper-{i}.stderr').write_text(x['stderr']); (run_dir/f'native-helper-{i}.exit').write_text(str(x['returncode'])+'\n')
        else:
            work=run_dir/'synthetic-tree'; base=work/'experimental/instrument-dispatch'; base.mkdir(parents=True)
            script='import sys\nsys.dont_write_bytecode=True\n'
            script+='sys.stdout.write('+repr('\n'.join(case['stdout'])+'\n')+')\n'
            script+='sys.stderr.write('+repr('\n'.join(case['stderr'])+('\n' if case['stderr'] else ''))+')\n'
            script+='sys.exit('+repr(case['exit'])+')\n'
            (base/'baseline_check.py').write_text(script)
            child_calls=[]
            def record_run(*args,**kwargs):
                r=subprocess.run(*args,**kwargs); child_calls.append({'command':args[0],'cwd':kwargs.get('cwd'),'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr}); return r
            bcns={'subprocess':types.SimpleNamespace(run=record_run),'sys':sys,'os':os,'D':'experimental/instrument-dispatch'}
            functions(copies['pr50_probes.py'],('sh','bc'),bcns)
            sys.settrace(rec.trace)
            if case['kind']=='bc_adapter':
                code,keep=bcns['bc'](str(work)); result['native_result']={'returncode':code,'kept_lines':keep}
            else:
                code,o,e=bcns['sh']([sys.executable,'baseline_check.py'],cwd=str(base)); result['native_result']={'returncode':code,'stdout':o,'stderr':e}
            sys.settrace(None)
            result['child_calls']=child_calls; result['exit']=0
            assert code==case['independent_expected']['native_exit']
            for i,x in enumerate(child_calls):
                (run_dir/f'child-{i}.stdout').write_text(x['stdout']); (run_dir/f'child-{i}.stderr').write_text(x['stderr']); (run_dir/f'child-{i}.exit').write_text(str(x['returncode'])+'\n')
            print(json.dumps(result['native_result'],sort_keys=True))
    except Exception as e:
        sys.settrace(None); result['harness_exception']={'type':type(e).__name__,'message':str(e)}; traceback.print_exc(); result['exit']=2
    finally:
        sys.settrace(None); result['finished_at']=now(); dump(run_dir/'trace.json',rec.result()); dump(run_dir/'result.json',result)
    return result['exit']

def run_all(one=None):
    frozen=json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text()); assert sha(ROOT/'EXPECTATIONS_ORIGINAL.json')==frozen['sha256']
    ex=json.loads((ROOT/'EXPECTATIONS_ORIGINAL.json').read_text())
    for p,h in frozen['fixture_hashes'].items(): assert sha(ROOT/p)==h
    session=pathlib.Path(tempfile.mkdtemp(prefix='execution-',dir=ROOT/'raw'))
    manifests=[]
    for case in ex['cases']:
        if one and case['id']!=one: continue
        run_dir=session/case['id']; command=[sys.executable,str(pathlib.Path(__file__).resolve()),'--child',case['id'],'--run-dir',str(run_dir)]
        r=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(ROOT/'scratch')),timeout=45)
        (session/f"{case['id']}.stdout").write_text(r.stdout); (session/f"{case['id']}.stderr").write_text(r.stderr); (session/f"{case['id']}.exit").write_text(str(r.returncode)+'\n')
        item={'id':case['id'],'command':command,'cwd':str(ROOT),'timeout_seconds':45,'returncode':r.returncode,'stdout_path':str(session/f"{case['id']}.stdout"),'stderr_path':str(session/f"{case['id']}.stderr"),'exit_path':str(session/f"{case['id']}.exit"),'result_path':str(run_dir/'result.json'),'trace_path':str(run_dir/'trace.json')}
        manifests.append(item); dump(session/'commands.json',manifests)
        print(case['id']+' exit '+str(r.returncode),flush=True)
    dump(session/'run_manifest.json',{'started_from_frozen_sha256':frozen['sha256'],'cases':manifests,'completed_at':now(),'limits':{'child_timeout_seconds':45,'network':'Python socket operations audit-denied; no network commands or dependencies invoked','dependency_installation':False,'bytecode_disabled':True,'ast_functions_unmodified':True}})
    (ROOT/'raw/latest_run_path.txt').write_text(str(session)+'\n'); print('raw_run_directory '+str(session))

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--case'); p.add_argument('--child'); p.add_argument('--run-dir'); a=p.parse_args()
    if a.child:
        ex=json.loads((ROOT/'EXPECTATIONS_ORIGINAL.json').read_text()); case=next(x for x in ex['cases'] if x['id']==a.child)
        sys.exit(child(case,pathlib.Path(a.run_dir)))
    run_all(a.case)
