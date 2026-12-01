#!/usr/bin/env python3
import sys
sys.dont_write_bytecode=True
import pathlib,json,ast,hashlib,datetime,re,platform,shutil
B=pathlib.Path(__file__).resolve().parents[1]
S=pathlib.Path('/home/ubuntu/method-layer-resilience-02/phase1-source/experimental/anchor-provenance')
SHA='dbb7fbf4e576b0556e215f27c0a57ca7a714f050'
E=json.loads((B/'EXPECTATIONS_ORIGINAL.json').read_text()); F=json.loads((B/'EXPECTATIONS_FREEZE.json').read_text())
C=json.loads((B/'raw/campaign.json').read_text()); U=json.loads((B/'raw/followup.json').read_text())
executions=C['executions']+U['executions']
def dump(name,value): (B/name).write_text(json.dumps(value,indent=2)+'\n')
def find(variant,mode):return next(e for e in C['executions'] if e['variant']==variant and e['mode']==mode)
def fu(mid):return next(e for e in U['executions'] if e['id']=='INDEPENDENT_WORLD-'+mid)
limits=[
 'Phase 1 only. Official ar_expected fixtures/corrections, reviewer conclusions/raw results and other investigator outputs withheld; none were read.',
 'Not blind or statistically independent: full work order, frozen metadata, static source and permitted contract source exposed expectations; exact exposures recorded in original expectations.',
 'Native resilience sensitivity measured with independently frozen replacement fixtures, not official fixtures. Native mutation_check hardcoded expectations are source-exposed, not blind.',
 'pr50_probes CLI executed on independent synthetic PR50-shaped local repositories with the literal real PIN unavailable. The real PR50 baseline and Simulators-backed correctness were NOT_TESTED.',
 'Initial direct worlds used subject resilience_tests.build; follow-up repeated every direct variant with independent_world.build_world and reproduced outcomes. Both sets retained.',
 'Line and line-arc traces are evidence of execution, not full branch or semantic correctness. Same-line branches, child anchors.py internal coverage, exceptions and unobserved outcomes remain explicitly unmeasured.',
 'Only Python 3.12.3 and Git 2.43.0 exercised. Python 3.8 and other platforms/runtimes NOT_TESTED; no dependency installation or repair.',
 'Mutation detection is scoped to exact changes, fixtures and assertions. No aggregate pass, general defect-class exhaustiveness, epistemic independence or real PR correctness is claimed.',
 'Python socket audit denial and local Git-command restrictions enforce requested offline probes; no OS network-namespace isolation was measured.',
 'Native harnesses delete some temporary worlds by design. Independent worlds, mutant copies, synthetic PR50 repositories, input fixture bytes, commands, stdout/stderr/exits and trace evidence are retained.',
 'Source hash before/after comparison covers the seven copied source files. No claim about whole-repository historical preservation register completeness.'
]
# Per-class assessment; all native signals are separately scoped to exit-based assertion semantics.
case_defs={
 'M01':('tamper','provenance.py','assess',[67,124],'provenance.py:8-29 byte-to-external-pin contract; WORK_ORDER section12 always-agree mutation'),
 'M02':('external_wrong_pin','provenance.py','assess',[67,100],'provenance.py:18-29 caller pin distinct from manifest pin; WORK_ORDER section12 pin neglect'),
 'M03':('missing_copy','provenance.py','assess',[87,123],'provenance.py:14-25 FILE_MISSING and INCOMPLETE; WORK_ORDER section12 missing evidence'),
 'M04':('cycle','deps.py','trace / _reach',[35,88],'deps.py:20-24 circular dependency remains exposed; graph A->B->A'),
 'M05':('shared','deps.py','trace',[77,88],'deps.py:25-27 non-AXIOM shared node merges paths; set intersection derivation'),
 'M06':('reconstruct','reconstruct.py','reconstruct',[24,37],'reconstruct.py:7-15 retain every finite-domain admissible state; independent enumeration'),
 'M07':('unresolved','deps.py','trace',[68,88],'deps.py:14,22-24 ASSUMPTION terminal unresolved; WORK_ORDER section12'),
 'M08':('baseline_invocations','pr50_probes.py','bc / module',[20,59],'WORK_ORDER sections12 and17 actual execution versus success; C02/C10 exit-policy contracts remain OPEN'),
 'M09':('wrong_expected','resilience_tests.py','main / compare',[130,149,214,226],'WORK_ORDER sections3,12,17 expected values established before execution and wrong comparator result detectable'),
 'M10':('omitted_comparison','resilience_tests.py','compare',[130,139],'WORK_ORDER section12 required comparison fields; sole differing field must produce mismatch')}
