#!/usr/bin/env python3
"""Final package consistency validation, not an aggregate instrument verdict."""
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
sys.dont_write_bytecode=True
root=pathlib.Path(__file__).resolve().parents[1]
def load(name):return json.loads((root/name).read_text())
freeze=load('EXPECTATIONS_FREEZE.json')
assert hashlib.sha256((root/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==freeze['sha256']
assert load('EXPECTATIONS_CORRECTIONS.json')['corrections']==[]
assessment=load('ASSESSMENT.json');findings=load('FINDINGS_REGISTER.json');coverage=load('COVERAGE_REGISTER.json');provenance=load('PROVENANCE.json')
assert assessment['executed_case_count']==20 and len(assessment['case_results'])==20
assert len(findings['findings'])==8
assert [f['id'] for f in findings['findings']]==['MANUS-02-F%02d'%i for i in range(1,9)]
required={'id','frozen_sha','file','function','source_location','applicable_contract','reproducible_command','independent_expected','observed_actual','raw_reference','conditions','assumptions','detection_limits','next_investigation','evidence_basis','measurement_validity','outcome'}
for finding in findings['findings']:
    assert required<=finding.keys()
    assert finding['frozen_sha']==assessment['frozen_sha']
    if finding['outcome']=='UNKNOWN':assert finding.get('reassessment_condition')
source=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/provenance.py')
repo=pathlib.Path('/home/ubuntu/method-layer-resilience-02/repository')
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0',PYTHONDONTWRITEBYTECODE='1')
p=subprocess.run(['git','-C',str(repo),'show',assessment['frozen_sha']+':experimental/anchor-provenance/provenance.py'],env=env,capture_output=True,check=True)
assert source.read_bytes()==p.stdout
assert hashlib.sha256(source.read_bytes()).hexdigest()==provenance['source_sha256']
raw=pathlib.Path((root/'raw/LATEST_RUN.txt').read_text().strip())
native=json.loads((raw/'native_verification.json').read_text())
assert native['case_count']==20
for rec in native['records']:
    for key in ('stdout_path','stderr_path','audit_path'):assert pathlib.Path(rec[key]).is_file()
    assert rec['native_matches_instrumented_cli']
    audit=json.loads(pathlib.Path(rec['audit_path']).read_text())
    assert audit['guard_loaded']
    assert not any(e.get('denied') or e.get('allowed_local_git') is False for e in audit['events'])
results=json.loads((raw/'results.json').read_text())
first=json.loads((root/'raw/authority-t755vu6u/results.json').read_text())
all_starts=[e['execution']['started_at_utc'] for r in first['results'] for e in r['executions']]
assert min(all_starts)>freeze['frozen_at_utc']
assert {r['case_id'] for r in results['results']}=={r['case_id'] for r in first['results']}
for case in results['results']:
    before=next(r for r in first['results'] if r['case_id']==case['case_id'])
    for now,old in zip(case['executions'],before['executions']):
        assert now['observed']==old['observed']
        assert pathlib.Path(now['execution']['trace_path']).is_file()
        assert not now['label_mismatches']
assert not list(root.rglob('*.pyc'))
edge_count=sum(bool(e['hits']) for b in coverage['opcode_branch_register'] for e in b['edges'])
assert edge_count==coverage['summary']['observed_edges']==63
for name in ('REPORT.md','PROVENANCE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json'):
    assert (root/name).is_file()
result={'id':'MANUS-02','validated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'validation_scope':'Package structural/byte/evidence consistency only, not aggregate instrument correctness or authority proof.','original_expectations_sha256_unchanged':freeze['sha256'],'source_equals_frozen_git_bytes':True,'freeze_precedes_first_subject_execution':True,'first_subject_execution':min(all_starts),'case_count':20,'native_replays':20,'native_outputs_equal_instrumented_cli':True,'first_and_second_run_observations_equal':True,'finding_count':8,'complete_finding_fields':True,'own_pyc_files':0,'available_python_executables':{v:shutil.which(v) for v in ('python3.8','python3.9','python3.10','python3.11','python3.12','python3.13','python3')},'coverage':coverage['summary'],'prohibited_materials_read_by_validator':False,'preservation_scope':'Assigned implementation bytes and own expectation/evidence package; no claim about complete reviewer/register preservation.'}
(root/'raw/final_integrity.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
