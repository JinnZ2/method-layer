#!/usr/bin/env python3
"""Direct native CLI replay on only this investigator's retained fixture repos.
Stdlib guard injected via PYTHONPATH; source and output unchanged. Count as
repeat executions, not additional independent cases.
"""
import datetime
import json
import os
import pathlib
import subprocess
import sys
sys.dont_write_bytecode=True
root=pathlib.Path(__file__).resolve().parents[1]
raw=pathlib.Path((root/'raw/LATEST_RUN.txt').read_text().strip())
results=json.loads((raw/'results.json').read_text())
environment=json.loads((raw/'harness_environment.json').read_text())
records=[]
for case in results['results']:
    cid=case['case_id']; fixture=pathlib.Path(case['fixture_path'])
    req=json.loads(fixture.with_name(cid+'.cli.request.json').read_text())
    env=dict(os.environ,**environment['environment_overrides'])
    env['PYTHONPATH']=str(root/'probes/native_guard')
    env['MANUS02_NATIVE_AUDIT_PATH']=str(raw/(cid+'.native.audit.json'))
    cmd=[sys.executable,'-B',req['source'],*req['cli_args']]
    started=datetime.datetime.now(datetime.timezone.utc).isoformat()
    p=subprocess.run(cmd,cwd=root,env=env,capture_output=True,timeout=60)
    stdout=raw/(cid+'.native.stdout');stderr=raw/(cid+'.native.stderr')
    stdout.write_bytes(p.stdout);stderr.write_bytes(p.stderr)
    observed=json.loads(p.stdout)
    guard=json.loads(pathlib.Path(env['MANUS02_NATIVE_AUDIT_PATH']).read_text())
    assert guard['guard_loaded']
    rec={'case_id':cid,'command':cmd,'cwd':str(root),'environment_overrides':{k:env[k] for k in [*environment['environment_overrides'],'PYTHONPATH','MANUS02_NATIVE_AUDIT_PATH']},'started_at_utc':started,'ended_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':p.returncode,'stdout_path':str(stdout),'stderr_path':str(stderr),'audit_path':env['MANUS02_NATIVE_AUDIT_PATH'],'native_matches_instrumented_cli':observed==case['executions'][1]['observed'],'observed':observed,'expectation_mismatches':{k:{'expected':v,'actual':observed.get(k)} for k,v in case['expected_record']['expected'].items() if observed.get(k)!=v}}
    (raw/(cid+'.native.command.json')).write_text(json.dumps(rec,indent=2)+'\n')
    records.append(rec)
    print(cid+': direct native exit='+str(p.returncode)+' instrumented_equal='+str(rec['native_matches_instrumented_cli']),flush=True)
(raw/'native_verification.json').write_text(json.dumps({'id':'MANUS-02','case_count':len(records),'records':records},indent=2)+'\n')