cases=[]; findings=[]
for num,m in enumerate(E['mutations'],1):
 mid=m['id'];direct,file,function,loc,contract=case_defs[mid]
 own=fu(mid); nr=find(mid,'resilience'); nm=find(mid,'mutation'); np=find(mid,'pr50')
 result=json.loads(pathlib.Path(own['result_path']).read_text())
 if mid=='M08':
  actual={'baseline_invocations':np['baseline_invocations'],'outer_exit':np['exit'],'printed_baseline_success':'BASELINE_MATCH (execution suppressed)'}
  expected={'baseline_invocations':4};raws=[np['stdout'],np['commands'],np['invocation_marker'],find('CONTROL','pr50')['invocation_marker']];detected=np['baseline_invocations']!=4
 elif mid=='M09':
  challenge=find('M09_CHALLENGE','resilience');both=next(x for x in U['executions'] if x['mutation']=='M09_BOTH')
  actual={'primary_challenge_exit':challenge['exit'],'original_snapshot_mismatch_count':1,'both_snapshots_challenge_exit':both['exit'],'both_snapshots_printed_mismatch_counts':[0,0]}
  expected={'known_wrong_fixture_exit':1,'original_immutable_expected_value':'CONTRADICTED'};raws=[challenge['stdout'],both['stdout'],find('NEG_EXPECT_CONTROL','resilience')['stdout']];detected=challenge['exit']==0 and both['exit']==0
 else:
  actual=result['observations'][direct];expected=E['independent_direct_cases'][direct];raws=[own['result_path'],own['stdout'],own['commands']];detected=any(not x['match'] for x in result['comparisons'] if x['case']==direct)
 native={
  'mutation_check':{'exit':nm['exit'],'outcome':'DETECTED' if nm['exit'] else 'NOT_DETECTED','scope':'native exit/assertion signal versus nonmutated control; no official fixtures loaded','stdout':nm['stdout']},
  'resilience_tests':{'exit':nr['exit'],'outcome':'DETECTED' if nr['exit'] else 'NOT_DETECTED','scope':'native main exit using independent_ar_expected fixture; fixture content frozen pre-execution','stdout':nr['stdout']},
  'pr50_probes':{'exit':np['exit'],'outcome':'NOT_DETECTED' if np['exit']==0 else 'UNRESOLVED','scope':'synthetic PR50-shaped CLI has no assertion-based mutation detector; literal real history unavailable','stdout':np['stdout']}
 }
 if mid=='M09':native['resilience_tests']['challenge']={'exit':challenge['exit'],'primary_comparison_outcome':'NOT_DETECTED','original_snapshot_diagnostic':'DETECTED: original mismatch count 1 printed despite exit0','both_snapshots_overwritten':{'exit':both['exit'],'outcome':'NOT_DETECTED','raw':both['stdout']}}
 if mid=='M10':
  challenge=find('M10_CHALLENGE','resilience');native['resilience_tests']['challenge']={'exit':challenge['exit'],'outcome':'NOT_DETECTED','raw':challenge['stdout']}
 row={'case_id':mid,'defect_class':m['class'],'mutation_file':file,'isolated_copy':str(pathlib.Path(C['campaign_root'])/mid),'independent_expected':expected,'observed_actual':actual,'independent_harness':{'outcome':'DETECTED' if detected else 'UNRESOLVED','detection_method':'external invocation sentinel' if mid=='M08' else ('negative-fixture required-failure assertion outside mutable subject' if mid=='M09' else 'independent per-field comparison'),'control_reference':fu('CONTROL')['result_path'] if mid not in ('M08','M09') else find('CONTROL','pr50')['stdout'] if mid=='M08' else find('NEG_EXPECT_CONTROL','resilience')['stdout'],'raw_references':raws},'native_harnesses':native,'executed':True,'conditions':'unique isolated copies and local Git worlds, stdlib-only, no requested network calls','measurement_validity':'CONDITIONAL' if mid in ('M05','M08','M09') else 'VALID','no_generalization':'exact mutation only, not every defect in this class'}
 cases.append(row)
 findings.append({'id':f'MANUS-08-F{num:02d}','frozen_sha':SHA,'category':'observed_harness_sensitivity_boundary','confirmed_frozen_implementation_defect':False,'mutated_defect_only':True,'file':'experimental/anchor-provenance/'+file,'function':function,'source_location':{'lines':loc,'line_basis':'frozen source; mutation diffs retained separately'},'applicable_contract':contract,'reproduction_procedure':{'command':'PYTHONDONTWRITEBYTECODE=1 python3 '+str(B/'probes/execute_case.py')+' '+str(pathlib.Path(C['campaign_root'])/mid)+' '+('pr50' if mid=='M08' else 'resilience' if mid=='M09' else 'independent')+' '+str(B/'raw'/('REPRO-'+mid)),'campaign_command':'PYTHONDONTWRITEBYTECODE=1 python3 '+str(B/'probes/campaign.py')+'; PYTHONDONTWRITEBYTECODE=1 python3 '+str(B/'probes/followup.py'),'note':'Use a new raw prefix; M09 exact negative challenge command is recorded in raw/M09_CHALLENGE-resilience.execution.json and raw/M09_BOTH_CHALLENGE-resilience.execution.json. Repeated pr50 invocation requires fresh marker or independent count delta.'},'independently_established_expected_result':expected,'observed_actual_result':actual,'native_detection':native,'raw_output_reference':raws,'operating_conditions':{'python':platform.python_version(),'git':'2.43.0','offline':'socket audit denied, Git local-only restricted','source_copy_root':C['campaign_root'],'timeout_seconds':180,'bytecode_disabled':True},'assumptions':E['assumptions'],'detection_limitations':limits,'next_investigation':{'status':'PROPOSED','action':'After Phase1 preservation, reconcile official fixtures and add independently frozen discriminating tests for this exact defect class without rewriting original observations.'},'evidence_basis':'OBSERVED','measurement_validity':row['measurement_validity'],'outcome':'DETECTED' if detected else 'UNRESOLVED','outcome_scope':'Independent harness detection of injected mutation. Native scoped outcomes remain separate; no aggregate pass.'})
