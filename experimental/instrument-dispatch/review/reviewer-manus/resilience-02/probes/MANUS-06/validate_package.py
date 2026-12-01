#!/usr/bin/env python3
import sys
sys.dont_write_bytecode=True
import hashlib
import json
import pathlib
import shutil
import datetime

ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(name): return json.loads((ROOT/name).read_text())
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
freeze=load('EXPECTATIONS_FREEZE.json'); exp=load('EXPECTATIONS_ORIGINAL.json')
assert digest(ROOT/'EXPECTATIONS_ORIGINAL.json')==freeze['sha256']
required=['REPORT.md','PROVENANCE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json']
for name in required: assert (ROOT/name).is_file(), name
assessment=load('ASSESSMENT.json'); findings=load('FINDINGS_REGISTER.json'); coverage=load('COVERAGE_REGISTER.json'); suite=load('raw/suite_results.json')
assert assessment['executed_case_count']==32 and len(suite['results'])==32
assert len(assessment['required_eleven_cases'])==11
assert len(findings['findings'])==8
fields=['id','frozen_sha','file','function','source_location','applicable_contract','reproducible_command','independent_expected','observed_actual','raw_reference','conditions','assumptions','detection_limits','next_investigation','evidence_basis','measurement_validity','outcome']
for f in findings['findings']:
    assert all(k in f for k in fields),f['id']
    assert f['frozen_sha']==assessment['frozen_sha']
    for ref in f['raw_reference']: assert pathlib.Path(ref).is_file(),ref
    if f['outcome']=='UNKNOWN': assert 'reassessment_condition' in f
for c in exp['cases']: assert digest(ROOT/'fixtures'/(c['id']+'.json'))==c['fixture_sha256']
for name,sha in freeze['source_sha256'].items():
    assert digest(ROOT/'scratch'/name)==sha
    assert digest(pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')/name)==sha
for r in suite['results']:
    raw=pathlib.Path(r['raw_path'])
    assert r['native_exit']==0 and (raw/'native.exit.txt').read_text().strip()=='0'
    assert not r['api_errors'] and not (raw/'native.stderr.txt').read_text()
    assert r['native_shared_matches'] and r['shared_matches']
    assert all(c['matches_declared_fields'] and c['cycle_presence_matches'] and c['cycle_witness_valid'] and c['reach_matches'] and c['native_api_correspondence'] for c in r['comparisons'].values())
    assert all((raw/name).is_file() for name in ['native.stdout.txt','native.stderr.txt','native.exit.txt','native_trace.json','api_trace.json','result.json'])
    assert digest(pathlib.Path(r['native_command'][3]))==freeze['source_sha256']['deps.py']
assert len(coverage['branches'])==37
assert sum(b['both_declared_successors_measured'] for b in coverage['branches'])==19
assert not list(ROOT.rglob('*.pyc'))
# Native trace limitations remain disclosed, not repaired or miscredited.
assert all(not any(b['observations'] for b in load('raw/'+r['id']+'/native_trace.json')['branches']) for r in suite['results'])
validation={'id':'MANUS-06','validated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':'Artifact structure, frozen hashes, all31 fixture hashes, source unchanged, raw native exits/stdout/stderr and declared comparisons, persistent coverage records, no pyc; validation only, no subject rerun and no aggregate pass judgment','expectations_sha256':freeze['sha256'],'case_count':32,'finding_count':8,'python_executables':{name:shutil.which(name) for name in ['python3.8','python3.12','python3']},'harness_limit_retained':'Native line-only capture; API unknown FOR_ITER successors not credited','outside_write_check':'All script write destinations explicitly ROOT; repository/source are read-only targets. No peer files opened.'}
(ROOT/'raw'/'validation.json').write_text(json.dumps(validation,indent=2,sort_keys=True)+'\n')
print(json.dumps(validation,indent=2,sort_keys=True))
