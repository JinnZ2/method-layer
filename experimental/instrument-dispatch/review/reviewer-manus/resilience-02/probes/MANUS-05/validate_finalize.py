#!/usr/bin/env python3
import sys
sys.dont_write_bytecode = True
import ast
import datetime
import hashlib
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
SOURCE=Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/reconstruct.py')
REPO=Path('/home/ubuntu/method-layer-resilience-02/repository')
errors=[]
checks=[]

def check(label,condition):
    checks.append({'check':label,'valid':bool(condition)})
    if not condition:
        errors.append(label)

freeze=json.loads((ROOT/'EXPECTATIONS_FREEZE.json').read_text())
check('original expectation hash remains frozen',hashlib.sha256((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==freeze['original_sha256'])
check('fixture hash remains frozen',hashlib.sha256((ROOT/'fixtures/cases.json').read_bytes()).hexdigest()==freeze['fixture_sha256'])
check('reference oracle hash remains frozen',hashlib.sha256((ROOT/'probes/reference.py').read_bytes()).hexdigest()==freeze['reference_sha256'])
check('correction register empty',json.loads((ROOT/'EXPECTATIONS_CORRECTIONS.json').read_text())['corrections']==[])
required=['REPORT.md','PROVENANCE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json']
for filename in required:
    check('required artifact '+filename,(ROOT/filename).is_file())
    if filename.endswith('.json'):
        json.loads((ROOT/filename).read_text())

# Canonical enum form and a separate scope field are presentation normalization,
# NOT changing expected/observed values or frozen raw evidence.
normalized=[]
for filename in ('FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json'):
    value=json.loads((ROOT/filename).read_text())
    def normalize(item):
        if isinstance(item,dict):
            if item.get('outcome')=='NOT_DETECTED (scoped)':
                item['outcome']='NOT_DETECTED'
                item['outcome_scope']='Only the explicitly tested cases and conditions; no general correctness conclusion.'
                normalized.append(filename)
            for child in item.values():
                normalize(child)
        elif isinstance(item,list):
            for child in item:
                normalize(child)
    normalize(value)
    (ROOT/filename).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')

assessment=json.loads((ROOT/'ASSESSMENT.json').read_text())
findings=json.loads((ROOT/'FINDINGS_REGISTER.json').read_text())['findings']
check('20 cases executed',assessment['executed_case_count']==20 and len(assessment['cases'])==20)
check('all ten assigned categories executed',all('M05-C%02d'%i in {c['case_id'] for c in assessment['cases']} for i in range(1,11)))
fields=['id','frozen_sha','file','function','source_location','applicable_contract','reproduction_procedure','independent_expected','observed_actual','raw_reference','operating_conditions','assumptions','detection_limits','next_investigation','evidence_basis','measurement_validity','outcome']
for item in findings:
    check('finding fields '+item['id'],all(field in item for field in fields))
    check('finding enum '+item['id'],item['evidence_basis'] in ('OBSERVED','DERIVED','ESTIMATED','PROPOSED') and item['measurement_validity'] in ('VALID','CONDITIONAL','INVALID','NOT_ASSESSED') and item['outcome'] in ('DETECTED','NOT_DETECTED','BELOW_DETECTION_FLOOR','UNRESOLVED','UNKNOWN','NOT_TESTED'))
    check('persistent finding SHA '+item['id'],item['frozen_sha']==SHA)
    if item['outcome']=='UNKNOWN':
        check('UNKNOWN reassessment condition '+item['id'],bool(item.get('reassessment_condition')))

source_hash=hashlib.sha256(SOURCE.read_bytes()).hexdigest()
git_command=['git','-C',str(REPO),'show',SHA+':experimental/anchor-provenance/reconstruct.py']
blob=subprocess.run(git_command,capture_output=True,timeout=10)
blob_hash=hashlib.sha256(blob.stdout).hexdigest()
check('source view remains frozen Git bytes',blob.returncode==0 and source_hash==blob_hash=='95841844009445800c5e59e5d3b48c6a5596d2e75b2f1d4f972faa00e973494d')
first_runtime=None
for case in assessment['cases']:
    cid=case['case_id']
    directory=Path(case['raw_directory'])
    native=json.loads((directory/'stdout.json').read_text())
    exit_record=json.loads((directory/'exit.json').read_text())
    check('native exit '+cid,exit_record['exit_code']==0)
    check('native source unchanged '+cid,native['subject_sha256']==source_hash and hashlib.sha256(Path(native['subject_path']).read_bytes()).hexdigest()==source_hash)
    check('native frozen expectations '+cid,native['original_expectation_sha256']==freeze['original_sha256'])
    check('native no bytecode '+cid,native['environment']['dont_write_bytecode'] is True and native['environment']['PYTHONDONTWRITEBYTECODE']=='1')
    check('reference original expectation '+cid,case['reference_matches_original_freeze'])
    check('domain inputs unchanged '+cid,native['domains_unchanged'])
    check('history and reconstruction unchanged '+cid,all(item['history_unchanged'] and item['reconstruction_unchanged'] for item in native['closures']))
    check('conditional full region comparison '+cid,case['comparison']['conditional_external_domain_expansion_equals_full_region'])
    stamp=datetime.datetime.fromisoformat(native['started_at_utc'])
    first_runtime=stamp if first_runtime is None else min(first_runtime,stamp)
check('freeze preceded all runtime imports',datetime.datetime.fromisoformat(freeze['frozen_at_utc'])<first_runtime)
check('no own __pycache__',not any(ROOT.rglob('__pycache__')))
for script in (ROOT/'probes').glob('*.py'):
    ast.parse(script.read_text(),filename=str(script))
check('all probes parse under current Python',True)
check('no owned harness failures',not any(item.get('harness_or_native_failure') for item in assessment['cases']))
postflight={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'errors':errors,
            'first_runtime_utc':first_runtime.isoformat(),'freeze_utc':freeze['frozen_at_utc'],
            'source_sha256':source_hash,'git_blob_hash_command':git_command,'git_blob_exit':blob.returncode,'git_blob_stderr':blob.stderr.decode(),'git_blob_sha256':blob_hash,
            'format_normalization':{'files':sorted(set(normalized)),'change':'Outcome NOT_DETECTED (scoped) converted to canonical NOT_DETECTED with separate outcome_scope; no expectation or raw result changed.'},
            'note':'Integrity/record validation only; not an aggregate implementation pass.'}
with (ROOT/'raw/postflight.json').open('x') as handle:
    json.dump(postflight,handle,indent=2,sort_keys=True)
    handle.write('\n')
if errors:
    print(json.dumps({'errors':errors}))
    raise SystemExit(1)
# Manifest intentionally excludes itself and logs still being written by this
# process's shell. Native probe records and primary artifacts are all included.
excluded={'SHA256SUMS','raw/validate_finalize.stdout','raw/validate_finalize.stderr','raw/validate_finalize.exit'}
lines=[]
for path in sorted(ROOT.rglob('*')):
    if path.is_file() and str(path.relative_to(ROOT)) not in excluded:
        lines.append(hashlib.sha256(path.read_bytes()).hexdigest()+'  '+str(path.relative_to(ROOT)))
with (ROOT/'SHA256SUMS').open('x') as handle:
    handle.write('\n'.join(lines)+'\n')
print(json.dumps({'integrity_checks':len(checks),'errors':0,'manifest_entries':len(lines),'case_count':len(assessment['cases']),'finding_count':len(findings),'first_runtime_utc':first_runtime.isoformat(),'freeze_sha256':freeze['original_sha256']}))