controls=[]
for e in C['executions']:
 if e['variant']=='CONTROL' or e['variant'].startswith('NEG_'):
  controls.append({'id':e['id'],'mode':e['mode'],'expected_exit':1 if e['variant'].startswith('NEG_') else 0,'observed_exit':e['exit'],'stdout':e['stdout'],'stderr':e['stderr'],'commands':e['commands'],'trace':e['trace'],'baseline_invocations':e.get('baseline_invocations')})
assessment={'id':'MANUS-08','phase':1,'status':'PROPOSED — HOLD MERGE','frozen_sha':SHA,'starting_sha':'79e775c7d171fa5bf74a34ca64b1299109537074','area':'Work-order section12 harness sensitivity; own mutation_check.py/resilience_tests.py/pr50_probes.py','executed_case_count':len(executions),'count_definition':'60 outer execution records: initial 48 plus 11 independently constructed-world repetitions and one additional full expectation-overwrite variant. Ten required defect classes plus one second variant; no mutation score. Internal AR worlds are not counted as independent cases.','required_defect_class_count':10,'cases':cases,'additional_mutation_variant':U['additional_mutation'],'nonmutated_controls':controls,'behavior_observations':['Nonmutated native mutation_check detects its two embedded provenance breakages and returns0 only with unmutated AR02 contradiction.','Native resilience with independent fixtures detects injected historical always-agree, cycle suppression, shared-path inflation, state truncation and unresolved suppression.','Native mutation_check exit changes for M01 only among this exact ten-class campaign.','Native resilience retains an original expected snapshot, which prints one original mismatch for M09 effective-only overwrite even while returning0; overwriting both in-memory snapshots defeats that remaining diagnostic.','Native pr50 CLI prints observations and baseline return codes, but yields0 for all synthetic variants; unmutated baseline sentinel runs four times and skip mutation zero times.'],'confirmed_frozen_implementation_defects':[],'open_contracts':[{'id':'C02/C10','status':'UNRESOLVED','question':'Which exit policy should apply when cases are not executed? Observation of missing subprocess invocation does not settle that policy.','reassessment_condition':'A declared settled execution/evidence contract or discriminating fixture is supplied.'},{'id':'C05','status':'UNRESOLVED','question':'Graph identifier identity and semantic premise correspondence beyond the declared identical-node rule.','reassessment_condition':'Independent premise-identity evidence or explicit identity contract is supplied.'},{'id':'self_mutation_integrity','status':'UNRESOLVED','question':'Is immutable oracle/code integrity monitoring required of these native harnesses, or must an external audit enforce it?','reassessment_condition':'A requirement for comparator integrity against code mutation is declared; do not infer it from observed outputs.'}],'limitations':limits,'expectations':{'original_path':str(B/'EXPECTATIONS_ORIGINAL.json'),'freeze':F,'corrections':[]},'reported_reviewer_findings_reproduced':'NOT_TESTED: reviewer results withheld. Native source-embedded scenarios executed are not a reconciliation claim.','reported_reviewer_findings_contradicted':'NOT_ASSESSED','closure':'No Phase2 or audit closure; HOLD MERGE retained; no aggregate pass.'}
dump('ASSESSMENT.json',assessment);dump('FINDINGS_REGISTER.json',{'investigator':'MANUS-08','frozen_sha':SHA,'findings':findings,'finding_count':len(findings),'classification_note':'Findings are observed sensitivity of exact induced mutations, not confirmed defects in frozen subject.'})
# Coverage only mapped to frozen source from nonmutated controls. Mutated traces are separate because line maps changed.
control_traces=[]
for e in executions:
 if e['variant']=='CONTROL':
  t=json.loads(pathlib.Path(e['trace']).read_text());control_traces.append((e['id'],e['trace'],t))
