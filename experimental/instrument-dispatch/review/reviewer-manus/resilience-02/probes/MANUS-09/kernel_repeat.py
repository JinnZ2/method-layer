#!/usr/bin/env python3
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import sys
import time
sys.dont_write_bytecode = True
B = pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-09')
R = B / 'scratch/R7-offline-full'
A = 'experimental/anchor-provenance'
D = 'experimental/instrument-dispatch'
PIN = '9bdf54c6bdf63141eb0d1882ddd0742242f4e6af'
ops = {
 'anchors': [sys.executable, str(R / (A + '/anchors.py'))],
 'navigation': [sys.executable, str(R / (A + '/check_entry.py')), str(R)],
 'provenance': [sys.executable, str(R / (A + '/provenance.py')), '--repo', str(R), '--files-root', str(R / (D + '/anchors/9bdf54c/files')), '--manifest', D + '/anchors/9bdf54c/MANIFEST.json', '--pin', PIN, '--suffix', '.anchor'],
 'deps': [sys.executable, str(R / (A + '/deps.py')), str(B / 'fixtures/deps_reference.json')],
 'reconstruct': [sys.executable, str(B / 'probes/operation_adapter.py'), 'reconstruct', str(R)],
 'resilience_main': [sys.executable, str(R / (A + '/resilience_tests.py'))],
 'mutation_check': [sys.executable, str(R / (A + '/mutation_check.py'))],
 'trace_baseline': [sys.executable, str(R / (D + '/trace_baseline.py'))],
 'baseline_check': [sys.executable, str(R / (D + '/baseline_check.py'))],
 'selftest': [sys.executable, str(R / (D + '/selftest.py'))],
 'pr50_probes': [sys.executable, str(R / (A + '/pr50_probes.py')), str(R)],
 'network_control': [sys.executable, str(B / 'probes/operation_adapter.py'), 'network_control'],
 'kernel_network_control': [sys.executable, '-c', "import socket,json; s=socket.socket(); s.settimeout(1);\ntry: s.connect(('192.0.2.1',443)); print('UNEXPECTED_CONNECTION')\nexcept OSError as e: print(json.dumps({'errno':e.errno,'error':str(e)}))"],
 'archive_negative_history': [sys.executable, str(B / 'scratch/R3-raw-equivalent' / (D + '/trace_baseline.py'))]
}
rows = []
for op, native in ops.items():
 cid = 'R7K-' + op
 folder = B / 'raw' / cid
 folder.mkdir(exist_ok=False)
 env = dict(os.environ)
 for k in ('SIMULATORS_PATH','BASELINE_ARCHIVE','GIT_DIR','GIT_WORK_TREE','GIT_CONFIG_COUNT'): env.pop(k,None)
 env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONPATH=str(B / 'probes'), PATH=str(B / 'probes') + os.pathsep + env.get('PATH',''), TMPDIR=str(B / 'scratch/tmp'), HOME=str(B / 'scratch/home'), GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null', GIT_CONFIG_NOSYSTEM='1', GIT_TERMINAL_PROMPT='0', MANUS09_GUARD='0' if op=='kernel_network_control' else '1', MANUS09_TRACE_PREFIX=str(folder / 'trace'), MANUS09_GIT_LOG=str(folder / 'git_calls.jsonl'))
 argv = ['unshare','-Urn'] + native
 t=time.monotonic(); at=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:
  r=subprocess.run(argv,cwd=R,env=env,capture_output=True,timeout=180);code,out,err=r.returncode,r.stdout,r.stderr
 except subprocess.TimeoutExpired as e: code,out,err=None,e.stdout or b'',e.stderr or b''
 (folder/'stdout').write_bytes(out);(folder/'stderr').write_bytes(err)
 rec={'id':cid,'argv':argv,'cwd':str(R),'runtime_probe':True,'kernel_network_namespace':True,'guard':'unshare -Urn kernel isolation plus Python/Git guard; raw socket control disables Python guard only','started_at':at,'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'elapsed_seconds':time.monotonic()-t,'timeout_seconds':180,'exit_code':code,'stdout_path':str(folder/'stdout'),'stderr_path':str(folder/'stderr'),'environment_overrides':{k:env[k] for k in ('PYTHONDONTWRITEBYTECODE','PYTHONPATH','PATH','TMPDIR','HOME','GIT_CONFIG_GLOBAL','GIT_CONFIG_SYSTEM','GIT_CONFIG_NOSYSTEM','MANUS09_GUARD','MANUS09_TRACE_PREFIX','MANUS09_GIT_LOG')},'stdout_sha256':hashlib.sha256(out).hexdigest(),'stderr_sha256':hashlib.sha256(err).hexdigest()}
 (folder/'command.json').write_text(json.dumps(rec,indent=2)+'\n')
 rows.append(rec);print(cid,'exit',code,flush=True)
(B/'raw/kernel_commands_index.json').write_text(json.dumps(rows,indent=2)+'\n')
