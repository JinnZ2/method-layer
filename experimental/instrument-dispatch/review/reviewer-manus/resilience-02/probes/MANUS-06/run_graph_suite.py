#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import datetime
import hashlib
import importlib.util
import json
import os
import pathlib
import platform
import shutil
import subprocess
import tempfile
import time
import traceback
from trace_support import Recorder, deny_network

ROOT = pathlib.Path(__file__).resolve().parents[1]

def dump(path,data): path.write_text(json.dumps(data,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
def h(path): return hashlib.sha256(path.read_bytes()).hexdigest()
sys.addaudithook(deny_network)
freeze = json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text())
assert h(ROOT/'EXPECTATIONS_ORIGINAL.json') == freeze['sha256'], 'Frozen expectations changed'
expected = json.loads((ROOT/'EXPECTATIONS_ORIGINAL.json').read_text())
for f,sha in freeze['source_sha256'].items(): assert h(ROOT/'scratch'/f) == sha
cases = list(expected['cases'])
cases.append({'id':'MAP','label':'Frozen dependency_map.json declarations','anchors':expected['native_map']['anchors'],'expected':expected['native_map']['expected'],'expected_shared':expected['native_map']['expected_shared'],'covers':['frozen_map_declarations'],'fixture_sha256':h(ROOT/'fixtures'/'frozen_dependency_map.json')})
results = []
for case in cases:
    cid = case['id']; raw = ROOT/'raw'/cid; raw.mkdir(exist_ok=False)
    fixture = ROOT/'fixtures'/('frozen_dependency_map.json' if cid=='MAP' else cid+'.json')
    assert h(fixture) == case['fixture_sha256']
    isolated = pathlib.Path(tempfile.mkdtemp(prefix=cid+'-',dir=ROOT/'scratch'))
    source = isolated/'deps.py'; local_fixture = isolated/'graph.json'
    shutil.copyfile(ROOT/'scratch'/'deps.py',source); shutil.copyfile(fixture,local_fixture)
    assert h(source)==freeze['source_sha256']['deps.py']
    graph = json.loads(fixture.read_text())
    command = [sys.executable,'-B',str(ROOT/'probes'/'native_runner.py'),str(source),str(local_fixture),str(raw/'native_trace.json')]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='0',TMPDIR=str(isolated),LC_ALL='C.UTF-8')
    started = datetime.datetime.now(datetime.timezone.utc).isoformat(); t0=time.monotonic()
    try:
        native = subprocess.run(command,cwd=isolated,env=env,capture_output=True,text=True,timeout=15)
        stdout,stderr,code = native.stdout,native.stderr,native.returncode
    except subprocess.TimeoutExpired as err:
        stdout = err.stdout or ''; stderr = err.stderr or ''; code = 'TIMEOUT'
        if isinstance(stdout,bytes): stdout=stdout.decode(errors='replace')
        if isinstance(stderr,bytes): stderr=stderr.decode(errors='replace')
    (raw/'native.stdout.txt').write_text(stdout); (raw/'native.stderr.txt').write_text(stderr); (raw/'native.exit.txt').write_text(str(code)+'\n')
    native_traces=[]; native_shared=None; parse_error=None
    try:
        for line in stdout.splitlines():
            value=json.loads(line)
            if 'shared' in value: native_shared=value['shared']
            else: native_traces.append(value)
    except Exception: parse_error=traceback.format_exc()
    api={}; api_errors={}; reached={}; terminal={}; shared=None
    recorder=Recorder(source)
    sys.settrace(recorder.hook)
    try:
        spec=importlib.util.spec_from_file_location('manus06_subject_'+cid,source)
        subject=importlib.util.module_from_spec(spec); spec.loader.exec_module(subject)
        for a in case['anchors']:
            try:
                api[a]=subject.trace(graph,a)
                reach,cyc=subject._reach(graph,a)
                reached[a]={'reached':sorted(reach),'cycle':cyc}
                terminal[a]={n:subject._terminal(graph,n) for n in sorted(set(graph['nodes'])|set(reach))}
            except Exception: api_errors[a]=traceback.format_exc()
        shared=subject.shared(graph,case['anchors'])
        shared_default=subject.shared(graph)
    except Exception: api_errors['_load_or_shared']=traceback.format_exc(); shared_default=None
    finally:
        sys.settrace(None); recorder.save(raw/'api_trace.json')
    comparisons={}
    def witness_valid(cycle):
        if cycle is None: return True
        if len(cycle)<2 or cycle[0]!=cycle[-1]: return False
        for x,y in zip(cycle,cycle[1:]):
            d=graph['nodes'].get(x,{})
            if y not in d.get('requires',[]) and not any(y in p for p in d.get('support_paths',[])): return False
        return True
    for a in case['anchors']:
        exp=case['expected'][a]['declared_trace']; actual=api.get(a)
        comparisons[a]={'matches_declared_fields':bool(actual) and all(actual.get(k)==v for k,v in exp.items() if k!='has_cycle'),'cycle_presence_matches':bool(actual) and bool(actual.get('cycle'))==exp['has_cycle'],'cycle_witness_valid':bool(actual) and witness_valid(actual.get('cycle')),'reach_matches':reached.get(a,{}).get('reached')==case['expected'][a]['reachable_ids'],'native_api_correspondence':actual in native_traces,'conditional_model':case['expected'][a]['work_order_model']}
    result={'id':cid,'label':case['label'],'started_at':started,'elapsed_seconds':time.monotonic()-t0,'native_command':command,'native_cwd':str(isolated),'native_exit':code,'native_output_count':len(native_traces),'native_parse_error':parse_error,'source_sha256':h(source),'fixture_sha256':h(local_fixture),'api':api,'api_errors':api_errors,'reach':reached,'terminal':terminal,'shared':shared,'shared_default':shared_default,'shared_matches':shared==case['expected_shared'],'native_shared_matches':native_shared==case['expected_shared'],'comparisons':comparisons,'covers':case['covers'],'raw_path':str(raw),'trace_method':'Python line and opcode events on unchanged source','conditions':{'python':sys.version,'executable':sys.executable,'platform':platform.platform(),'native_env':{k:env[k] for k in ('PYTHONDONTWRITEBYTECODE','PYTHONHASHSEED','TMPDIR','LC_ALL')},'socket_audit_events':'denied in native/API probes','native_limits':{'cpu_seconds':10,'address_space_bytes':512*1024*1024,'file_size_bytes':16*1024*1024,'timeout_seconds':15},'api_limits':'same bounded small graphs; parent process timeout externally; no installed dependencies'}}
    dump(raw/'result.json',result); results.append(result)
    print(json.dumps({'id':cid,'native_exit':code,'anchors':case['anchors'],'declared_correspondence':all(v['matches_declared_fields'] and v['cycle_presence_matches'] and v['cycle_witness_valid'] and v['reach_matches'] and v['native_api_correspondence'] for v in comparisons.values()),'shared_matches':result['shared_matches'],'observed_independent_paths':{a:r['independent_paths'] for a,r in api.items()}},sort_keys=True),flush=True)
dump(ROOT/'raw'/'suite_results.json',{'id':'MANUS-06','freeze_sha256':freeze['sha256'],'results':results,'executed_case_count':len(results)})
assert h(ROOT/'EXPECTATIONS_ORIGINAL.json')==freeze['sha256']
print('Suite complete; no aggregate pass judgment; all native/API records retained.')