coverage_files=[]
for filename in C['source_hashes_before']:
 text=(S/filename).read_text();tree=ast.parse(text); src=text.splitlines(); lines=set();arcmap={};callmap={}
 for run,path,t in control_traces:
  lines.update(t['lines'].get(filename,[]))
  for a,b in t['line_arcs'].get(filename,[]):arcmap.setdefault((a,b),[]).append({'execution':run,'raw_trace':path})
  for name,n in t['calls'].get(filename,[]):callmap.setdefault((name,n),[]).append({'execution':run,'raw_trace':path})
 funcs=[]
 def descend(node,qual=''):
  for ch in ast.iter_child_nodes(node):
   if isinstance(ch,(ast.FunctionDef,ast.AsyncFunctionDef,ast.Lambda)):
    name=ch.name if hasattr(ch,'name') else '<lambda>'
    q=(qual+'.' if qual else '')+name
    funcs.append({'id':f'M08-FUNC-{filename}-{ch.lineno}-{ch.col_offset}-{q}','function':q,'source_lines':[ch.lineno,ch.end_lineno],'source_column':ch.col_offset,'call_evidence':callmap.get((name,ch.lineno),[]),'executed_lines_in_span':sorted(n for n in lines if ch.lineno<=n<=ch.end_lineno),'outcome':'OBSERVED' if callmap.get((name,ch.lineno)) else 'NOT_TESTED','limit':'Span lines may include nested functions; function calls are separate evidence. Multiple lambdas sharing a source line cannot be disambiguated by this trace.'})
    descend(ch,q)
   else:descend(ch,qual)
 descend(tree)
 branches=[]
 types=(ast.If,ast.For,ast.While,ast.Try,ast.IfExp,ast.BoolOp,ast.comprehension)
 for n in ast.walk(tree):
  if not isinstance(n,types):continue
  line=getattr(n,'lineno',None)
  if line is None:continue
  kind=type(n).__name__;ev=[{'arc':[a,b],'evidence':v} for (a,b),v in sorted(arcmap.items()) if a==line]
  outcomes=[]
  if isinstance(n,ast.If):
   for label,target in [('TRUE',n.body[0].lineno),('FALSE_EXPLICIT_ELSE',n.orelse[0].lineno if n.orelse else None)]:
    measured=target is not None and target!=line and (line,target) in arcmap
    outcomes.append({'label':label,'distinct_line_target':target,'outcome':'OBSERVED_ARC' if measured else 'NOT_MEASURED','evidence':arcmap.get((line,target),[]) if measured else [],'limit':'No false outcome is inferred merely from missing body evidence; same-line condition/body is not disambiguated.'})
  elif isinstance(n,(ast.For,ast.While)):
   target=n.body[0].lineno;measured=target!=line and (line,target) in arcmap
   outcomes=[{'label':'BODY_ENTRY','outcome':'OBSERVED_ARC' if measured else 'NOT_MEASURED','evidence':arcmap.get((line,target),[]) if measured else []},{'label':'EXHAUSTION_OR_FALSE','outcome':'NOT_MEASURED','reason':'Trace arcs retained, but exhaustion/iteration truth not separately instrumented.'}]
  else:outcomes=[{'label':'internal_branch_outcomes','outcome':'NOT_MEASURED','reason':'Line tracing does not disambiguate expression, exception, comprehension or short-circuit decision outcomes.'}]
  branches.append({'id':f'M08-BRANCH-{filename}-{line}-{n.col_offset}-{kind}','kind':kind,'source_lines':[line,getattr(n,'end_lineno',line)],'source_line':src[line-1],'line_executed':line in lines,'actual_line_arcs':ev,'outcomes':outcomes,'semantic_correctness':'NOT_ASSESSED_FROM_TRACE'})
 executable=set()
 for n in ast.walk(tree):
  if isinstance(n,ast.stmt):
   if isinstance(n,ast.Expr) and isinstance(n.value,ast.Constant) and isinstance(n.value.value,str):continue
   executable.add(n.lineno)
 missing=sorted(executable-lines)
 coverage_files.append({'file':'experimental/anchor-provenance/'+filename,'frozen_sha':SHA,'source_sha256':hashlib.sha256((S/filename).read_bytes()).hexdigest(),'functions':funcs,'branches':branches,'actual_executed_lines':sorted(lines),'unexecuted_statement_start_lines':missing,'unexecuted_lines_reason':'Not covered by this bounded nonmutated control campaign; source definitions are not semantic branch evidence.','child_process_note':'anchors.py executes as child with stdout/returncode retained; its internals have no line trace and remain NOT_TESTED at branch/function level.' if filename=='anchors.py' else None})
