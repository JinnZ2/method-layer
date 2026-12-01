#!/usr/bin/env python3
"""Validate only owned deliverables and allowed source integrity; no subject import."""
import sys
sys.dont_write_bytecode=True
import json
import hashlib
import types
import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
required=['REPORT.md','PROVENANCE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json']
for name in required: assert (ROOT/name).is_file(),name
for name in ('probes','fixtures','raw'):assert (ROOT/name).is_dir(),name
jsons={name:json.loads((ROOT/name).read_text()) for name in required if name.endswith('.json')}
f=jsons['EXPECTATIONS_FREEZE.json'];a=jsons['ASSESSMENT.json'];cov=jsons['COVERAGE_REGISTER.json'];reg=jsons['FINDINGS_REGISTER.json'];prov=jsons['PROVENANCE.json']
assert hashlib.sha256((ROOT/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==f['sha256']
assert jsons['EXPECTATIONS_CORRECTIONS.json']['corrections']==[]
assert a['executed_case_count']==61 and len(a['all_cases'])==61
assert len({x['id'] for x in a['all_cases']})==61
assert {x['id'] for x in a['anchors']}=={'CA-01','CA-02','CA-03','CA-04','CA-05','CA-06'}
assert a['independent_cartesian_world_count']==196 and a['independent_admissible_world_count']==67
assert len(reg['findings'])==8
fields=['id','frozen_sha','file','function','source_location','applicable_contract','reproducible_command','independent_expected','observed_actual','raw_reference','operating_conditions','conditions','assumptions','detection_limits','next_investigation','evidence_basis','measurement_validity','outcome']
for row in reg['findings']:
    for field in fields:assert field in row,(row['id'],field)
    assert row['frozen_sha']=='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
    assert row['evidence_basis'] in {'OBSERVED','DERIVED','ESTIMATED'}
    assert row['measurement_validity'] in {'VALID','CONDITIONAL','INVALID','NOT_ASSESSED'}
    assert row['outcome'] in {'DETECTED','NOT_DETECTED','BELOW_DETECTION_FLOOR','UNRESOLVED','UNKNOWN','NOT_TESTED'}
    if row['outcome']=='UNKNOWN': assert 'reassessment_condition' in row
source=Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance/anchors.py')
subject=Path(json.loads((ROOT/'raw/probe_results.json').read_text())['subject_copy'])
assert subject.read_bytes()==source.read_bytes()
assert hashlib.sha256(subject.read_bytes()).hexdigest()==prov['source_hashes']['experimental/anchor-provenance/anchors.py']
def codes(code):
    yield code
    for child in code.co_consts:
        if isinstance(child,types.CodeType):yield from codes(child)
static_codes=list(codes(compile(source.read_bytes(),str(subject),'exec')))
assert len(static_codes)==77==len(cov['functions'])
assert len({x['id'] for x in cov['functions']})==77
branches=[b for x in cov['functions'] for b in x['branches']]
assert len(branches)==43==len({b['id'] for b in branches})
assert any(b['actual_edges'] for b in branches)
assert not any(b['semantic_correctness_claim'] for b in branches)
assert len(json.loads((ROOT/'raw/attempt1/probe_trace.json').read_text())['functions'])==56
assert all(not b['actual_edges'] for x in json.loads((ROOT/'raw/attempt1/probe_trace.json').read_text())['functions'] for b in x['branches'])
assert len(json.loads((ROOT/'raw/attempt2/probe_trace.json').read_text())['functions'])==56
for prefix in ('probe','native'):
    for suffix in ('command','stdout','stderr','exit'):assert (ROOT/'raw'/f'{prefix}.{suffix}').is_file()
    assert (ROOT/'raw'/f'{prefix}.exit').read_text().strip()=='0'
assert not list(ROOT.rglob('__pycache__'))
assert prov['phase2_performed'] is False and prov['withheld_review_artifacts_accessed'] is False
assert prov['incidental_historical_conclusions_exposed_in_allowed_contract_source'] is True
assert prov['other_investigator_outputs_read'] is False
assert not prov['implementation_or_baseline_changed']
result=dict(validated_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),validation_scope='Required own artifact fields, unique case/function/branch IDs, expectation and source hashes, preserved failed attempts; not technical acceptance of PR50.',required_artifacts=required,expectations_sha256=f['sha256'],source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),unique_case_count=61,finding_count=8,code_objects=77,conditional_loop_branch_ids=43,bytecode_artifacts_found=False,not_an_aggregate_pass=True)
(ROOT/'raw/validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
