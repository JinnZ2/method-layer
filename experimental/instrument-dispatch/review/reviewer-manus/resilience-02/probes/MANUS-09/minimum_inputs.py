#!/usr/bin/env python3
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-09');S=B/'scratch/R3-raw-equivalent';A='experimental/anchor-provenance';D='experimental/instrument-dispatch'
expect=json.loads((B/'EXPECTATIONS_SUPPLEMENT_MINIMUM.json').read_text())
freeze=json.loads((B/'EXPECTATIONS_SUPPLEMENT_FREEZE.json').read_text())
assert hashlib.sha256((B/'EXPECTATIONS_SUPPLEMENT_MINIMUM.json').read_bytes()).hexdigest()==freeze['sha256']
rows=[]
for cid,c in expect['cases'].items():
 root=B/'scratch'/cid;root.mkdir(exist_ok=False)
 for name in c['files']:
  if name.endswith('.py'):
   p=root/A/name;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(S/A/name,p)
 evidence=b'manus09-known\n';h=hashlib.sha256(evidence).hexdigest()
 if cid in ('MIN-navigation','MIN-provenance'): (root/'e.txt').write_bytes(evidence)
 if cid=='MIN-navigation':
  p=root/D/'ai_entry.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps({'minimum_acquisition_set':['e.txt'],'expected_checksums_at_draft':{'e.txt':h},'manifests':{}})+'\n')
 if cid=='MIN-provenance': (root/'MANIFEST.json').write_text(json.dumps({'files':{'e.txt':h}})+'\n')
 if cid=='MIN-resilience-independent-fixture':
  p=root/A/'fixtures/ar_expected.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(c['independent_expected_fixture'],indent=2)+'\n')
  shutil.copyfile(p,B/'fixtures/independent_ar_expected_minimum.json')
 script={'MIN-anchors':'anchors.py','MIN-deps':'deps.py','MIN-navigation':'check_entry.py','MIN-provenance':'provenance.py','MIN-mutation':'mutation_check.py','MIN-resilience-independent-fixture':'resilience_tests.py'}.get(cid)
 argv=[sys.executable,str(root/A/script)] if script else [sys.executable,str(B/'probes/operation_adapter.py'),'reconstruct',str(root)]
 if cid=='MIN-deps': argv += [str(B/'fixtures/deps_reference.json')]
 if cid=='MIN-navigation': argv += [str(root)]
 if cid=='MIN-provenance': argv += ['--repo',str(root),'--files-root',str(root),'--manifest','MANIFEST.json']
 argv=['unshare','-Urn']+argv
 folder=B/'raw'/cid;folder.mkdir(exist_ok=False)
 env=dict(os.environ)
 for k in ('SIMULATORS_PATH','BASELINE_ARCHIVE','GIT_DIR','GIT_WORK_TREE','GIT_CONFIG_COUNT'):env.pop(k,None)
 env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONPATH=str(B/'probes'),PATH=str(B/'probes')+os.pathsep+env.get('PATH',''),TMPDIR=str(B/'scratch/tmp'),HOME=str(B/'scratch/home'),GIT_CONFIG_GLOBAL='/dev/null',GIT_CONFIG_SYSTEM='/dev/null',GIT_CONFIG_NOSYSTEM='1',GIT_TERMINAL_PROMPT='0',MANUS09_GUARD='1',MANUS09_TRACE_PREFIX=str(folder/'trace'),MANUS09_GIT_LOG=str(folder/'git_calls.jsonl'))
 t=time.monotonic();at=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:r=subprocess.run(argv,cwd=root,env=env,capture_output=True,timeout=180);code,out,err=r.returncode,r.stdout,r.stderr
 except subprocess.TimeoutExpired as e:code,out,err=None,e.stdout or b'',e.stderr or b''
 (folder/'stdout').write_bytes(out);(folder/'stderr').write_bytes(err)
 rec={'id':cid,'argv':argv,'cwd':str(root),'runtime_probe':True,'exit_code':code,'timeout_seconds':180,'started_at':at,'elapsed_seconds':time.monotonic()-t,'stdout_path':str(folder/'stdout'),'stderr_path':str(folder/'stderr'),'environment_overrides':{k:env[k] for k in ('PYTHONDONTWRITEBYTECODE','PYTHONPATH','PATH','TMPDIR','HOME','GIT_CONFIG_GLOBAL','GIT_CONFIG_SYSTEM','GIT_CONFIG_NOSYSTEM','MANUS09_GUARD','MANUS09_TRACE_PREFIX','MANUS09_GIT_LOG')},'kernel_network_namespace':True,'files':[str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()],'expectation_reference':str(B/'EXPECTATIONS_SUPPLEMENT_MINIMUM.json')+'#'+cid}
 (folder/'command.json').write_text(json.dumps(rec,indent=2)+'\n');rows.append(rec);print(cid,'exit',code,flush=True)
(B/'raw/minimum_commands_index.json').write_text(json.dumps(rows,indent=2)+'\n')