coverage={'id':'MANUS-08','frozen_sha':SHA,'scope':'All three assigned harnesses plus four runtime support modules. Frozen line coverage uses only CONTROL traces; mutated trace bytes retained separately.','files':coverage_files,'mutation_coverage_by_defect_class':cases,'control_trace_sources':[{'execution':r,'raw_trace':p} for r,p,t in control_traces],'mutant_trace_sources':[{'execution':e['id'],'raw_trace':e['trace'],'note':'Do not map directly to frozen source lines without mutation diff.'} for e in executions if e['mutation']],'explicit_untested_regions':[
 {'region':'resilience_tests.py:145-149,223 corrections loading/application branch','outcome':'NOT_TESTED','reason':'Official fixture corrections withheld; no independent corrections were necessary. Empty-correction branch observed.'},
 {'region':'pr50_probes real frozen repository baseline/Simulators invocation correctness','outcome':'NOT_TESTED','reason':'Synthetic local baseline sentinel intentionally measures invocation only; withheld reviewer artifacts not accessed.'},
 {'region':'provenance unavailable dependency/timeout/unreadable/malformed manifest and path-in-commit exception branches','outcome':'NOT_TESTED','reason':'Outside requested ten-class campaign; individual missing branch entries identify source locations.'},
 {'region':'check_entry.py and other investigators comprehensive instrument areas','outcome':'NOT_TESTED','reason':'Not assigned to MANUS-08; no other investigator outputs read.'},
 {'region':'All same-line decisions, expression/short-circuit branches, child anchors.py internal execution','outcome':'NOT_MEASURED','reason':'Line/arc trace is not opcode branch instrumentation; explicit uncertainty retained.'},
 {'region':'Python3.8/runtime interruptions/permission-error environments','outcome':'NOT_TESTED','reason':'Not available or outside bounded section12 investigation; no repair/install.'}], 'coverage_interpretation':'No line-execution aggregate score or branch correctness conclusion. Every structural branch retains source ID and explicit outcome measurement limits.'}
