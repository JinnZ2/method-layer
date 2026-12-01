#!/usr/bin/env python3
import collections
import datetime
import hashlib
import json
import pathlib
import sys
sys.dont_write_bytecode=True
B=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1/MANUS-09')
def read(name):return json.loads((B/name).read_text())
issues=[]
required=['REPORT.md','PROVENANCE.json','PROVENANCE.md','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json','ACQUISITION_REGISTER.json','probes','fixtures','raw']
for p in required:
 if not (B/p).exists():issues.append('missing '+p)
freeze=read('EXPECTATIONS_FREEZE.json')
if hashlib.sha256((B/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()!=freeze['sha256']:issues.append('original freeze mismatch')
sup=read('EXPECTATIONS_SUPPLEMENT_FREEZE.json')
if hashlib.sha256((B/'EXPECTATIONS_SUPPLEMENT_MINIMUM.json').read_bytes()).hexdigest()!=sup['sha256']:issues.append('supplement freeze mismatch')
assessment=read('ASSESSMENT.json');findings=read('FINDINGS_REGISTER.json')['findings'];coverage=read('COVERAGE_REGISTER.json')
fields=['id','frozen_sha','file','function','source_location','applicable_contract','reproduction_procedure','independently_established_expected','actual_observed','raw_output_references','operating_conditions','assumptions','detection_limitations','proposed_next_investigation','evidence_basis','measurement_validity','outcome']
for f in findings:
 for k in fields:
  if k not in f:issues.append(f['id']+' missing '+k)
 if f['evidence_basis'] not in ['OBSERVED','DERIVED','ESTIMATED']:issues.append(f['id']+' evidence basis invalid')
 if f['measurement_validity'] not in ['VALID','CONDITIONAL','INVALID','NOT_ASSESSED']:issues.append(f['id']+' validity invalid')
 if f['outcome'] not in ['DETECTED','NOT_DETECTED','BELOW_DETECTION_FLOOR','UNRESOLVED','UNKNOWN','NOT_TESTED']:issues.append(f['id']+' outcome invalid')
 if f['outcome']=='NOT_DETECTED' and not f.get('detection_scope'):issues.append(f['id']+' missing detection scope')
 for raw in f['raw_output_references']:
  if not pathlib.Path(raw).is_dir():issues.append(f['id']+' missing raw '+raw)
ids=[x['id'] for f in coverage['files'] for kind in ['functions','branches'] for x in f[kind]]
for key,n in collections.Counter(ids).items():
 if n!=1:issues.append('duplicate coverage ID '+key)
if {r['id'] for r in assessment['acquisition_routes']}!={'R1','R2','R3','R4','R5','R6','R7'}:issues.append('missing route')
if assessment['executed_case_count']!=sum(bool(c.get('executed')) for c in assessment['cases']):issues.append('case count differs')
meta=read('raw/final_metadata.json')
if meta['forbidden_files_materialized'] or meta['bytecode_files']:issues.append('forbidden worktree file or bytecode')
if not all(x['source_view_matches_initial'] and x['frozen_repository_matches_initial'] for x in meta['safe_source_postflight']):issues.append('safe frozen source changed')
known=assessment['independent_known_control_comparisons']
if not all(x['equal'] for x in known):issues.append('known-control expectation mismatch')
for r in assessment['acquisition_routes']:
 if r['id']!='R5':
  if not all(x['equal'] for x in r['expected_actual_comparisons'].values()):issues.append('route expected actual difference '+r['id'])
  n=r['navigation_independent_comparison']
  if n['expected_problem_count']!=n['actual_problem_count'] or n['expected_exit']!=n['actual_exit']:issues.append('navigation mismatch '+r['id'])
result={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'issues':issues,'finding_count':len(findings),'executed_case_count':assessment['executed_case_count'],'coverage_id_count':len(ids),'known_control_comparison_count':len(known),'status':'PACKAGE_INTEGRITY_CHECK_COMPLETE' if not issues else 'PACKAGE_ISSUES_FOUND','interpretation':'Artifact integrity/schema consistency, not aggregate instrument pass.'}
(B/'raw/package_validation.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
if issues:sys.exit(1)
# Scratch Git repositories are intentionally not checksummed here; input bundle hash covers acquisition input.
entries=[]
for p in sorted(B.rglob('*')):
 if p.is_file() and 'scratch' not in p.relative_to(B).parts and p.name!='SHA256SUMS':
  entries.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(B)))
(B/'SHA256SUMS').write_text('\n'.join(entries)+'\n')
