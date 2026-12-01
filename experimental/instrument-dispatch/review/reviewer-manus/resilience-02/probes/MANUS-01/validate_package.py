#!/usr/bin/env python3
import sys
sys.dont_write_bytecode=True
import ast
import datetime
import hashlib
import json
import os
from pathlib import Path
import subprocess

root=Path(__file__).resolve().parents[1]
base=root.parents[1]
required=['REPORT.md','PROVENANCE.json','EXPECTATIONS_ORIGINAL.json','EXPECTATIONS_FREEZE.json','EXPECTATIONS_CORRECTIONS.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','ASSESSMENT.json']
errors=[]
for name in required:
    if not (root/name).is_file(): errors.append('missing '+name)
data={name:json.loads((root/name).read_text()) for name in required if name.endswith('.json')}
freeze=data['EXPECTATIONS_FREEZE.json']
original_sha=hashlib.sha256((root/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()
if original_sha!=freeze['sha256']: errors.append('changed expectations original')
if data['EXPECTATIONS_CORRECTIONS.json']['corrections']: errors.append('unexpected expectation corrections')
findings=data['FINDINGS_REGISTER.json']['findings']
fields=['id','frozen_sha','file','function','source_location','applicable_contract','reproducible_command','independent_expected','observed_actual','raw_reference','conditions','assumptions','detection_limits','next_investigation','evidence_basis','measurement_validity','outcome']
for f in findings:
    for field in fields:
        if field not in f: errors.append(f['id']+' missing '+field)
    if f['outcome']=='UNKNOWN' and not f.get('reassessment_condition'): errors.append(f['id']+' UNKNOWN without reassessment')
    for ref in f['raw_reference']:
        if not Path(ref).exists(): errors.append('missing raw reference '+ref)
if len({f['id'] for f in findings})!=len(findings): errors.append('duplicate finding IDs')
coverage=data['COVERAGE_REGISTER.json']
if len({b['id'] for b in coverage['branches']})!=len(coverage['branches']): errors.append('duplicate branch IDs')
# Explicitly catalog implicit generator/filter regions not measured by line tracing.
# ast.comprehension lacks lineno; use enclosing expression location for persistent IDs.
source=base/'phase1-source'/'experimental/anchor-provenance/provenance.py'
parsed=ast.parse(source.read_text())
implicit=[]
for n in ast.walk(parsed):
    if isinstance(n,(ast.ListComp,ast.SetComp,ast.DictComp,ast.GeneratorExp)):
        for index,g in enumerate(n.generators):
            implicit.append({'id':'MANUS-01-PROV-IMPLICIT-L%03d-C%03d-%s-G%d'%(n.lineno,n.col_offset,type(n).__name__,index),'file':'experimental/anchor-provenance/provenance.py','source_lines':[n.lineno,n.end_lineno],'source_column':n.col_offset,'node_type':type(n).__name__,'generator_index':index,'filter_count':len(g.ifs),'measurement_validity':'NOT_ASSESSED','outcome':'NOT_TESTED','limits':'Enclosing line may execute, but iterator exhaustion/filter truth paths not individually measured.','reassessment_condition':'Instrument comprehension iterator/filter semantics in a separate discriminating probe if completeness is required.'})
coverage['implicit_comprehension_regions']=implicit
coverage['coverage_completion_note']='validate_package.py explicitly registers implicit comprehension generators/filters; line trace is not branch coverage. Original raw measurements unchanged.'
(root/'COVERAGE_REGISTER.json').write_text(json.dumps(coverage,indent=2)+'\n')
assessment=data['ASSESSMENT.json']
if assessment['finding_count']!=len(findings): errors.append('finding count mismatch')
if sum(c['executed'] for c in assessment['cases'])!=assessment['executed_case_count']: errors.append('case count mismatch')
if assessment['synthetic_subcase_count']!=len(assessment['synthetic_results']): errors.append('synthetic subcase count mismatch')
for i in ('01','02','03','04'):
    for ext in ('stdout','stderr','exit','command.txt'):
        if not (root/'raw'/('harness_attempt_'+i+'.'+ext)).exists(): errors.append('missing harness attempt '+i+' '+ext)
# Current frozen worktree metadata only. No reviewer bytes rendered or content read.
env=os.environ.copy(); env.update({'GIT_OPTIONAL_LOCKS':'0','GIT_TERMINAL_PROMPT':'0','PYTHONDONTWRITEBYTECODE':'1'})
command=['git','-C',str(base/'repository'),'status','--porcelain=v1','--untracked-files=all']
r=subprocess.run(command,capture_output=True,env=env,timeout=60)
(root/'raw'/'final_frozen_status.stdout').write_bytes(r.stdout)
(root/'raw'/'final_frozen_status.stderr').write_bytes(r.stderr)
(root/'raw'/'final_frozen_status.command.json').write_text(json.dumps({'command':command,'returncode':r.returncode,'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2)+'\n')
if r.returncode!=0 or r.stdout: errors.append('frozen working tree status not clean')
bytecode_paths=[str(p.relative_to(root)) for p in root.rglob('*') if p.name=='__pycache__' or p.suffix=='.pyc']
if bytecode_paths: errors.append('bytecode writes found')
record={'validated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'required_artifacts':required,'expectations_sha256':original_sha,'expectations_unchanged':original_sha==freeze['sha256'],'finding_count':len(findings),'executed_case_count':assessment['executed_case_count'],'synthetic_subcase_count':assessment['synthetic_subcase_count'],'unique_ast_branch_ids':len(coverage['branches']),'implicit_comprehension_regions':len(implicit),'frozen_status_clean':r.returncode==0 and not r.stdout,'bytecode_paths':bytecode_paths,'errors':errors,'scope':'Package consistency only; no aggregate implementation pass, no semantic branch completeness, no Phase2.'}
(root/'raw'/'package_validation.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
if errors: sys.exit(1)