dump('COVERAGE_REGISTER.json',coverage)
env=json.loads((B/'raw/environment.json').read_text())
diffs=env['commands'][3]['stdout'].splitlines();counts={'commits_since_start':int(env['commands'][2]['stdout']),'added_files':sum(l.startswith('A\t') for l in diffs),'modified_files':sum(l.startswith('M\t') for l in diffs),'deleted_files':sum(l.startswith('D\t') for l in diffs)}
provenance={'id':'MANUS-08','frozen_sha':SHA,'parents':['d7009efa285d16213b697de2a996ce2ed1de05ad'],'starting_sha':assessment['starting_sha'],'acquisition_route':'Parent-provided immutable phase1 source view and full frozen local repository metadata only. No network acquisition by MANUS-08.','available_history':'Read-only local Git HEAD,parent and start..target diff metadata independently verified; full bundle supplied but not opened.','comparison_observed':counts,'comparison_note':'Current frozen SHA differs from the work-order reported interim two-commit/32-added comparison: current start..target is 3 commits,38 added,1 modified,0 deleted; no interpretation of added reviewer bytes.','environment':env,'execution_capabilities':C['limits'],'missing_or_inaccessible_dependencies':{'official_fixtures':'WITHHELD by Phase1 restriction','reviewer_evidence':'WITHHELD, not absent','other_investigator_outputs':'WITHHELD','Python3.8':'Unavailable executable; NOT_TESTED','Simulators':'NOT_ACQUIRED/NOT_TESTED for synthetic invocation test; availability of real dependency not established'},'prior_exposure':E['independence'],'exposures':E['exposures'],'expectations_freeze':F,'expectations_sha256_current':hashlib.sha256((B/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest(),'expectations_preserved':hashlib.sha256((B/'EXPECTATIONS_ORIGINAL.json').read_bytes()).hexdigest()==F['sha256'],'read_boundaries':'No reviewer reports/conclusions/raw logs, official expected fixtures/corrections or other investigator results read. Permitted source/contract embedded historical claims explicitly exposed.','source_hashes_before':C['source_hashes_before'],'source_hashes_after':{p:hashlib.sha256((S/p).read_bytes()).hexdigest() for p in C['source_hashes_before']},'source_unchanged':all(hashlib.sha256((S/p).read_bytes()).hexdigest()==h for p,h in C['source_hashes_before'].items()),'writes':'Only MANUS-08 directory including scratch and raw. No frozen source/repository/baseline/reviewer edits, commits, publication or merge.','probe_revisions':'v1 trace performance, v2 optimized tracing, v3 independent fixture builder. v1/v2 copies and patch failure log preserved; initial/followup execution evidence not overwritten.','executed_case_count':len(executions),'execution_register':executions,'limitations':limits,'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
dump('PROVENANCE.json',provenance)
# Stable independent fixture materialization for easier standalone inspection.
dump('fixtures/direct_cases.json',{'basis':'Copied verbatim from pre-execution original expectations; no post-output changes','cases':E['independent_direct_cases']})
dump('fixtures/reference_states.json',{'domains':{'x':[0,1,2],'y':[0,1,2],'z':[0,1,2]},'equations':['x+y=2','y>=1','z=x'],'admissible':E['independent_direct_cases']['reconstruct']['admissible'],'derivation':'y>=1 and x+y=2 gives (x,y)=(0,2),(1,1); z=x fixes z. Exactly two states in domain.'})
print(json.dumps({'executions':len(executions),'findings':len(findings),'comparison':counts,'function_records':sum(len(x['functions']) for x in coverage_files),'branch_records':sum(len(x['branches']) for x in coverage_files),'expectations_preserved':provenance['expectations_preserved']},indent=2))
