#!/usr/bin/env python3
import sys
sys.dont_write_bytecode=True
import pathlib,json,ast,hashlib,shutil,datetime,re
B=pathlib.Path(__file__).resolve().parents[1]
S=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
def load(p):return json.loads((B/p).read_text())
def dump(p,d):(B/p).write_text(json.dumps(d,indent=2)+'\n')
# Preserve first generated versions; no raw execution transcript or expectation original is changed.
archive=B/'raw/first-built-deliverables';archive.mkdir(exist_ok=True)
for name in ['ASSESSMENT.json','FINDINGS_REGISTER.json','COVERAGE_REGISTER.json','PROVENANCE.json']:
 target=archive/name
 if not target.exists():shutil.copyfile(B/name,target)
A=load('ASSESSMENT.json');G=load('FINDINGS_REGISTER.json');V=load('PROVENANCE.json');K=load('COVERAGE_REGISTER.json');C=load('raw/campaign.json');U=load('raw/followup.json')
# Tighten exact standalone reproduction for the expected-overwrite negative challenge.
f=G['findings'][8]
f['reproduction_procedure']['command']='PYTHONDONTWRITEBYTECODE=1 python3 '+str(B/'probes/execute_case.py')+' '+str(pathlib.Path(C['campaign_root'])/'M09_CHALLENGE')+' resilience '+str(B/'raw/REPRO-M09-CHALLENGE')
f['raw_output_reference'].extend([str(B/'fixtures/wrong_expected.json'),str(B/'raw/M09_CHALLENGE-resilience.execution.json'),str(B/'raw/M09_BOTH_CHALLENGE-resilience.execution.json')])
# Explicitly record that some native entrypoints never activated the altered operation.
activation={
 'M01':('EXERCISED_DISCRIMINATING','EXERCISED_DISCRIMINATING','EXERCISED_NO_REJECTION_ASSERTION'),
 'M02':('EXERCISED_NONDISCRIMINATING: manifest and caller pins coincide','EXERCISED_NONDISCRIMINATING: no conflicting caller pin case','EXERCISED_NO_REJECTION_ASSERTION: synthetic literal PIN unavailable'),
 'M03':('NOT_EXERCISED: no missing copy with intact manifest','NOT_EXERCISED: missing manifest is not missing individual copy','NOT_EXERCISED: no missing individual copy with intact manifest'),
 'M04':('NOT_EXERCISED: D.trace not called','EXERCISED_DISCRIMINATING','NOT_EXERCISED: dependency tracing not invoked'),
 'M05':('NOT_EXERCISED: D.trace not called','EXERCISED_DISCRIMINATING','NOT_EXERCISED: dependency tracing not invoked'),
 'M06':('EXERCISED_BUT_UNASSERTED: AR02 return selects history only','EXERCISED_DISCRIMINATING','NOT_EXERCISED: reconstruction not invoked'),
 'M07':('NOT_EXERCISED: D.trace not called','EXERCISED_DISCRIMINATING','NOT_EXERCISED: dependency tracing not invoked'),
 'M08':('NOT_EXERCISED: pr50 bc not invoked','NOT_EXERCISED: pr50 bc not invoked','EXERCISED_NO_REJECTION_ASSERTION: zero sentinel invocations'),
 'M09':('NOT_EXERCISED: resilience main not invoked','EXERCISED_CHALLENGE: primary exit masks mismatch; original snapshot diagnostic remains until BOTH variant','NOT_EXERCISED: resilience main not invoked'),
 'M10':('NOT_EXERCISED: compare not invoked','EXERCISED_CHALLENGE: sole unresolved field skipped','NOT_EXERCISED: compare not invoked')}
for collection in [A['cases'],K['mutation_coverage_by_defect_class']]:
 for case in collection:
  for key,value in zip(['mutation_check','resilience_tests','pr50_probes'],activation[case['case_id']]):case['native_harnesses'][key]['mutation_activation_scope']=value
for finding in G['findings']:
 mid='M'+finding['id'].split('-F')[1]
 for key,value in zip(['mutation_check','resilience_tests','pr50_probes'],activation[mid]):finding['native_detection'][key]['mutation_activation_scope']=value
# AST comprehension nodes have no direct lineno; retain stable ID from their iter expression, not omit them.
for file in K['files']:
 filename=pathlib.Path(file['file']).name;tree=ast.parse((S/filename).read_text());src=(S/filename).read_text().splitlines()
 for n in ast.walk(tree):
  if not isinstance(n,ast.comprehension):continue
  line=n.iter.lineno;column=n.iter.col_offset
  file['branches'].append({'id':f'M08-BRANCH-{filename}-{line}-{column}-comprehension','kind':'comprehension','source_lines':[line,n.iter.end_lineno],'source_line':src[line-1],'line_executed':line in file['actual_executed_lines'],'actual_line_arcs':[],'outcomes':[{'label':'iterator/filter internal outcomes','outcome':'NOT_MEASURED','reason':'AST comprehension node has no independent source line; iterator-expression location identifies it. No opcode truth/iteration measurement.'}],'semantic_correctness':'NOT_ASSESSED_FROM_TRACE'})
V['exposure_supplement_not_expectation_correction']=[{'file':'experimental/instrument-dispatch/contracts/register.json','full_inspected_range':'1-273','additional_embedded_historical_claim_lines':[70,102,134],'reason':'Original immutable exposure record lists principal contract/expectation ranges; this supplement explicitly includes all consulted contract bytes, including historical notes. No reviewer file was read.'}]
V['finalization_note']='First-built structured deliverables preserved in raw/first-built-deliverables; final versions add exact challenge reproduction, explicit activation scope and comprehension measurement limits. Original expectations and every execution transcript unchanged.'
for name,data in [('ASSESSMENT.json',A),('FINDINGS_REGISTER.json',G),('COVERAGE_REGISTER.json',K),('PROVENANCE.json',V)]:dump(name,data)
# Validate own external detector against immutable controls, not subject-generated effective expectations.
checks=[]
def check(name,actual,expected):
 checks.append({'check':name,'expected':expected,'actual':actual,'valid':actual==expected})
F=load('EXPECTATIONS_FREEZE.json')
check('expectation_original_hash_preserved',hashlib.sha256((B/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest(),F['sha256'])
check('executions',len(C['executions'])+len(U['executions']),60)
check('independent_fixture_control_exit',next(e for e in U['executions'] if e['variant']=='CONTROL')['exit'],0)
for e in C['executions']:
 if e['variant']=='CONTROL':check(e['id']+' exit',e['exit'],0)
 if e['variant'].startswith('NEG_'):check(e['id']+' must-fail',e['exit'],1)
for mid in ['M01','M02','M03','M04','M05','M06','M07','M10']:
 e=next(e for e in U['executions'] if e['variant']==mid);check(mid+' independent mismatch observed',e['independent_mismatch_count']>0,True)
control=next(e for e in C['executions'] if e['variant']=='CONTROL' and e['mode']=='pr50')
skip=next(e for e in C['executions'] if e['variant']=='M08' and e['mode']=='pr50')
check('baseline control actually invoked four times',control['baseline_invocations'],4)
check('skip mutation actual invocation count',skip['baseline_invocations'],0)
check('skip mutation false success native exit',skip['exit'],0)
for label in ['M09_CHALLENGE','M10_CHALLENGE']:
 e=next(e for e in C['executions'] if e['variant']==label);check(label+' native wrong-fixture escape exit',e['exit'],0)
both=next(e for e in U['executions'] if e['mutation']=='M09_BOTH');check('both expectation snapshot mutation exit',both['exit'],0)
counts=re.findall(r'fields mismatched against (?:corrected|the original) expectations: (\d+)',pathlib.Path(both['stdout']).read_text())
check('both expectation snapshot printed mismatch counts',counts,['0','0'])
check('all copied immutable source hashes unchanged',{p:hashlib.sha256((S/p).read_bytes()).hexdigest() for p in C['source_hashes_before']},C['source_hashes_before'])
check('every required finding has section17 fields',all(all(k in f for k in ['id','frozen_sha','file','function','source_location','applicable_contract','reproduction_procedure','independently_established_expected_result','observed_actual_result','raw_output_reference','operating_conditions','assumptions','detection_limitations','next_investigation','evidence_basis','measurement_validity','outcome']) for f in G['findings']),True)
check('every referenced execution stdout stderr trace and command log exists',all(pathlib.Path(e[k]).exists() for e in C['executions']+U['executions'] for k in ['stdout','stderr','trace','commands']),True)
check('no unexpected subject exception exit',any(e['exit'] not in (0,1) for e in C['executions']+U['executions']),False)
check('no bytecode in investigator directory',any(B.rglob('*.pyc')),False)
# Keep per-copy manifest hashes and native Git-world paths discoverable without interpreting reviewer bytes.
copyfiles=[]
for d in pathlib.Path(C['campaign_root']).iterdir():
 if not d.is_dir():continue
 for p in sorted(list(d.glob('*.py'))+list((d/'fixtures').glob('*.json'))):
  copyfiles.append({'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
dump('raw/COPY_REGISTER.json',{'campaign_root':C['campaign_root'],'files':copyfiles,'synthetic_worlds':'Retained under each variant/tmp and variant/pr50-world; native harnesses may remove their temporary worlds as logged.'})
dump('raw/FINAL_CHECKS.json',{'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'all_internal_validation_checks_satisfied':all(c['valid'] for c in checks),'scope':'Artifact consistency and external mutation detection validation only. NOT an aggregate implementation pass.'})
assert all(c['valid'] for c in checks),[c for c in checks if not c['valid']]
# Hash final non-scratch review artifacts. Mutant/source-copy files have their separate COPY_REGISTER.
paths=[p for p in B.rglob('*') if p.is_file() and 'scratch' not in p.relative_to(B).parts and p.name!='SHA256SUMS']
(B/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(B))+'\n' for p in sorted(paths)))
print(json.dumps({'executed_case_count':60,'finding_count':len(G['findings']),'function_id_count':sum(len(f['functions']) for f in K['files']),'branch_id_count':sum(len(f['branches']) for f in K['files']),'artifact_consistency_checks':len(checks),'note':'No aggregate subject pass. Original expectations and frozen source hashes preserved.'},indent=2))
